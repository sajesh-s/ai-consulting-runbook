# How to use this runbook

## Two ways to read it

1. **On an engagement:** walk the sections in order — Discovery → Solution design → Build → Deploy & operate → Client delivery.
2. **As a reference:** jump straight to a recipe or the best-practices list.

## Entry types

| Type | Lives in | Template |
|---|---|---|
| **Recipe** — how to do one thing, step by step | `01`–`05` sections | [`_templates/recipe.md`](_templates/recipe.md) |
| **Checklist** — questions to run through | mostly `01` and `04` | [`_templates/checklist.md`](_templates/checklist.md) |
| **Case study** — a real project end to end | `case-studies/` | [`_templates/case-study.md`](_templates/case-study.md) |

Every entry has a **Source** line (course week/day, project, or article) so I can trace where a rule came from.

## Weekly routine (20 min, every Friday)

1. Dump raw takeaways from the week into [`inbox.md`](inbox.md).
2. For each one: does it update an existing entry, or need a new one? Copy the right template.
3. Add one-liners to [`best-practices.md`](best-practices.md).
4. Link any code — to a **tag or commit**, not `main`, so links don't break:
   `https://github.com/sajesh-s/<repo>/tree/v1.0/<folder>`
5. Update [`course-log.md`](course-log.md) and clear the inbox.
6. Commit: `git commit -m "runbook: week N"`

Shortcut: in Claude Code, say "do the runbook update" and the [runbook-weekly-update](skills/runbook-weekly-update/SKILL.md) skill runs these steps for you.

## Status labels

Put one at the top of each entry:

- `Status: draft` — notes, not yet tested
- `Status: tested` — I've used it on a real build
- `Status: proven` — used on a client/portfolio project
