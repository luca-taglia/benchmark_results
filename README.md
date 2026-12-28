# Risultati

Raccolta dei risultati di valutazione di modelli di generazione di codice. Ogni esecuzione (benchmark + modello + configurazione) sta in una cartella separata.

## Esecuzioni

### HumanEval+

| Cartella | Benchmark | Modello | Backend | Temp. | Data | pass@1 `base` | pass@1 `plus` |
|---|---|---|---|---|---|---|---|
| `humaneval+_qwen3_30B_A3B_no_think/` | HumanEval+ | `qwen3-30b-a3b-nothink` | Ollama | 0.0 | 2026-12-26 | 91,5% (150/164) | 87,2% (143/164) |
| `humaneval+_qwen2.5_coder_1.5B_instruct_q8_0/` | HumanEval+ | `qwen2.5-coder-1.5b-instruct:q8_0` | Ollama | 0.0 | 2026-12-27 | 66,5% (109/164) | 58,5% (96/164) |
| `humaneval+_qwen2.5_coder_7B_instruct_q5_K_M/` | HumanEval+ | `qwen2.5-coder:7b-instruct-q5_K_M` | Ollama | 0.0 | 2026-12-27 | 86,0% (141/164) | 82,3% (135/164) |

### Code2Bench

Code2Bench-2509, Python senza dipendenze: i 59 problemi [eseguiti di default](setup/README.md#problemi-eseguiti-di-default).

| Cartella | Modello | Backend | Temp. | Data | pass@1 |
|---|---|---|---|---|---|
| `code2bench_qwen2.5_coder_1.5B_instruct_q8_0/` | `qwen2.5-coder-1.5b-instruct:q8_0` | Ollama | 0.0 | 2026-12-27 | 25,4% (15/59) |
| `code2bench_qwen2.5_coder_7B_instruct_q5_K_M/` | `qwen2.5-coder:7b-instruct-q5_K_M` | Ollama | 0.0 | 2026-12-27 | 30,5% (18/59) |

### LiveCodeBench

I 70 problemi [eseguiti di default](setup/README.md#problemi-eseguiti-di-default): LeetCode, a funzione singola, pubblicati tra gennaio e aprile 2025. Nelle celle, il pass@1 per difficoltà.

| Cartella | Modello | Backend | Temp. | Data | Easy | Medium | Hard | Totale |
|---|---|---|---|---|---|---|---|---|
| `livecodebench_qwen2.5_coder_1.5B_instruct_q8_0/` | `qwen2.5-coder-1.5b-instruct:q8_0` | Ollama | 0.0 | 2026-12-27 | 5,3% (1/19) | 0,0% (0/29) | 0,0% (0/22) | 1,4% (1/70) |
| `livecodebench_qwen2.5_coder_7B_instruct_q5_K_M/` | `qwen2.5-coder:7b-instruct-q5_K_M` | Ollama | 0.0 | 2026-12-27 | 57,9% (11/19) | 3,4% (1/29) | 0,0% (0/22) | 17,1% (12/70) |

Le run di Qwen2.5-Coder su Code2Bench e LiveCodeBench erano complete: qui ci sono solo i problemi di default, estratti senza rieseguirle. I file completi sono nel commit `90f0462`.

## Struttura del repo

```
benchmark_results/
├── README.md
├── setup/                      # script e versioni comuni per eseguire i benchmark
└── <benchmark>_<modello>_<variante>/
    └── ...                     # file prodotti dal benchmark, descritti sotto
```

Esempio di nome cartella: `humaneval+_qwen3_30B_A3B_no_think` (benchmark `humaneval+`, modello `qwen3_30B_A3B`, variante `no_think`).

## File di un'esecuzione EvalPlus

I tre file corrispondono alle tre fasi: generazione grezza, codice ripulito, valutazione.

| File | Contenuto |
|---|---|
| `.raw.jsonl` | L'output del modello così come è uscito |
| `.jsonl` | Il solo codice estratto da quell'output |
| `.eval_results.json` | L'esito dei test su quel codice |

- **`.raw.jsonl`**: una riga per problema, con i campi `task_id` (es. `HumanEval/0`) e `solution`. Qui `solution` è la risposta grezza, compresi i blocchi markdown e l'eventuale testo attorno al codice.
- **`.jsonl`**: stessa struttura, ma `solution` è "sanificata": resta solo il codice Python, che è la versione testata.
- **`.eval_results.json`**: un unico oggetto JSON con:
  - `date`: data della valutazione
  - `hash`: identificativo di controllo
  - `eval`: per ogni problema, il codice testato, `base_status` e `plus_status` (pass/fail) e gli input dei test falliti (`base_fail_tests`, `plus_fail_tests`)
  - `pass_at_k`: il punteggio complessivo

## File di un'esecuzione Code2Bench

| File | Contenuto |
|---|---|
| `solutions/<id>.py` | Il codice generato per ogni problema; manca se la risposta non conteneva una funzione |
| `running_status.json` | L'esito di ogni problema, con tipo e messaggio di errore |
| `statistics.json` | Il punteggio complessivo: vale l'ultimo elemento della lista (`Total` 59, o 177 con `--full`) |

Una soluzione che importa librerie esterne conta come fallita, perché i problemi richiedono funzioni senza dipendenze.

## File di un'esecuzione LiveCodeBench

| File | Contenuto |
|---|---|
| `<nome>.json` | Per ogni problema, la risposta del modello (`output_list`) e il codice estratto (`code_list`) |
| `<nome>_eval.json` | Il punteggio complessivo: `pass@1` nel primo elemento della lista |
| `<nome>_eval_all.json` | Le risposte con l'esito di ogni problema (`pass@1`), la difficoltà (`difficulty`) e gli eventuali errori (`metadata`) |

`<nome>` è `Scenario.codegeneration_1_0.0_from-2025-01-01_functional`: numero di tentativi, temperatura, data minima dei problemi e solo problemi a funzione singola. Con `--full` diventa `Scenario.codegeneration_1_0.0`.

## Metriche

- **`base`**: i test originali del benchmark.
- **`plus`**: i test estesi di EvalPlus, molto più numerosi.
- **pass@1**: quota di problemi risolti con un solo tentativo.

Se `plus` è più basso di `base`, alcune soluzioni passano i test originali ma falliscono sui casi limite aggiunti da EvalPlus.

## Aggiungere una nuova esecuzione

Per usare tutti le stesse versioni e gli stessi parametri, eseguire i benchmark con gli script Python in [`setup/`](setup/README.md).

1. Creare una cartella `<benchmark>_<modello>_<variante>/`.
2. Copiarci i file prodotti dal benchmark, senza rinominarli. Il repo è pubblico: nei `running_status.json` di Code2Bench, togliere i percorsi personali (es. `/home/<utente>/...`).
3. Aggiungere una riga alla tabella [Esecuzioni](#esecuzioni), con i punteggi presi da `pass_at_k`. Per gli altri benchmark, che hanno un solo punteggio, vedi [dove trovarlo](setup/README.md#dove-sono-i-risultati).

Confrontare direttamente solo i punteggi ottenuti sullo stesso benchmark, [sugli stessi problemi](setup/README.md#problemi-eseguiti-di-default) e con la [stessa versione di Ollama](setup/README.md#versione).
