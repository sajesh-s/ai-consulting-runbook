# Case study: AI product-listing generator

`Status: tested` · **Repos:** [M1.05](https://github.com/sajesh-s/ironhack-lab-api-calling-chatgpt) → [M1.06](https://github.com/sajesh-s/ironhack-day4-lab-api-calling-json) → [M2.02](https://github.com/sajesh-s/ironhack-w2-d2-lab-python-low-code/tree/refactor-product-generator) · **Date:** Dec 2026 (Ironhack labs)

One product built over three labs — the same path a client project takes: prototype → reliable API → maintainable code.

## Client problem
An e-commerce team writes titles, descriptions, feature lists and SEO keywords for every product by hand. It's slow and inconsistent.

## Discovery answers
1. **Solved before?** E-commerce platforms have basic AI writers; a custom one fits the client's style, data and catalogue size.
2. **Type of AI:** GenAI with vision (image + metadata → text). No training needed.
3. **If it fails:** low–medium stakes — a wrong claim on a product page. Human review before publishing.
4. **Scale:** cost per listing × catalogue size; batch processing.
5. **First AI project?** Assume yes → start with a small batch the team can review.

## Solution
```
client JSON request
  → validate input (Pydantic)            ── bad input: error, no API call
  → prompt (image + name, price, category)
  → OpenAI vision model, structured output
  → validate output (Pydantic)           ── rule broken: 1 retry, then error / warning
  → uniform response {status, data, errors}
```
Stack: Python, OpenAI SDK, Pydantic v2, pytest. Data: Hugging Face `ashraq/fashion-product-images-small`.

## Build, stage by stage
| Stage | Lab | What was added | Runbook recipe |
|---|---|---|---|
| 1. Prototype | M1.05 | Image encoding, prompt builder, batch loop, success/failure files. 15/15 listings in 60 s | [Calling LLM APIs](../03-build/calling-llm-apis.md) |
| 2. Reliable API | M1.06 | Input + output validation, retries, one response shape. Batch of 10: 5 succeeded, 5 rejected before any API call | [Structured outputs](../03-build/structured-outputs-and-validation.md) |
| 3. Shippable code | M2.02 | Helper functions, error messages with what/where/fix, `OpenAIWrapper` with backoff, logging, 60 tests without API | [Production-ready Python](../03-build/production-ready-python.md) |

## Results
- 15/15 listings generated in the prototype batch; invalid requests cost zero API calls.
- Test suite runs without an API key or network, so it can run in CI.

## What I'd do differently
- Use **full-size product images** — 60 px images led the model to invent materials it couldn't see.
- Add a **fact check** step: validation checks the format, not the truth.
- Agree the **length target** with the client: the model consistently wrote ~100–125 words against a 150–200 target.

## Reusable bits
- `OpenAIWrapper` (timeout + retry with backoff) · Pydantic request/response models · uniform response envelope · test fixtures for valid/invalid/malformed data.
