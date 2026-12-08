# Prompt engineering

`Status: tested` · **Source:** Ironhack Week 2, Day 1 (7 Dec 2026); Lab M2.01 · **Last updated:** 2026-12-08

**Big idea:** an LLM and your phone's autocomplete both predict the next token. What makes an LLM useful is how much **control** you have over it. Prompting is one lever; sampling parameters (temperature, top-p, max_tokens…) are the other. → See [Prompt troubleshooting](prompt-troubleshooting.md).

## When to use it / when NOT to use it
- ✅ Always the first lever — cheapest and fastest to change
- ❌ Don't try to prompt your way out of missing knowledge → use RAG. Don't prompt for strict structure when the API offers structured outputs → use those.

## Steps
1. **Start zero-shot** — clear task description, no examples.
2. **Add a role** if expertise level or vocabulary matters.
3. **Show, don't describe** — add one or a few examples if format/tone is off.
4. **Ask for step-by-step reasoning** for multi-step logic (or use a reasoning model).
5. **Put the key instruction last** (recency bias) and specify length and format explicitly.
6. **Test on a fixed set of inputs, several runs each** — outputs aren't deterministic.
7. **Save the winner** as a versioned template in Git.

## How to test a prompt properly (from Lab M2.01)
1. **Fix everything except the prompt:** same test input, model and temperature.
2. **Test at the default temperature (1.0), not 0.** At temperature 0 a broken prompt gave the same *wrong* answer 10/10 times and looked stable.
3. **Run each version 5+ times** and save every output to a file (`runs.csv`: step, task, version, model, temperature, run, output).
4. **Measure** — valid format (e.g. valid JSON, allowed label), required fields present, and consistency (share of runs matching the most common output). For generated text, use field-level checks (length range, sections, price present); exact match is too strict.
5. **Change one variable at a time**, re-run, compare.
6. **Test on new inputs** before declaring a winner — a prompt that passes on one input can fail on variations.

**What the lab showed (gpt-4o-mini, 15 runs per version):**
| Task | v1 (naive) | Fix that worked | Final |
|---|---|---|---|
| Sentiment | 0/15 valid labels, 20% consistent | Fixed label set + output format; few-shot (v3) | 15/15, 100%; 74/75 across all inputs |
| Product description | Invented specs 15/15 | "Use only given facts" + structure; few-shot template (v3) | All rules met 15/15; 60/60 across inputs |
| Data extraction | 0/15 valid JSON | Explicit JSON schema (v2) | 15/15, 100%; 60/75 across inputs |

- **Few-shot** fixed length targets by giving a template to copy — it didn't copy phrases.
- **Chain-of-thought hurt extraction** on new inputs (24/45): the reasoning steps invented missing information. Kept the simpler v2.
- Remaining failures were a **schema gap** (item vs. box damage), not a prompt wording problem — fix the schema.

## Core techniques
| Technique | What it is | When to use it |
|---|---|---|
| **Zero-shot** | Clear task description, no examples | Default — try first |
| **One-shot** | One worked example, then the real question | Format/tone hard to describe, easy to show |
| **Few-shot** | Several worked examples | Consistent style, format or labels (classification, extraction) |
| **Role prompting** | A persona ("a senior data scientist") | Expertise level, vocabulary, point of view |
| **Emotional prompting** | Stakes added ("this matters for my career") | Shifts tone; small, model-dependent effect |
| **Chain-of-Thought** | Step-by-step reasoning before the answer | Maths, logic, multi-step tasks |
| **RAG** | Retrieved facts injected into the prompt | Factual or current answers (Week 3) |
| **ReAct** | Reason → Act (tool call) → Observe → repeat | Agents and tool use (Week 3) |

**Few-shot pattern**
```
Q: What is prompt engineering?
A: The practice of crafting inputs that steer a model toward the output you want.
Q: Why is it useful?
A: It improves accuracy, relevance and task fit.
Q: <your real question>
A:
```

## Model biases to design around
| Bias | Tendency | Counter-move |
|---|---|---|
| Recency | Most attention to the end of the prompt | Key instruction last; repeat critical rules at the end |
| Sycophancy | Agrees with the user | Ask neutrally; ask it to argue the other side |
| Verbosity | Long answers | Set a length; max_tokens |
| List-making | Bullets by default | "Answer in prose paragraphs" |
| Hedging | Caveats and disclaimers | "Be direct. No disclaimers" |
| Positivity | Plays down risks | Explicitly ask for risks and downsides |
| Authority | Trusts official-sounding sources | Ask it to judge evidence, not the source |
| Anchoring | Sticks to its first interpretation | Fresh chat, or "reframe this" |
| Format rigidity | Stock templates | Give the exact structure |

## Always consider
- **Knowledge limits:** training cutoffs, hallucinations
- **Technical limits:** context and output length — more context is *not* always better
- **Ethics:** inherited bias and toxicity
- **Security — prompt injection:** hidden instructions in user content, documents, images or web pages trying to override the system prompt. Anything that reads untrusted content needs a defence.

## Advanced
- **Automatic prompt generation:** one model writes/refines prompts for another
- **LLM-as-a-Judge:** a prompt that scores another model's output (Weeks 3, 4, 6)

## Code
- Lab M2.01 — repeated-run testing harness and prompt versions v1→v3 (branch `lab-prompt-engineering`): [`prompt_engineering_lab.ipynb`](https://github.com/sajesh-s/ironhack-w2-d1-lab-prompt-engineering/blob/lab-prompt-engineering/prompt_engineering_lab.ipynb) — helpers `call_openai`, `run_repeated`, `save_runs`, `consistency`, `run_and_record`
- Results: [`results/runs.csv`](https://github.com/sajesh-s/ironhack-w2-d1-lab-prompt-engineering/blob/lab-prompt-engineering/results/runs.csv) · [`step13_final_report.csv`](https://github.com/sajesh-s/ironhack-w2-d1-lab-prompt-engineering/blob/lab-prompt-engineering/results/step13_final_report.csv)
- Sampling-parameter presets: [`code/prompt-presets/presets.py`](../code/prompt-presets/presets.py)

## Gotchas
- **"Third person beats first person for roles"** is a heuristic, not a finding — vendor docs use "You are…". Test both.
- Prompts are **model-dependent** — re-test when switching models.
- Cut filler to save tokens: "Could you please help me understand…" (8 tokens) → "Explain…" (2).
