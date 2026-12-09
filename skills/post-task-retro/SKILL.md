---
name: post-task-retro
description: Writes a short four-part learning retro (outcome, verification, what worked, risk, reusable rule) once a task is finished or deliberately stopped. Use after completing implementation, debugging, a lab, research, or a review, when the user wants to wrap up, debrief, capture lessons learned, or "remember what I learned" before switching context, even if they never say "retro". Do not use mid-task, for planning, for an error that is still open (use error-autopsy), or for multi-day synthesis (use weekly-skill-review).
---

# Post-Task Retro

Turn a just-finished task into a compact learning note the user can keep in their own log.

## Steps

1. **Check the task is closed.** If work is still open, ask whether they want a mid-point note or to finish first. Never invent a "done".
2. **State the outcome.** One concrete result: artifact, decision, or verified behaviour. Name the key file, command, or system if it matters.
3. **State verification.** The test, command, screenshot, or acceptance check that made "done" believable. If nothing was verified, say so.
4. **Extract learning.** One thing that worked, one risk or mistake, and one reusable rule or check for the next similar task.
5. **Keep it short.** For a trivial task, one line per field. Prefer specifics (files, commands, constraints) over generic advice.

## Output format

Use this shape unless the user asks for another:

```markdown
## Outcome
- What I finished:
- How I verified it:

## What I Learned
- Worked:
- Risk or mistake:
- Reusable rule:
```

## Boundaries

- Do not replay the session transcript.
- Do not invent lessons that were not in the work.
- Do not write files unless the user asks; the retro is for their notes.
- Stay learning-focused; this is not a stakeholder status report.
