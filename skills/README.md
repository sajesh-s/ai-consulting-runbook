# Skills

Agent skills built from this runbook, following the open Agent Skills format
(`SKILL.md` + optional `scripts/`, `references/`, `assets/`). Each one has an
`evals/evals.json` with prompts that should and shouldn't trigger it.

| Skill | Use it for | Built from |
|---|---|---|
| [runbook-weekly-update](runbook-weekly-update/SKILL.md) | Friday routine: sort the inbox and notes into entries, update indexes, check links, commit | [00-how-to-use.md](../00-how-to-use.md) |
| [ai-discovery-intake](ai-discovery-intake/SKILL.md) | First client conversation: problem breakdown → one-page problem statement with a recommendation | [Problem breakdown checklist](../01-discovery/problem-breakdown-checklist.md), PM lecture W2 D3 |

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
```
Run from the repo root. `runbook-weekly-update` only makes sense inside this repo.

**Claude app:** zip a skill folder (`cd skills && zip -r ai-discovery-intake.zip ai-discovery-intake`) and upload it under Explore → Skills.

**Codex / other tools:** copy the folder into the tool's skills directory (see each vendor's docs).

## Testing
Run each prompt in `evals/evals.json` in a fresh session. If a `should_trigger: true` prompt doesn't load the skill, or a `false` one does, adjust the `description` and try again.
