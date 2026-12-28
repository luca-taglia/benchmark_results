"""Avvia un programma Python disattivando il ragionamento nelle richieste a Ollama.

Lo usa run.py con --no-thinking, tramite il Python del benchmark:
  python no_thinking.py <script.py> [argomenti]
  python no_thinking.py -m <modulo> [argomenti]

I benchmark non hanno un'opzione per farlo: qui si completano le chiamate delle
librerie che usano, senza modificare i loro sorgenti.
"""
import functools
import os
import runpy
import sys


def add_argument(owner, method_name, **argument):
    """Fa sì che ogni chiamata a owner.method_name riceva anche l'argomento indicato."""
    original = getattr(owner, method_name)

    @functools.wraps(original)
    def with_argument(*args, **kwargs):
        return original(*args, **{**kwargs, **argument})

    setattr(owner, method_name, with_argument)


def disable_thinking():
    patched = False
    # EvalPlus usa la libreria ollama, gli altri due solo openai.
    try:
        import ollama
        add_argument(ollama.Client, "chat", think=False)
        patched = True
    except ModuleNotFoundError:
        pass
    try:
        from openai.resources.chat.completions import Completions
        # L'API di Ollama compatibile con OpenAI ignora "think" e accetta questo.
        add_argument(Completions, "create", reasoning_effort="none")
        patched = True
    except ModuleNotFoundError:
        pass
    if not patched:
        sys.exit("Impossibile disattivare il ragionamento: mancano le librerie ollama e openai")


def main():
    disable_thinking()
    # Il programma deve trovare argomenti e percorsi come se fosse avviato direttamente.
    if sys.argv[1] == "-m":
        sys.argv = sys.argv[2:]
        sys.path[0] = os.getcwd()
        runpy.run_module(sys.argv[0], run_name="__main__", alter_sys=True)
    else:
        sys.argv = sys.argv[1:]
        sys.path[0] = os.path.dirname(os.path.abspath(sys.argv[0]))
        runpy.run_path(sys.argv[0], run_name="__main__")


if __name__ == "__main__":
    main()
