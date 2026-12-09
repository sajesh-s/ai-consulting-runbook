---
name: weekly-skill-review
description: Synthesizes several learning notes (retros, error autopsies, lab reflections) into 2–4 themes and picks one deliberate practice focus for next week, with small drills and a parked list. Use at week's end, for a Friday or weekly review, before a new sprint or module, or when the user wants to turn scattered retros or errors into a practice plan, asks what patterns keep showing up, or asks what to practice next. Do not use for a single just-finished task (use post-task-retro), a single live error (use error-autopsy), or planning implementation work.
---

# Weekly Skill Review

Turn a week of scattered learning notes into one deliberate-practice plan.

## Steps

1. **Gather inputs.** Use whatever the user keeps: pasted notes, note file paths, or retros and autopsies from this chat. If nothing is provided, ask for 2–3 short items before going on. Never invent notes.
2. **Re-read for patterns.** Look for repeated blockers, repeated wins, and time-pressure cues, not prose quality.
3. **Cluster into 2–4 themes.** Name each in plain language and lightly cite which notes support it.
4. **Pick one practice focus.** Prefer the theme that is frequent and improvable with a small drill.
5. **Define practice.** 1–3 concrete actions: a drill, a constraint, or when to run post-task-retro / error-autopsy.
6. **Park the rest.** List deferred themes so scope stays honest.

## Output format

Use this shape unless the user asks for another:

```markdown
## Inputs used
- …

## Themes
1. … (supported by: …)
2. …

## Next week's practice focus (one)
- Focus:
- Why this one:

## How I'll practice
1.
2.

## Parked for later
- …
```

## Boundaries

- Pick one primary focus; a ranked shortlist only if the user asks, with #1 obvious.
- No grades or personality judgments.
- Keep it short enough to reread on Monday morning.
