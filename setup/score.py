"""Mostra i punteggi di una run di LiveCodeBench o Code2Bench.

Per una run completa calcola anche il punteggio sui soli problemi eseguiti di
default, per confrontarla con quelle fatte senza --full.

Uso: python3 setup/score.py <cartella dei risultati>
"""
import json
import sys
from pathlib import Path

from run import LIVECODEBENCH_START_DATE, SETUP_DIR


def show(title, passed):
    if passed:
        print(f"  {title}: {sum(passed)}/{len(passed)} = {sum(passed) / len(passed):.1%}")


def show_livecodebench(path):
    problems = json.loads(path.read_text())
    selections = [("Tutti i problemi eseguiti", problems)]
    # Solo i problemi a funzione singola hanno starter_code: gli altri usano stdin.
    default = [p for p in problems
               if p["contest_date"] >= LIVECODEBENCH_START_DATE and p["starter_code"]]
    if len(default) < len(problems):
        selections.append((f"Solo funzioni, dal {LIVECODEBENCH_START_DATE} (default)", default))
    for title, selected in selections:
        print(title)
        for difficulty in ("easy", "medium", "hard"):
            show(difficulty, [p["pass@1"] == 1 for p in selected if p["difficulty"] == difficulty])
        show("totale", [p["pass@1"] == 1 for p in selected])


def show_code2bench(path):
    # Il file contiene un solo modello; vale l'ultima esecuzione.
    (runs,) = json.loads(path.read_text()).values()
    passed = {task_id: result["Status"] for task_id, result in runs[-1].items()}
    show("totale", list(passed.values()))
    subset = set((SETUP_DIR / "code2bench_subset.txt").read_text().split())
    if not passed.keys() <= subset:
        show("solo sottoinsieme (default)", [ok for task_id, ok in passed.items() if task_id in subset])


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    folder = Path(sys.argv[1])
    files = sorted(folder.glob("*_eval_all.json")) + sorted(folder.glob("running_status.json"))
    if not files:
        sys.exit(f"Nessun risultato di LiveCodeBench o Code2Bench in {folder}")
    for path in files:
        print(f"\n{path.name}")
        if path.name == "running_status.json":
            show_code2bench(path)
        else:
            show_livecodebench(path)


if __name__ == "__main__":
    main()
