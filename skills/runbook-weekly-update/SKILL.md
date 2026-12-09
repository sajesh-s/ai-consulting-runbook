---
name: runbook-weekly-update
description: >
  Use this skill when Sajesh wants to sort his week's takeaways into the
  ai-consulting-runbook repo: the Friday routine, "update the runbook",
  "add this week's notes", "process the inbox", or when he pastes course
  notes or a lesson and asks for them to go into the runbook or handbook.
  Not for writing a single new entry from scratch on request, for
  answering questions using the runbook's content, or for other repos.
---

# Runbook weekly update

Turns raw takeaways into runbook entries, following the routine in
`00-how-to-use.md`. The repo's own files are the source of truth for
templates, sections and conventions; read them, don't guess.

## Steps

1. **Find the repo and check it's clean.** Work from the repo root (it has
   `00-how-to-use.md` and `inbox.md`). Run `git status` and `git pull`.
   If there are uncommitted changes, stop and ask what to do with them.

2. **Collect the takeaways.** Read `inbox.md`, plus any notes, slides or
   lesson text pasted in the conversation. If both are empty, ask for the
   week's notes and stop.

3. **Work out the week.** Read `course-log.md` to find the current week and
   which day rows are still empty. Don't calculate weeks from dates alone:
   the course has a holiday break.

4. **Propose a plan, then wait for one OK.** Show a table with one row per
   takeaway: the takeaway, the action, the target file. Actions:
   - *update* an existing entry (search the sections first; prefer this)
   - *new recipe* / *new checklist* / *new case study* (copy from `_templates/`)
   - *best-practice one-liner* only
   - *drop* (already covered, or not useful)
   Ask once for approval of the whole plan. Apply any changes he asks for.

5. **Write the entries.**
   - Start from the matching template in `_templates/`. Keep every heading.
   - Top line: `Status: draft` · **Source:** Ironhack Week N, Day N — lesson
     · **Last updated:** today's date.
   - Use only what the notes say. Where something is missing, write
     `TODO:` with what's needed. Never invent results, numbers or repo names.
   - Link code to the branch or tag where his work lives (see Gotchas).
   - Use relative links between entries.

6. **Update the indexes.**
   - `best-practices.md`: one line per new rule, under the right section,
     linking to the full entry with `→ [name](path)`.
   - `course-log.md`: fill the day's row (topic, lab link, entry links).
   - `README.md` Quick links: add every new entry.
   - `code/README.md`: add any new lab repo.

7. **Check links.** Run `python skills/runbook-weekly-update/scripts/check_links.py`
   from the repo root. Fix every **broken** link. Report the **main-branch**
   warnings but don't change old links unless asked.

8. **Clear the inbox.** Reset `inbox.md` to its header with a new
   `## Week of YYYY-MM-DD` section (next Monday) and an empty bullet.

9. **Commit, don't push.** `git add -A && git commit -m "runbook: week N"`.
   Show the summary (entries added/updated, one-liners added, warnings).
   Push only when asked.

## Gotchas
- Check `code/README.md` for which branch holds the work. From Week 1 Day 5
  onward his solutions live on a lab **branch** (e.g.
  `/tree/lab-prompt-engineering`); linking to `main` there shows the
  starter code, not his solution. Once a lab is final, a tag (`/tree/v1.0/`)
  is safest because branches can be deleted after merging.
- Several entries are copied into skills as references (see
  `skills/README.md`). If you update one of those entries, update the copy too.
- Status only goes up when he says he's used it: `tested` (real build),
  `proven` (client or portfolio project). Never raise it yourself.
- Keep entries organised by engagement stage (01–05), not by course week.
  The week only appears in the Source line and in `course-log.md`.
