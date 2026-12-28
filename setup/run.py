"""Esegue un benchmark su un modello Ollama.

I valori predefiniti sono i parametri comuni del progetto: cambiarli rende i
punteggi non confrontabili con quelli delle altre esecuzioni.

Esempi:
  python3 setup/run.py evalplus --model <modello>
  python3 setup/run.py code2bench --model <modello>
  python3 setup/run.py livecodebench --model <modello> --difficulty easy medium
  python3 setup/run.py livecodebench --model <modello> --full
  python3 setup/run.py evalplus --model <modello> --no-thinking
"""
import argparse
import os
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlsplit

SETUP_DIR = Path(__file__).resolve().parent
BENCH_DIR = SETUP_DIR.parent / ".bench"
# I problemi più recenti hanno meno probabilità di essere nei dati di addestramento.
LIVECODEBENCH_START_DATE = "2025-01-01"

def ollama_api():    
    host = os.environ.get("OLLAMA_HOST") or "localhost"
    url = urlsplit(host if "://" in host else f"http://{host}")
    netloc = url.netloc if url.port else f"{url.netloc}:11434"
    return f"{url.scheme}://{netloc}/v1"


OLLAMA_API = ollama_api()

def parse_args():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    benchmarks = parser.add_subparsers(dest="benchmark", metavar="benchmark", required=True)

    def add_benchmark(name, description):
        benchmark = benchmarks.add_parser(
            name, help=description, description=description,
            formatter_class=argparse.ArgumentDefaultsHelpFormatter)
        benchmark.add_argument("--model", required=True, default=argparse.SUPPRESS,
                               help="nome mostrato da 'ollama list'")
        benchmark.add_argument("--no-thinking", action="store_true",
                               help="disattiva il ragionamento del modello")
        return benchmark

    evalplus = add_benchmark("evalplus", "HumanEval+ o MBPP+")
    evalplus.add_argument("--dataset", choices=["humaneval", "mbpp"], default="humaneval",
                          help="problemi da eseguire")
    evalplus.add_argument("--temperature", type=float, default=0.0, help="temperatura")
    evalplus.add_argument("--n-samples", type=int, default=1, help="tentativi per problema")
    evalplus.add_argument("--num-ctx", type=int, default=8192, help="contesto di Ollama")

    livecodebench = add_benchmark("livecodebench", "LiveCodeBench")
    livecodebench.add_argument("--start-date", default=LIVECODEBENCH_START_DATE,
                               help="solo i problemi pubblicati da questa data (AAAA-MM-GG)")
    livecodebench.add_argument("--include-stdin", action="store_true",
                               help="anche i problemi AtCoder, che chiedono un programma completo "
                                    "che legge da stdin")
    livecodebench.add_argument("--full", action="store_true",
                               help="tutti i problemi: ignora --start-date e include quelli stdin")
    livecodebench.add_argument("--release-version", default="v5_v6",
                               help="versioni dei problemi; v5_v6: set 2024 - apr 2025")
    livecodebench.add_argument("--difficulty", nargs="+", choices=["easy", "medium", "hard"],
                               default=["easy", "medium", "hard"], help="difficoltà da eseguire")
    livecodebench.add_argument("--temperature", type=float, default=0.0, help="temperatura")
    livecodebench.add_argument("--n-samples", type=int, default=1, help="tentativi per problema")
    livecodebench.add_argument("--max-tokens", type=int, default=2000,
                               help="token massimi per risposta")
    livecodebench.add_argument("--eval-processes", type=int, default=4,
                               help="soluzioni valutate in parallelo")
    livecodebench.add_argument("--continue-existing", action="store_true",
                               help="riusa le risposte già salvate invece di rigenerarle")
    livecodebench.add_argument("--debug", action="store_true", help="solo i primi 15 problemi")

    code2bench = add_benchmark("code2bench", "Code2Bench-2509, Python senza dipendenze")
    code2bench.add_argument("--full", action="store_true",
                            help="tutti i 177 problemi invece dei 59 di code2bench_subset.txt")
    return parser.parse_args()


