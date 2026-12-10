# Best practices — rules of thumb

One line each. Link to the full entry where there is one.

## Discovery
- Ask "was this solved before?" first — buy beats build, and non-AI fixes beat AI. → [checklist](01-discovery/problem-breakdown-checklist.md)
- Size the failure cost before choosing the solution; high stakes = human in the loop.
- First-time AI organisations: start small and ship a visible win.
- Run the 7-point project check first; if any answer is no, it's not a project yet. → [checklist](01-discovery/problem-breakdown-checklist.md)
- Map stakeholders by influence and how affected they are; end users are often low influence but highly affected.
- For audio projects, ask about speakers, languages, jargon and recording quality up front. → [STT](03-build/speech-to-text.md)

## Solution design
- Classic ML is cheaper, more predictable and easier to maintain than GenAI — consider it first for prediction problems. → [model selection](02-solution-design/classic-ml-model-selection.md)
- Start with the simplest model that could work; move up only when it's "not working".
- Tree ensembles are a strong, low-prep baseline for messy tabular data; distance-based models need scaling.
- Pick the metric with the client before training, based on what a mistake costs. → [metrics](02-solution-design/evaluation-metrics.md)
- 99% accuracy on imbalanced data is a red flag, not a result.
- Frontier APIs for hard reasoning; hybrid/open models for volume, latency, long docs or self-hosting. → [architectures](02-solution-design/llm-architectures.md)
- Privacy requirements decide the hosting option, not the other way round.
- Voice cloning needs written consent — always. → [TTS](03-build/text-to-speech.md)
- Quote with a cost model at 1×, 10× and 100× usage, input and output tokens priced separately. → [cost estimation](02-solution-design/cost-estimation.md)
- Ring-fence budget for evaluation, ops and guardrails; never let them be what's left over.

## Build
- Prototype in a playground, then move to code. → [Calling LLM APIs](03-build/calling-llm-apis.md)
- Check the data's real columns before trusting a template (`df.columns` + one row).
- Prompting is empirical: change one variable at a time, keep input/model/temperature fixed, save every output. → [prompting](03-build/prompt-engineering.md)
- Test prompts at default temperature — temperature 0 can hide a broken prompt.
- Zero-shot first; add examples only when the format or tone is off.
- Put the key instruction last.
- Chain-of-thought can make extraction worse by inventing missing data — test it, don't assume.
- Temperature 0 gives consistency, not truth — ground with RAG for facts. → [troubleshooting](03-build/prompt-troubleshooting.md)
- Use structured outputs instead of asking nicely for JSON. → [validation](03-build/structured-outputs-and-validation.md)
- Validate at both edges: check input before spending an API call, check output before trusting it.
- Validation checks format, not truth.
- Return one response shape for every request, success or failure.
- Never fail silently: stop and say where if everything is blocked; skip, report and continue if one item fails. → [production-ready Python](03-build/production-ready-python.md)
- One retry layer, retry only retryable errors, with exponential backoff.
- Test each function with known input before wiring everything together.
- Write tests that run without the API key.
- Version prompts in Git like code.
- Anything that reads untrusted content needs a prompt-injection defence.
- One goal per AI chat; review each increment before the next. → [AI-assisted development](03-build/ai-assisted-development.md)
- Turn any workflow done twice into a skill; one job per skill, with a "Not for…" line in the description. → [agent skills](03-build/agent-skills.md)
- Test skills with should-load *and* should-not-load phrases in a fresh session.
- Keep 10–15 skills (max 20) and improve them; more confuses the agent. → [agent skills](03-build/agent-skills.md)
- Only install skills from sources you trust; they can carry scripts.
- Put style rules in a skill, not in custom instructions, so they don't apply to code.

## Operate
- Know the cost per request at 10x and 100x before going live, and set cost alerts.
- Keep a risk register (probability × impact, one strategy each) and review it at kickoff, build and production. → [risk register](04-deploy-and-operate/risk-register.md)
- A cost spike can mean success or a loop — alert on it and check which.
- Decide who maintains it after handover — before you build it.

## Client delivery
- Write Definition of Done as measurable eval thresholds the client signs. → [scoping](05-client-delivery/scoping-and-change-control.md)
- Every change request gets assessed; not every one gets built.
- Track Gen AI progress by eval results, not tasks completed.
- In a matrix organisation the PM has the least authority; get the functional managers on side early. → [PM basics](05-client-delivery/project-management-basics.md)
- Give feedback only when it's wanted, about your own experience, specific, and on things that can change.
