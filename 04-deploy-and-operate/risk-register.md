# Risk register for AI projects

`Status: draft` · **Source:** Ironhack Week 2, Day 3 (9 Dec 2026) — Project management for AI projects · **Last updated:** 2026-12-09

**Use it:** at kickoff, again during the build, and again in production. Risks change when real users arrive and when models are updated.

## Why AI projects need more of this
- Tech projects are riskier than average; Gen AI is riskier still. Most of it didn't exist 12–24 months ago.
- Uncertain events: model updates, provider changes.
- Unrealistic expectations about what AI can do.
- A software bug exists or it doesn't, and a test catches it. AI fails by being *slightly* wrong, biased or harmful, which needs evals and monitoring to catch.

## 1. List what could go wrong (risk workshop)
- [ ] Model failure: wrong, biased or harmful output; hallucination
- [ ] Data issues: quality, access, privacy, drift
- [ ] User misuse: prompt injection, using it outside its purpose
- [ ] Model choice: vendor lock-in, deprecation, price changes, silent quality changes
- [ ] Cost: usage higher than planned, loops
- [ ] Legal and compliance: GDPR, EU AI Act category, contract liability
- [ ] Adoption: users don't trust or don't use it

## 2. Score each risk
- [ ] Probability (low / medium / high)
- [ ] Financial impact
- [ ] Reputational impact
- [ ] Can it be blocked before it happens?

## 3. Pick one strategy per risk
| Strategy | When | AI example |
|---|---|---|
| **Avoid** | High probability and high impact | Don't automate that decision; keep it human |
| **Reduce** (lower probability) | High probability | Evals, monitoring, human in the loop, red teaming, prompt-injection protection |
| **Mitigate** (lower impact) | High impact | Roll back the model version; kill switch if quality drops |
| **Transfer** | High impact, low probability | Contract with a monitoring vendor; insurance; liability clauses |
| **Accept** | Low probability and low impact | Monitor only, no active measures |

## Output
A table: risk · probability · impact · strategy · owner · next review date. It goes into the proposal and is reviewed at every phase.

## Related
- [Cost estimation](../02-solution-design/cost-estimation.md) · [Problem breakdown](../01-discovery/problem-breakdown-checklist.md) (consequences of failure)
