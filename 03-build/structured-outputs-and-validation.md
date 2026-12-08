# Structured outputs & validation (Pydantic)

`Status: tested` · **Source:** Ironhack Week 1, Day 4 — Generative AI; Lab M1.06 (3 Dec 2026) · **Last updated:** 2026-12-08

## Problem it solves
LLM output is read by other code. A model can invent new JSON keys, drop required ones or break the format, and the client's application breaks in production.

## When to use it / when NOT to use it
- ✅ Any time code (not a person) reads the model's output; any API that clients call with JSON
- ❌ Free text for a human reader — validation adds little

## Options, best first
1. **Structured Outputs** — give the API a schema (e.g. a Pydantic class); the model is constrained to it. OpenAI's recommendation.
2. **JSON mode** — guarantees valid JSON, *not* your schema. Older; avoid when Structured Outputs is available.
3. **"Please return JSON" in the prompt** — no guarantee. Last resort, always validate.

## Steps — "validate at both edges"
1. **Define the input model** (`ProductRequest`): types, required fields, ranges (e.g. `price > 0`), `extra="forbid"`.
2. **Validate the request before calling the API.** Bad input costs nothing — no API call is made.
3. **Define the output model** (`ProductListing`): field lengths, counts (e.g. exactly 5 features), word ranges.
4. **Validate the model's answer.** On a rule break: retry once, then return an error.
5. **Separate hard errors from warnings** — e.g. description under target length → accept with a warning instead of rejecting everything.
6. **Return one response shape for every request**, success or failure:
   ```json
   {"request": 7, "status": "error", "data": null,
    "errors": [{"field": "price", "type": "float_type", "message": "Input should be a valid number"}]}
   ```
   On success `errors` is `[]`; on error `data` is `null`. Client code never has to guess.
7. **Batch test** with valid, invalid and malformed files; count `succeeded / rejected_at_input / rejected_at_output / api_errors`.

### Sketch
```python
from pydantic import BaseModel, Field, ValidationError

class ProductRequest(BaseModel):
    model_config = {"extra": "forbid"}
    name: str = Field(min_length=1)
    price: float = Field(gt=0)
    category: str

class ProductListing(BaseModel):
    title: str = Field(max_length=60)
    description: str
    features: list[str] = Field(min_length=5, max_length=5)
    seo_keywords: list[str]

# Structured Outputs: the SDK turns the class into a JSON schema
resp = client.responses.parse(model="gpt-4o-mini", input=prompt, text_format=ProductListing)
listing = resp.output_parsed
```

## Code
- Lab M1.06 — request/response validation, batch handler, uniform response shape: [`json_validation_lab.ipynb`](https://github.com/sajesh-s/ironhack-day4-lab-api-calling-json/blob/main/json_validation_lab.ipynb) · test data in [`data/`](https://github.com/sajesh-s/ironhack-day4-lab-api-calling-json/tree/main/data) · results in [`outputs/batch_results.json`](https://github.com/sajesh-s/ironhack-day4-lab-api-calling-json/blob/main/outputs/batch_results.json)

## Gotchas
- **Checks test the format, not the truth.** Pydantic accepted "soft, easy to care for" for a shirt the model could not see. Format validation ≠ fact checking.
- **Models miss length targets consistently.** All 7 descriptions came back 97–124 words against a 150–200 target. Strict rules would have rejected 7/7. Decide what's an error and what's a warning.
- Course templates use **Pydantic v1** syntax (`@validator`, `.dict()`); use v2 (`@field_validator`, `.model_dump()`).

## Related
- [Calling LLM APIs](calling-llm-apis.md) · [Production-ready Python](production-ready-python.md) · [Case study: product listing generator](../case-studies/product-listing-generator.md)
