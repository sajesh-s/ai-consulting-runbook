# Scoping and change control

`Status: draft` · **Source:** Ironhack Week 2, Day 3 (9 Dec 2026) — Project management for AI projects · **Last updated:** 2026-12-09

## Problem it solves
Scope creep: continuous or uncontrolled growth in a project's scope, usually after it starts. In AI projects it's worse because "done" is fuzzy and every demo sparks new ideas.

## When to use it / when NOT to use it
- ✅ From the proposal onward, on every engagement
- ❌ Not a reason to refuse change; the goal is that every change is a decision with a known cost

## Steps
1. **Write objectives that are** precise, comprehensible, positive, quantifiable and solution-neutral. Cover quality, time, cost, and whether the project is quality-first or quantity-first.
2. **Define Done as measurable eval thresholds** (e.g. "≥ 90% correct routing on the 200-ticket test set, cost ≤ €0.02 per ticket"), plus acceptance criteria the client signs.
3. **Agree the triple constraint:** scope, time and cost, with quality in the middle. Ask which corner the client will give on. A PoC or MVP shows which one to protect.
4. **Keep one source of truth** (configuration management): the current scope, specs and decisions, updated every time something changes.
5. **Assess every change request** (change management). Not every change needs action, but every change deserves assessment.
6. **Run change control:** identify → describe → classify impact (time, cost, quality, risk) → assess → get approval → implement → verify it worked.
7. **Track progress against plan** (project controlling) on time, cost and quality.

## Gotchas
- Gen AI progress is hard to measure: what is "50% of prompt engineering" if another part fails? Track progress by eval results, not tasks completed.
- Quality that passed testing can drop in production after a provider model update. Re-run evals on a schedule.
- Engineers and researchers need autonomy: explain why it matters, define acceptance criteria and Done clearly, remove obstacles, protect their working conditions.

## Related
- [Project management basics](project-management-basics.md) · [Cost estimation](../02-solution-design/cost-estimation.md) · [Risk register](../04-deploy-and-operate/risk-register.md)
