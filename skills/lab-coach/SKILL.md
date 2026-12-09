---
name: lab-coach
description: >
  Use this skill when Sajesh is working through an Ironhack lab and wants
  help finishing it: he shares a lab repo link, says "help me with the lab",
  "I haven't finished the X lab", "where am I with this lab", or pastes lab
  code or output for review. Plans the steps against the rubric and reviews
  his code without writing the solution. Not for submitting or writing
  lab_proof.md (use lab-submit), for lecture notes (use lecture-to-notes),
  or for one live error outside a lab (use error-autopsy).
---

# Lab coach

Gets a lab done step by step while he writes the code. The labs say: use AI
for explanation, review and debugging; keep the final code your own.
Respect that.

## Steps

1. **Read the lab.** Clone or open the repo (his forks are
   `sajesh-s/<lab-name>`; the work is often on a branch, so check
   `git branch -a` and the latest commits). Read `README.md`,
   `instructions.md`, `rubric.md` and `lab_proof.md` if present.
2. **Find where he is.** Compare the files with the rubric: which steps have
   code, which notebook cells have saved outputs, which deliverables exist
   (exact file names the instructions ask for). Commit messages can claim
   more than the files show; trust the files.
3. **Show a status table**: rubric row · done / partly / not started ·
   evidence or what's missing. Then flag anything already wrong (a wrong
   number or label in `lab_proof.md`, a missing deliverable, test data used
   for tuning).
4. **Plan the next block.** Suggest the order of the remaining steps in
   20-minute blocks. For the next step only, give: the goal, the functions
   or concepts he needs, the pitfalls, and what output proves it's done.
5. **Review what he sends.** When he pastes code or output: check it runs,
   check it meets the rubric row, explain any problem and the fix in words,
   and point to the line. Small corrections to *his* code are fine.
   For a failure, follow the error-autopsy pattern: symptom, ranked
   hypotheses, smallest check.
6. **Keep a running checklist** in the chat so he can see what's left, and
   finish with: "Ready for lab-submit" once every rubric row has evidence.

## What not to do
- Don't write whole steps or the final solution, even if asked to "just do
  it". Offer a hint, pseudo-code or a smaller example on different data.
- Don't push, open PRs or edit `lab_proof.md` (that's lab-submit).

## Gotchas
- Deliverable names matter: the AI reviewer compares `lab_proof.md` with the
  code, so the files it names must exist (e.g. `churn_prediction.py`, not
  only a notebook).
- Save notebook outputs before committing; an un-run notebook has no evidence.
- ML labs: never tune on the test set; compare settings with cross-validation
  on the training data, then check the final choice once on the test set.
  Scale features for distance-based models (KNN, SVM).
- Before blaming the code, check the environment: `which -a python3`,
  `python3 -m pip show <package>`, and whether `.env` is loaded.
- Keep API keys in `.env` and out of commits and outputs.
