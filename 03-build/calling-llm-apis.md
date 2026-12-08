# Calling LLM APIs from Python

`Status: tested` · **Source:** Ironhack Week 1, Day 4 — Generative AI (3 Dec 2026); Lab M1.05 · **Last updated:** 2026-12-08

## Problem it solves
Getting an LLM into a client's system: their code sends data to a model and gets a result back that it can use, instead of someone copy-pasting into ChatGPT.

## Why the API (not the chat app)
LLMs are far too big to run on a laptop. The course's scale analogy: classic ML ≈ 10k parameters (a football pitch), deep learning ≈ 1–5M (10–50 km), BERT ≈ 110M (London → Rome), modern GPT-class ≈ trillions (NYC → Sydney → London). So you **call the API**: send a message, get a reply.

| | Playground / API | ChatGPT (consumer app) |
|---|---|---|
| Models | Many, pick per task | Pre-configured |
| Parameters | Full control (temperature, max tokens, penalties, reasoning effort…) | Fixed |
| System prompt | You write it | Hidden |
| Use it for | Prototyping, then code | General use |

Playgrounds to prototype in: OpenAI Playground, Google AI Studio (Gemini), Anthropic Console (Claude), Cohere Playground, Hugging Face chat / Inference API.

## Steps
1. **Prototype in a playground** — pick a simple task, write a basic prompt, try 2–3 models.
2. **Set up the project:** virtual env, `pip install openai python-dotenv`, API key in `.env`, `.env` in `.gitignore`. Never print or commit the key.
3. **Choose the endpoint:**
   - **Responses API** (newer, recommended): text + image input, keeps state between turns, built-in tools (file search, web search, computer use), function calling. Key params: `model`, `instructions`, `input`, `temperature`.
   - **Chat Completions API**: you send the whole conversation as `messages` each time. Still widely used and supported by most other providers.
4. **Use message roles correctly:** `developer`/`system` (your rules, highest priority) → `user` (end-user input) → `assistant` (model replies).
5. **Ask for structured output** if code will read the result → [Structured outputs & validation](structured-outputs-and-validation.md).
6. **Wrap the call:** timeout, retries with backoff, clear errors → [Production-ready Python](production-ready-python.md).
7. **Run a small batch, log successes and failures to files**, then scale.

### Minimal call (Responses API)
```python
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()                      # reads OPENAI_API_KEY from .env
client = OpenAI()

response = client.responses.create(
    model="gpt-4o-mini",
    instructions="Write a product title of at most 60 characters.",
    input="Navy blue cotton check shirt for men",
)
print(response.output_text)
```

## Newer controls (GPT-5 family, per course slides)
| Parameter | What it does | Use when |
|---|---|---|
| `verbosity` (low/medium/high) | Length of the answer without rewriting the prompt | Keep prompts stable, tune length per use case |
| `reasoning effort: minimal` | Few/no reasoning tokens → faster first token | Extraction, formatting, simple classification. Not for multi-step planning |
| Free-form function calling | Model sends raw text (code, SQL) to a tool instead of JSON | The tool naturally takes raw text |
| Context-free grammar (CFG) | Constrains output to a grammar | Output must be valid syntax |

## Code
- Lab M1.05 — vision product-listing generator (image + metadata → JSON listing, batch loop, failure log): [`product_listing_generator.ipynb`](https://github.com/sajesh-s/ironhack-lab-api-calling-chatgpt/blob/main/product_listing_generator.ipynb)
- OpenAI Python SDK reference (my fork of the official SDK — not my code): [`sajesh-s/ironhack-openai-python`](https://github.com/sajesh-s/ironhack-openai-python) → see `examples/`

## Gotchas
- **Check the data before you trust a template.** In M1.05 the Hugging Face dataset had no `price` or `image_path` column; print `df.columns` and one row first.
- **Tiny images → invented details.** ~60 px images made the model describe fabric it couldn't see. Tell the model to describe only what's visible, or use bigger images.
- Reasoning models reject some sampling parameters (temperature, penalties).
- Write successes *and* failures to files (`listings.json`, `failures.json`) so a batch never dies silently.

## Cost & scale notes
Cost = tokens in + tokens out, per model. Images cost tokens too. Estimate on a 10-item batch, then multiply.

## Related
- [Prompt engineering](prompt-engineering.md) · [LLM architectures](../02-solution-design/llm-architectures.md)
