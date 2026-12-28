# Risultati

Raccolta dei risultati di valutazione di modelli di generazione di codice. Ogni esecuzione (benchmark + modello + configurazione) sta in una cartella separata.

## Esecuzioni

### HumanEval+

| Cartella | Benchmark | Modello | Backend | Temp. | Data | pass@1 `base` | pass@1 `plus` |
|---|---|---|---|---|---|---|---|
| `humaneval+_qwen3_30B_A3B_no_think/` | HumanEval+ | `qwen3-30b-a3b-nothink` | Ollama | 0.0 | 2026-12-26 | 91,5% (150/164) | 87,2% (143/164) |
| `humaneval+_qwen2.5_coder_1.5B_instruct_q8_0/` | HumanEval+ | `qwen2.5-coder-1.5b-instruct:q8_0` | Ollama | 0.0 | 2026-12-27 | 66,5% (109/164) | 58,5% (96/164) |
| `humaneval+_qwen2.5_coder_7B_instruct_q5_K_M/` | HumanEval+ | `qwen2.5-coder:7b-instruct-q5_K_M` | Ollama | 0.0 | 2026-12-27 | 86,0% (141/164) | 82,3% (135/164) |
| `humaneval+_deepseek_r1_8B_0528_qwen3_q4_K_M_no_think/` | HumanEval+ | `deepseek-r1-8b-nothink:q4_K_M` | Ollama | 0.0 | 2026-12-28 | 79,9% (131/164) | 72,0% (118/164) |

### Code2Bench

Code2Bench-2509, solo problemi Python senza dipendenze: 177 dei 217 originali ([perché](setup/README.md#casi-di-test-di-code2bench)).

| Cartella | Modello | Backend | Temp. | Data | pass@1 |
|---|---|---|---|---|---|
| `code2bench_qwen2.5_coder_1.5B_instruct_q8_0/` | `qwen2.5-coder-1.5b-instruct:q8_0` | Ollama | 0.0 | 2026-12-27 | 26,0% (46/177) |
| `code2bench_qwen2.5_coder_7B_instruct_q5_K_M/` | `qwen2.5-coder:7b-instruct-q5_K_M` | Ollama | 0.0 | 2026-12-27 | 31,6% (56/177) |
| `code2bench_deepseek_r1_8B_0528_qwen3_q4_K_M_no_think/` | `deepseek-r1-8b-nothink:q4_K_M` | Ollama | 0.0 | 2026-12-28 | 32,8% (58/177) |

### LiveCodeBench

Versioni v5 e v6: 342 problemi pubblicati tra settembre 2024 e aprile 2025, 125 da LeetCode e 217 da AtCoder. Nelle celle, il pass@1 per difficoltà.

| Cartella | Modello | Backend | Temp. | Data | Easy | Medium | Hard | Easy + medium | Totale |
|---|---|---|---|---|---|---|---|---|---|
| `livecodebench_qwen2.5_coder_1.5B_instruct_q8_0/` | `qwen2.5-coder-1.5b-instruct:q8_0` | Ollama | 0.0 | 2026-12-27 | 27,4% (23/84) | 2,9% (3/104) | 0,0% (0/154) | 13,8% (26/188) | 7,6% (26/342) |
| `livecodebench_qwen2.5_coder_7B_instruct_q5_K_M/` | `qwen2.5-coder:7b-instruct-q5_K_M` | Ollama | 0.0 | 2026-12-27 | 54,8% (46/84) | 8,7% (9/104) | 2,6% (4/154) | 29,3% (55/188) | 17,3% (59/342) |
| `livecodebench_deepseek_r1_8B_0528_qwen3_q4_K_M_no_think/` | `deepseek-r1-8b-nothink:q4_K_M` | Ollama | 0.0 | 2026-12-28 | 52,4% (44/84) | 8,7% (9/104) | 0,6% (1/154) | 28,2% (53/188) | 15,8% (54/342) |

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
| `statistics.json` | Il punteggio complessivo: vale l'ultimo elemento della lista (`Total` 177) |

Una soluzione che importa librerie esterne conta come fallita, perché i problemi richiedono funzioni senza dipendenze.

## File di un'esecuzione LiveCodeBench

| File | Contenuto |
|---|---|
| `Scenario.codegeneration_1_0.0.json` | Per ogni problema, la risposta del modello (`output_list`) e il codice estratto (`code_list`) |
| `Scenario.codegeneration_1_0.0_eval.json` | Il punteggio complessivo: `pass@1` nel primo elemento della lista |
| `Scenario.codegeneration_1_0.0_eval_all.json` | Le risposte con l'esito di ogni problema (`pass@1`), la difficoltà (`difficulty`) e gli eventuali errori (`metadata`) |

Nel nome dei file, `1` è il numero di tentativi e `0.0` la temperatura.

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

Confrontare direttamente solo i punteggi ottenuti sullo stesso benchmark.
