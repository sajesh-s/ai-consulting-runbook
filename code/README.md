# Code index

Small snippets live in this folder. Full lab and project code lives in its own repo.

## Ironhack lab repos

| Week/Day | Topic | Repo (branch with the work) | Main file | Runbook entry |
|---|---|---|---|---|
| W1 D2 | AI literacy & Python | [lab-programming-foundations](https://github.com/sajesh-s/lab-programming-foundations) (`main`) | `homeguard_system.ipynb` | — |
| W1 D3 | ML & neural networks | [lab-sklearn-model-training](https://github.com/sajesh-s/lab-sklearn-model-training) (`main`) | `breast_cancer_knn.ipynb`, `churn_prediction.ipynb` | [Model selection](../02-solution-design/classic-ml-model-selection.md), [Metrics](../02-solution-design/evaluation-metrics.md) |
| W1 D4 | Generative AI — API calls | [ironhack-lab-api-calling-chatgpt](https://github.com/sajesh-s/ironhack-lab-api-calling-chatgpt) (`main`) | `product_listing_generator.ipynb` | [Calling LLM APIs](../03-build/calling-llm-apis.md) |
| W1 D4 | Generative AI — JSON validation | [ironhack-day4-lab-api-calling-json](https://github.com/sajesh-s/ironhack-day4-lab-api-calling-json) (`main`) | `json_validation_lab.ipynb` | [Structured outputs](../03-build/structured-outputs-and-validation.md) |
| W1 D4 | OpenAI SDK (fork, reference only) | [ironhack-openai-python](https://github.com/sajesh-s/ironhack-openai-python) | `examples/` | [Calling LLM APIs](../03-build/calling-llm-apis.md) |
| W1 D5 | STT with Whisper | [ironhack-day5-lab-whisper-stt](https://github.com/sajesh-s/ironhack-day5-lab-whisper-stt/tree/lab-m1-07-whisper-stt) (`lab-m1-07-whisper-stt`) | `whisper_stt.ipynb` | [Speech-to-text](../03-build/speech-to-text.md) |
| W2 D1 | Prompt engineering | [ironhack-w2-d1-lab-prompt-engineering](https://github.com/sajesh-s/ironhack-w2-d1-lab-prompt-engineering/tree/lab-prompt-engineering) (`lab-prompt-engineering`) | `prompt_engineering_lab.ipynb` | [Prompt engineering](../03-build/prompt-engineering.md) |
| W2 D2 | AI automations / refactoring | [ironhack-w2-d2-lab-python-low-code](https://github.com/sajesh-s/ironhack-w2-d2-lab-python-low-code/tree/refactor-product-generator) (`refactor-product-generator`) | `product_generator_refactored.py`, `openai_wrapper.py` | [Production-ready Python](../03-build/production-ready-python.md) |
| W2 D3 | Agent skills — reflection skills | [ironhack-w2-d3-lab-learning-environment-skills](https://github.com/sajesh-s/ironhack-w2-d3-lab-learning-environment-skills/tree/lab-submission) (`lab-submission`) | `skills/*/SKILL.md`, `lab_proof.md` | [Agent skills](../03-build/agent-skills.md) |

> Links to branches can break if a branch is deleted after merging. Once a lab is final, tag it (`git tag v1.0 && git push --tags`) and switch links to `/tree/v1.0/`.

## Snippets in this folder
- [`prompt-presets/presets.py`](prompt-presets/presets.py) — same prompt, different sampling settings
