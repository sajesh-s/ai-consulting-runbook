---
name: lab-submit
description: >
  Use this skill when Sajesh has finished (or thinks he has finished) an
  Ironhack lab and wants it submitted: "submit the lab", "write my
  lab_proof", "is my lab ready?", "open the PR", or he shares a finished lab
  branch. Checks every rubric row has evidence, completes lab_proof.md,
  then pushes and opens the pull request after he confirms. Not for working
  through unfinished steps (use lab-coach) or for course notes (use
  lecture-to-notes).
---

# Lab submit

Makes a lab pass the AI reviewer first time: every rubric row backed by
evidence the reviewer can find, and a `lab_proof.md` that matches the code.

## Steps

1. **Open the lab** at its submission branch. Read `instructions.md`
   (Proof of Learning and CFU sections), `rubric.md` and `lab_proof.md`.
2. **Run the readiness check** from the lab repo root:
   `python <runbook>/skills/lab-submit/scripts/check_lab.py .`
   It lists placeholders, "not run yet" rows, links to missing files,
   notebooks without saved outputs, and possible secrets. Fix or report
   every item.
3. **Map the rubric to evidence.** Table: rubric row · evidence (file,
   cell, output, screenshot) · status. Anything without evidence goes back
   to him as a short to-do list; don't mark it done.
4. **Check the proof against the code.** Every number, label, file name and
   setting in `lab_proof.md` must match the files and outputs (e.g. class
   labels, sample counts, chosen `k`, model name). Correct mismatches.
5. **Complete the CFU items** the instructions ask for (usually: goal and
   files changed, one input with its evidence, final output, one failure or
   limitation, one reusable rule). Use his real results and wording; mark
   anything you can't verify as `TODO`.
6. **Check the AI-use note** is honest and fits the lab's prompt-discipline
   rules: say what AI drafted or reviewed and what he wrote, ran or changed
   himself.
7. **Ask before publishing.** Show the readiness table and the remaining
   TODOs, then ask: commit, push the branch, and open the PR to the course
   repo? Only after a yes:
   - commit with a clear message and push the branch
   - find the course repo with `gh repo view --json parent`
   - `gh pr create --repo <parent> --head sajesh-s:<branch>` with a short
     body listing the deliverables
8. **Hand off.** Add a line to the runbook `inbox.md`: lab name, branch
   link, the reusable rule from the CFU. The Friday runbook update files it.

## Gotchas
- The reviewer reads the branch in the PR, not `main`. Make sure the PR's
  head is the branch with the work.
- Files installed outside the repo (e.g. skills in `~/.claude/skills`)
  need copies in the repo plus a `diff` or paths as proof.
- "Should not trigger" or negative tests count as evidence only if they
  were actually run.
- Don't include `.env`, API keys, tokens or personal data in commits,
  outputs or screenshots.