def evalplus_command(args):
    # EvalPlus riprende le risposte già salvate per lo stesso modello: una cartella
    # separata evita di mescolare quelle con e senza ragionamento.
    root = "evalplus_results_no_thinking" if args.no_thinking else "evalplus_results"
    command = [".venv/bin/evalplus.evaluate", "--model", args.model, "--dataset", args.dataset,
               "--backend", "ollama", "--root", root, "--num-ctx", args.num_ctx,
               "--temperature", args.temperature, "--n-samples", args.n_samples]
    if args.temperature == 0 and args.n_samples == 1:
        command.append("--greedy")
    return command, {}, f"{root}/{args.dataset}"


def livecodebench_command(args):
    # La temperatura e i tentativi compaiono nel nome dei file dei risultati.
    command = [".venv/bin/python", "-m", "lcb_runner.runner.main", "--model", args.model,
               "--scenario", "codegeneration", "--release_version", args.release_version,
               "--n", args.n_samples, "--temperature", args.temperature,
               "--max_tokens", args.max_tokens, "--openai_timeout", 600,
               "--num_process_evaluate", args.eval_processes, "--evaluate"]
    if not args.full:
        command += ["--start_date", args.start_date]
        if not args.include_stdin:
            command.append("--functional_only")
    if len(set(args.difficulty)) < 3:
        command += ["--difficulty", *args.difficulty]
    if args.continue_existing:
        command.append("--continue_existing")
    if args.debug:
        command.append("--debug")
    env = {"OPENAI_KEY": "ollama", "OPENAI_BASE_URL": OLLAMA_API}
    return command, env, f"output/{args.model.replace('/', '--')}"


def code2bench_command(args):
    command = [".venv/bin/python", "code2bench/test_runner/benchmark_runner.py"]
    env = {"PYTHONPATH": ".", "API_KEY": "ollama", "API_BASE": OLLAMA_API, "MODEL_NAME": args.model}
    results = f"benchmark/Python/{args.model}"
    if not args.full:
        env["SUBSET_FILE"] = str(SETUP_DIR / "code2bench_subset.txt")
        results += "/subset"
    return command, env, results


COMMANDS = {
    "evalplus": evalplus_command,
    "livecodebench": livecodebench_command,
    "code2bench": code2bench_command,
}


def patch_is_current(name):
    """Dice se il benchmark in .bench/ ha la versione attuale della nostra patch."""
    patch = SETUP_DIR / f"{name}.patch"
    if not (BENCH_DIR / name / ".git").exists():
        return True  # Installato come pacchetto, senza sorgenti da modificare.
    check = ["git", "-C", BENCH_DIR / name, "apply", "--check", "--reverse", patch]
    return subprocess.run(check, stderr=subprocess.DEVNULL).returncode == 0


def main():
    args = parse_args()
    folder = BENCH_DIR / args.benchmark
    if not folder.exists():
        sys.exit(f"Prima esegui: python3 setup/prepare.py {args.benchmark}")
    if not patch_is_current(args.benchmark):
        sys.exit(f"La patch è cambiata. Aggiorna con: python3 setup/prepare.py {args.benchmark}")
    if subprocess.run(["ollama", "show", args.model], stdout=subprocess.DEVNULL).returncode != 0:
        sys.exit(f"Modello non disponibile in Ollama: {args.model}")

    command, env, results = COMMANDS[args.benchmark](args)
    command = [str(folder / command[0]), *map(str, command[1:])]
    if args.no_thinking:
        python = str(folder / ".venv/bin/python")
        # Il primo elemento è il Python del benchmark oppure uno script da eseguire con esso.
        target = command[1:] if command[0] == python else command
        command = [python, str(SETUP_DIR / "no_thinking.py"), *target]
    exit_code = subprocess.run(command, cwd=folder, env={**os.environ, **env}).returncode
    if exit_code != 0:
        sys.exit(f"{args.benchmark} si è interrotto con codice {exit_code}")

    print(f"\nRisultati in: {folder / results}")
    print("Controlla che il contesto sia quello previsto e che il modello stia sulla GPU:", flush=True)
    subprocess.run(["ollama", "ps"], check=True)
    # Versioni diverse di Ollama possono dare risposte diverse a parità di modello.
    subprocess.run(["ollama", "--version"], check=True)


if __name__ == "__main__":
    main()
