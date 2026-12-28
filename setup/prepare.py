"""Scarica i benchmark alle versioni fissate e li prepara in .bench/.

Uso: python3 setup/prepare.py [evalplus] [livecodebench] [code2bench]   (senza argomenti: tutti)
"""
import shutil
import subprocess
import sys
from pathlib import Path

SETUP_DIR = Path(__file__).resolve().parent
BENCH_DIR = SETUP_DIR.parent / ".bench"

EVALPLUS_COMMIT = "26d6d00bb1fd0fa37f39c99d5290da67891d1c5e"
LIVECODEBENCH_COMMIT = "28fef95ea8c9f7a547c8329f2cd3d32b92c1fa24"
CODE2BENCH_COMMIT = "92fbd3da2eec702184170268fe7cb92fbaab28ec"


def run(*command):
    subprocess.run(command, check=True)


def clone_and_patch(name, url, commit):
    folder = BENCH_DIR / name
    run("git", "clone", "--quiet", url, folder)
    run("git", "-C", folder, "checkout", "--quiet", "--detach", commit)
    apply_patch(name)


def apply_patch(name):
    """Riporta i sorgenti alla versione ufficiale e applica la nostra patch."""
    folder = BENCH_DIR / name
    run("git", "-C", folder, "checkout", "--quiet", "--", ".")
    run("git", "-C", folder, "apply", SETUP_DIR / f"{name}.patch")


def install(name, python_version, *packages):
    """Crea l'ambiente Python del benchmark e ci installa i pacchetti."""
    venv = BENCH_DIR / name / ".venv"
    run("uv", "venv", "--quiet", "--managed-python", "--python", python_version, venv)
    run("uv", "pip", "install", "--quiet", "--python", venv / "bin" / "python", *packages)


def prepare_evalplus():
    install("evalplus", "3.12",
            f"evalplus @ git+https://github.com/evalplus/evalplus@{EVALPLUS_COMMIT}")


def prepare_livecodebench():
    clone_and_patch("livecodebench", "https://github.com/LiveCodeBench/LiveCodeBench.git",
                    LIVECODEBENCH_COMMIT)
    # torch serve solo per un import: basta la versione CPU.
    install("livecodebench", "3.11", "--torch-backend", "cpu",
            "-r", SETUP_DIR / "requirements-livecodebench.txt")


def prepare_code2bench():
    clone_and_patch("code2bench", "https://github.com/Code2Bench/Code2Bench.git", CODE2BENCH_COMMIT)
    install("code2bench", "3.10", "-r", SETUP_DIR / "requirements-code2bench.txt")
    tasks = BENCH_DIR / "code2bench" / "benchmark" / "Python"
    shutil.copytree(BENCH_DIR / "code2bench" / "code2bench-2509" / "Python", tasks)
    for task_id in (SETUP_DIR / "code2bench_excluded.txt").read_text().split():
        shutil.rmtree(tasks / task_id)
    run("tar", "-xzf", SETUP_DIR / "code2bench_tests.tar.gz", "-C", tasks)


PREPARE = {
    "evalplus": prepare_evalplus,
    "livecodebench": prepare_livecodebench,
    "code2bench": prepare_code2bench,
}


def main():
    names = sys.argv[1:] or list(PREPARE)
    unknown = [name for name in names if name not in PREPARE]
    if unknown:
        sys.exit(f"Benchmark sconosciuti: {', '.join(unknown)}. Disponibili: {', '.join(PREPARE)}")
    if not shutil.which("uv"):
        sys.exit("Manca uv: https://docs.astral.sh/uv/")

    BENCH_DIR.mkdir(exist_ok=True)
    for name in names:
        if (BENCH_DIR / name).exists():
            if (BENCH_DIR / name / ".git").exists():
                apply_patch(name)
            print(f"{name}: già presente. Per rifarlo, elimina {BENCH_DIR / name}")
            continue
        print(f"{name}: preparazione...", flush=True)
        PREPARE[name]()
        print(f"{name}: pronto")


if __name__ == "__main__":
    main()
