# Skills

Agent skills built from this runbook, following the open Agent Skills format
(`SKILL.md` + optional `scripts/`, `references/`, `assets/`). Each one has an
`evals/evals.json` with prompts that should and shouldn't trigger it.

| Skill | Use it for | Built from |
|---|---|---|
| [runbook-weekly-update](runbook-weekly-update/SKILL.md) | Friday routine: sort the inbox and notes into entries, update indexes, check links, commit | [00-how-to-use.md](../00-how-to-use.md) |
| [ai-discovery-intake](ai-discovery-intake/SKILL.md) | First client conversation: problem breakdown → one-page problem statement with a recommendation | [Problem breakdown checklist](../01-discovery/problem-breakdown-checklist.md), PM lecture W2 D3 |

### Course skills (daily Ironhack loop)
| Skill | Use it for |
|---|---|
| [lecture-to-notes](lecture-to-notes/SKILL.md) | Course PDF or lesson → cheat sheet (Claude project) + runbook inbox items |
| [lab-coach](lab-coach/SKILL.md) | Working through a lab: status vs rubric, next 20-minute block, review of my code (never writes the solution) |
| [lab-submit](lab-submit/SKILL.md) | Finished lab → readiness check (`scripts/check_lab.py`), evidence per rubric row, lab_proof.md, PR after I confirm |

**Daily order:** lecture-to-notes (morning material) → lab-coach (afternoon lab) → lab-submit → post-task-retro.

### Learning skills (from Lab W2 D3, "Reflection skills")
Master copies of the skills submitted in [ironhack-w2-d3-lab-learning-environment-skills](https://github.com/sajesh-s/ironhack-w2-d3-lab-learning-environment-skills/tree/lab-submission).

| Skill | Use it for |
|---|---|
| [post-task-retro](post-task-retro/SKILL.md) | After finishing a task: outcome, verification, what worked, risk, reusable rule |
| [error-autopsy](error-autopsy/SKILL.md) | One live failure: symptom → ranked hypotheses → smallest check → cause and fix |
| [weekly-skill-review](weekly-skill-review/SKILL.md) | End of week: turn retros and autopsies into one practice focus |

**Friday order:** run `weekly-skill-review` first (what to practise), then `runbook-weekly-update` (what to file). The first is about how I learn; the second files what I learned into the runbook. Reusable rules from retros are good inbox items.

## Copied entries (keep in sync)
| Runbook entry | Copy |
|---|---|
| `01-discovery/problem-breakdown-checklist.md` | `ai-discovery-intake/references/problem-breakdown-checklist.md` |

## Install

**Claude Code** (symlinks, so edits here go live everywhere):
```bash
mkdir -p ~/.claude/skills
ln -s "$(pwd)/skills/ai-discovery-intake" ~/.claude/skills/ai-discovery-intake
ln -s "$(pwd)/skills/runbook-weekly-update" ~/.claude/skills/runbook-weekly-update
for s in lecture-to-notes lab-coach lab-submit; do ln -s "$(pwd)/skills/$s" ~/.claude/skills/$s; done
```
The three learning skills are already installed as plain folders from the lab. To switch them to symlinks: `rm -r ~/.claude/skills/<name>` then `ln -s "$(pwd)/skills/<name>" ~/.claude/skills/<name>`.
Run from the repo root. `runbook-weekly-update` only makes sense inside this repo.

**Claude app:** zip a skill folder (`cd skills && zip -r ai-discovery-intake.zip ai-discovery-intake`) and upload it under Explore → Skills.

**Codex / other tools:** copy the folder into the tool's skills directory (see each vendor's docs).

## Testing
Run each prompt in `evals/evals.json` in a fresh session. If a `should_trigger: true` prompt doesn't load the skill, or a `false` one does, adjust the `description` and try again.
