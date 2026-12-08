# Prompt troubleshooting (prompt + sampling parameters)

`Status: draft` · **Source:** Ironhack Week 2 (Dec 2026) · **Last updated:** 2026-12-08

## Symptom → fix
| Problem | Fixes | Better fix |
|---|---|---|
| Hallucination | Lower temperature; add examples | Ground with RAG and allow "I don't know" — temperature 0 makes output *consistent*, not *true* |
| Off-topic | Stronger system message | top-p mainly narrows word choice; drift is usually a prompt problem |
| Too verbose | max_tokens; stop sequences; explicit length | — |
| Repetitive | Raise frequency/presence penalties | — |
| Inconsistent | temperature = 0; fixed seed | Also: tighter format spec, few-shot examples |
| Wrong format | JSON mode / structured outputs | Prefer structured outputs over "please return JSON" |

## Parameter cheat sheet ("Describe a pencil" exercise)
| Goal | Settings |
|---|---|
| Most boring | temperature 0, no penalties |
| Most creative | high temperature, high penalties |
| Most concise | low max_tokens, stop sequences |
| Most verbose | high max_tokens, negative penalties |
| Most focused | top_p 0.1 |
| Most random | temperature 2.0 |

Ranges (OpenAI): temperature 0–2, penalties −2 to 2. Reasoning models ignore or reject some of these — use a standard chat model to experiment.

## Code
- [`code/prompt-presets/presets.py`](../code/prompt-presets/presets.py)
