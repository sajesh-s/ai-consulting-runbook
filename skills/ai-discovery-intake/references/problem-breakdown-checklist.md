# Problem breakdown checklist

> Copy of `01-discovery/problem-breakdown-checklist.md` in the runbook. Keep the two in sync.

`Status: draft` · **Source:** Ironhack Week 1, Day 1 (1 Dec 2026), expanded with follow-up questions; project check and stakeholders from Week 2, Day 3 (9 Dec 2026) · **Last updated:** 2026-12-09

**Use it:** in the first client conversation, before proposing any solution. Break the problem down to its core.

## 0. Is it actually a project?
All seven must be yes, otherwise it's operations, a one-off task, or not ready to scope:
- [ ] Defined goal · limited resources · interdisciplinary · someone responsible for the results
- [ ] Complex · novel · defined start and end
- [ ] Which outside factors matter? (PESTLE: political, economic, sociological, technological, legal, ecological)

## 1. Was this problem solved before?
- [ ] Is there an off-the-shelf tool/SaaS that already does this? (Buy vs build)
- [ ] Has the client tried before? What failed and why?
- [ ] Could a non-AI fix (process change, rules, automation) solve it cheaper?

## 2. What type of AI does it require?
- [ ] Rules/automation (n8n, Zapier) vs classic ML (prediction/classification) vs GenAI (LLM, RAG, agents)
- [ ] What data exists, where does it live, and is it clean/accessible?
- [ ] Hosted API vs EU provider (Mistral, Cohere) vs self-hosted/open-source — driven by privacy needs

→ Next: [Classic ML model selection](https://github.com/sajesh-s/ai-consulting-runbook/blob/main/02-solution-design/classic-ml-model-selection.md) · [LLM architectures](https://github.com/sajesh-s/ai-consulting-runbook/blob/main/02-solution-design/llm-architectures.md)

## 3. What are the consequences if it fails?
- [ ] Low stakes (internal draft) vs high stakes (customer-facing, legal, medical, financial)
- [ ] Human **in** the loop (approves each output) or human **on** the loop (monitors)?
- [ ] Fallback plan when the AI is wrong; accuracy, bias and fairness checks
- [ ] EU AI Act risk category

## 4. Will it be able to scale?
- [ ] Cost per request at 10x / 100x volume
- [ ] Latency, rate limits, vendor lock-in
- [ ] Who maintains and monitors it after handover?

## 5. Is this the organisation's first interaction with AI?
- [ ] If yes: start small, quick visible win, invest in AI literacy/training
- [ ] Change management: who will use it, and do they trust it?
- [ ] Existing policies on data, privacy, tool usage

## 6. Who are the stakeholders?
Place each person or group by influence (x) and how much they're affected (y):
| Quadrant | Position | Involve them as |
|---|---|---|
| I | High influence, highly affected | Steering committee or project team |
| II | High influence, less affected | Core team members |
| III | Low influence, highly affected (often end users) | Advisory panel; regular, proactive updates |
| IV | Low influence, less affected | Summarised updates when relevant |

→ Next: [Cost estimation](https://github.com/sajesh-s/ai-consulting-runbook/blob/main/02-solution-design/cost-estimation.md) · [Risk register](https://github.com/sajesh-s/ai-consulting-runbook/blob/main/04-deploy-and-operate/risk-register.md)

## Output
A one-page problem statement: the problem, the type of solution, the risk level, the scale target, the organisation's AI maturity, and the stakeholder map. This becomes the first section of the proposal.
