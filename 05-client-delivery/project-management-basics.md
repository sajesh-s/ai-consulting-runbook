# Project management basics for AI engagements

`Status: draft` · **Source:** Ironhack Week 2, Day 3 (9 Dec 2026) — Project management for AI projects · **Last updated:** 2026-12-10

Reference entry: the vocabulary and models a client's project manager will expect me to know.

## Is it a project?
All seven must be yes: defined goal · limited resources · interdisciplinary · someone responsible for results · complex · novel · defined start and end. Otherwise it's operations, a task, or not ready to scope. (Also in the [discovery checklist](../01-discovery/problem-breakdown-checklist.md).)

**Types:** investment (new assets) · organisational (new structures or processes) · R&D (new knowledge or product improvement). AI can touch all three.

## Methods
| Method | How it runs | Fit |
|---|---|---|
| Traditional | Sequential cycle | Stable, well-understood work |
| Waterfall | Phases in sequence, documentation-heavy | Fixed scope, regulated work |
| **Agile** | Iterative, self-coordinating | **Most AI projects** |

## Organisation structures
| Structure | PM authority | Example |
|---|---|---|
| Functional | Low | Separate data-eng, ML and client-relations departments |
| Pure project | High | Dedicated team for one client's AI transformation |
| Matrix | Lowest (people report to their functional managers) | ML engineer on three client projects, reporting to the head of AI |

## Project files
- **Before:** people (manager, team, steering committee, client, partners) · definition (quotation, objectives, contract terms, specs) · calendar (phases, milestones, WBS, costs, risks, resources)
- **During:** activity updates · work packages · project reports · updated cost calculation
- **End:** final invoicing · QA and acceptance · actual cost · product · evaluation · knowledge gained

## Roles
- **Steering committee:** sets strategy, not involved in operations.
- **Project manager:** owns the whole lifecycle and should sit with the delivery team. AI can help map risks and estimate, but communication, problem solving with limited resources, collaboration and strategic decisions stay with the human.

## Decision styles
Participative (everyone involved) · discursive (PM listens to all, then resolves) · repressive (PM decides alone).

## WBS, float and critical path
1. Break the work into a hierarchy of activities; mark which run in sequence, in parallel or independently.
2. Estimate each activity, then optimise the schedule.
- **Total float** = LST − EST: how long an activity can slip without moving the end date.
- **Free float** = EST of successor − EFT: how long it can slip without delaying the next activity.
- **Critical path:** the zero-float chain; any slip moves the end date.
Tech estimates are messy, which is why Agile exists; use the critical path to know which delays matter.

## Contracts (vocabulary, not legal advice)
- Clauses: acceptance, warranty, exclusion of liability, limitation of defect claims.
- Types: contract of sale (deliver an item) · contract for service (perform a service) · contract for work and service (produce an item).
- Contract autonomy differs by country ("not forbidden = allowed" in the UK, Germany, Switzerland). For Dutch clients, check with a lawyer.

## Status presentations
- The real message: we're competent, it's under control, keep working with us.
- Structure: status quo → why change → how we change it so everyone is satisfied. Or: who, what, where, when, why.
- Mind the room (comfort, audio, formality) and the slot (first thing and last thing are harder).
- Every message works on four levels: factual, appeal, relationship, self-revealing. Informal communication matters a lot and depends on culture.
- Slides: clear and uncluttered. Don't overuse AI in the deck; clients notice, and the human touch is part of the message.

## Feedback (with clients and the team)
| Receiving | Giving |
|---|---|
| A chance to see things in a new light | First check the feedback is wanted |
| Something to improve, not a personal attack | Describe your own experience, not what you assume they meant |
| | Be precise and specific |
| | Skip what can't be acted on or changed |

- **Sandwich:** positive → constructive → positive.
- **Timing:** not first thing in the morning or last thing in the day.
- Example: "When the demo started late, I had to cut my section to five minutes" beats "you don't care about deadlines".

## Managing engineers and researchers
They focus on what to build, not on navigating the organisation, and they need autonomy. Explain why it matters · define acceptance criteria and Definition of Done clearly · remove obstacles · protect the conditions where they work best.

## Related
- [Scoping and change control](scoping-and-change-control.md) · [Risk register](../04-deploy-and-operate/risk-register.md) · [Cost estimation](../02-solution-design/cost-estimation.md)
