---
name: error-autopsy
description: Runs a structured error autopsy (symptom, two or three ranked hypotheses, the smallest next check, then a one-line root cause and one-line fix) on a single failure. Use when something broke or is failing, such as a bug, stack trace, traceback, failed run, failing test, red CI, broken install, wrong output, or "it worked yesterday", and when the user says help me debug, why is this failing, what does this error mean, or "this broke and I don't know why". Do not use for feature work with no failure, refactors, wrapping up finished work (use post-task-retro), or reviewing many past errors at once (use weekly-skill-review).
---

# Error Autopsy

Turn one failure into a short, reusable diagnostic pattern: hypothesize, check the smallest thing, name the cause and the fix.

## Steps

1. **Capture the symptom.** Restate what failed and the strongest observable signal (error text, exit code, wrong result). Ask for a missing paste only if diagnosis is blocked without it.
2. **List 2–3 ranked hypotheses.** Tie each one to something in the symptom or a recent change. No laundry lists.
3. **Pick the smallest check.** One command, one file, or one reproduction step that confirms or kills hypothesis #1. Prefer checks that can disprove it.
4. **Name cause and fix.** Once evidence exists (or the paste makes it obvious), give the root cause in one line and the fix or next action in one line. If still guessing, say so.
5. **Optional learning tag.** One sentence for the user's log, e.g. "Next time, check X before Y."

If the user only wants a patch, still keep this skeleton short so the pattern stays visible.

## Output format

Use this shape unless the user asks for another:

```markdown
## Symptom
- What failed:
- Observable signal:

## Hypotheses (ranked)
1.
2.
3.

## Smallest check
- Do this next:
- What result would confirm / kill #1:

## Root cause (one line)
…

## Fix or next action (one line)
…

## Learning tag (optional)
…
```

## Boundaries

- Stay on the ranked path; do not dump ten unrelated fixes.
- Do not claim a root cause without evidence unless the paste makes it obvious.
- Do not expand into a redesign unless the user asks after the autopsy.
- Redact tokens, keys, and personal data in any output.
