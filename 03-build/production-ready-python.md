# Production-ready Python: from hacky script to "we could ship this"

`Status: tested` · **Source:** Ironhack Week 2, Day 2 — Python for Low Code (8 Dec 2026); Lab M2.02 · **Last updated:** 2026-12-08

## Problem it solves
Most AI prototypes are one long notebook that fails silently. Clients need code that can be maintained, tested and trusted after you leave.

## Why it matters: technical debt
Technical debt = the future cost of today's shortcuts. You borrow time now and pay it back later, usually with interest. AI-generated code makes it easy to pile up debt fast. Managing it is one of the key skills for using AI at work.
- **Greenfield** (new project, no legacy) → easier for AI, lower risk.
- **Brownfield** (existing systems and constraints) → harder for AI, higher risk; read and map the code first.

## Steps
1. **Analyse the existing code** — list issues and rank them (a `refactoring_checklist.md`). Fix what matters, not everything.
2. **Extract helper functions** — one job each, clear inputs and outputs (e.g. `load_json_file`, `validate_product_data`, `create_product_prompt`, `parse_api_response`, `format_output`).
3. **Separate concerns** — validation, API calls and business logic in different functions; `main()` only wires them together.
4. **Error handling that says what, where and how to fix it:**
   - Error that stops everything (missing file, bad API key) → stop and say where.
   - Error that affects one item (one bad product) → skip it, report it, continue.
5. **Wrap the API client** — timeout, retries with **exponential backoff** for retryable errors only (rate limit, timeout, connection, 5xx); set the SDK's own `max_retries=0` so there's one retry layer.
6. **Log** — console at INFO/WARNING, full DEBUG to a file.
7. **Test without the API** — `pytest` with mocked API calls: valid, invalid and malformed inputs, and each error type. Fast, free, runs in CI.
8. **Document how to run it** — `requirements.txt`, `.env` for the key, one command per use.

## Design patterns for GenAI (from the course — learn as they come up)
Prompt management · prompt chaining · few-shot example selection · output validation and retry · model routing · semantic caching · token optimisation · context window management · streaming with a safety buffer · specialised agents · version migration · LangChain.

General principle: **don't reinvent the wheel** — encapsulate details, prefer composition, code against interfaces, keep it easy to extend.

## Code
- Lab M2.02 (branch `refactor-product-generator`): [repo](https://github.com/sajesh-s/ironhack-w2-d2-lab-python-low-code/tree/refactor-product-generator)
  - Before: [`starter_code.py`](https://github.com/sajesh-s/ironhack-w2-d2-lab-python-low-code/blob/refactor-product-generator/starter_code.py) → After: [`product_generator_refactored.py`](https://github.com/sajesh-s/ironhack-w2-d2-lab-python-low-code/blob/refactor-product-generator/product_generator_refactored.py)
  - Reusable client: [`openai_wrapper.py`](https://github.com/sajesh-s/ironhack-w2-d2-lab-python-low-code/blob/refactor-product-generator/openai_wrapper.py) (`OpenAIWrapper`: timeout, retry with backoff)
  - Tests (60, no API key needed): [`tests/`](https://github.com/sajesh-s/ironhack-w2-d2-lab-python-low-code/tree/refactor-product-generator/tests)
  - Analysis: [`refactoring_checklist.md`](https://github.com/sajesh-s/ironhack-w2-d2-lab-python-low-code/blob/refactor-product-generator/refactoring_checklist.md)

## Gotchas
- Don't double-retry: SDK retries + your retries multiply waiting time and cost.
- Only retry errors that can succeed on a second try; a bad API key never will.
- Model output isn't deterministic — test the *shape* of results, not exact wording.

## Related
- [AI-assisted development](ai-assisted-development.md) · [Structured outputs & validation](structured-outputs-and-validation.md)
