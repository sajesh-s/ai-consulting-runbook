# Cost estimation for Gen AI projects

`Status: draft` · **Source:** Ironhack Week 2, Day 3 (9 Dec 2026) — Project management for AI projects · **Last updated:** 2026-12-09

## Problem it solves
Gen AI costs are less intuitive than normal software costs: they scale with usage, hide in places teams forget, and cascade. An overspent build leaves no money for guardrails; an underestimated per-call price with no alert burns the annual budget in weeks.

## When to use it / when NOT to use it
- ✅ Every proposal or quote, and again after the PoC with real numbers
- ✅ Before go-live, to set cost alerts
- ❌ Not a substitute for measuring: once a PoC runs, its recorded costs beat any estimate

## Prerequisites
- Expected calls per month (low / expected / high)
- Average prompt and completion tokens per call (measure from 20+ real test calls)
- Current model prices (input and output priced separately; check the provider's page, they change)
- Team day rate and expected person-months

## Steps
1. **Pick the unit that fits the project:** $ per 1M tokens · $ per GPU-hour (fine-tuning, self-hosting) · $ per 1,000 documents ingested (RAG) · $ per monthly active user (assistant).
2. **List every cost bucket**, not just the model:
   | Bucket | Examples |
   |---|---|
   | Data | cleaning, chunking, embedding, storage |
   | Model | experiments for model selection, RAG, prompt engineering |
   | Application | API integrations, orchestration (LangChain, n8n) |
   | Evaluation | LLM-as-judge, human review |
   | Ops | monitoring, logging, token tracking, cost alerts (LangSmith) |
   | Compliance | audits, PII filtering, guardrails |
3. **Split variable vs fixed.** Variable: inference, GPU/TPU, energy if self-hosted, cloud fees, vector DB queries. Fixed: salaries, licences, reserved instances, insurance, product liability.
4. **Calculate:**
   - Monthly inference = (prompt tokens × input price + completion tokens × output price) × calls/month
   - Build = (documents × embedding cost/doc) + (person-months × working days/month × day rate) + (monthly infra × months to launch)
   - Rough total for year one = build + 12 × monthly run cost
5. **Run scenarios at 1×, 10× and 100× usage.** Agree with the client which one the budget covers.
6. **Ring-fence evaluation, ops and guardrails** in the budget so they aren't what's left over.
7. **Set cost alerts** (daily and monthly) before launch.
8. **Re-estimate after the PoC, MVP and pilot** using recorded actuals.

## Code
- [`aikit.costs`](https://github.com/sajesh-s/ai-toolkit/blob/v0.2.0/src/aikit/costs.py) (v0.2.0): `monthly_inference_cost()`, `build_cost()`, `scenarios()`, `budget_runway()`

## How to test it
Cross-check one month of the estimate against the provider's usage dashboard during the PoC. If it's off by more than 30%, find out why before quoting.

## Gotchas
- The lecture's build formula multiplies person-months by a *day* rate; add working days per month (~20) or the labour cost is 20× too low.
- Output tokens usually cost several times more than input tokens. A blended price hides that.
- A cost spike can mean success (usage) or failure (an agent stuck in a loop). Alert on both and check which.
- A provider model update can change cost and quality without warning. Pin model versions where you can.

## Cost & scale notes
Illustrative: $0.03 per call × 1,000 calls/day ≈ $900/month ≈ $11,000/year. At 10× usage that's $110,000.

## Related
- [Risk register](../04-deploy-and-operate/risk-register.md) · [Scoping and change control](../05-client-delivery/scoping-and-change-control.md) · [Problem breakdown](../01-discovery/problem-breakdown-checklist.md) (scale questions)
