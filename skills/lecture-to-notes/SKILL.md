---
name: lecture-to-notes
description: >
  Use this skill when Sajesh shares Ironhack course material (a lecture PDF,
  slide deck, lesson text or "today's course materials") and wants it turned
  into study notes, a cheat sheet or key takeaways for later, even if he only
  says "here's today's material". Produces a cheat sheet plus runbook inbox
  items. Not for lab work (use lab-coach), for filing takeaways into the
  runbook (use runbook-weekly-update), or for answering single quiz questions.
---

# Lecture to notes

Turns one piece of course material into a cheat sheet he can revise from,
and a short list of takeaways for the runbook inbox.

## Steps

1. **Read all of it.** Read every page or slide, not just the first batch;
   long PDFs come in page ranges. Note the course week, day and date
   (from the material or today's date) and the lesson title.
2. **Pick the shape.** Follow the structure of the material, but group
   slides that belong together. Use tables for comparisons and lists of
   types, bullets for rules, and keep formulas exactly as given.
3. **Check, don't just copy.** Flag mistakes or gaps in the material in a
   short note where they appear (wrong units, missing factors, outdated
   facts). Work through any worked example or formula with real numbers and
   show the result. If the material has self-check questions, answer them.
4. **Write the cheat sheet** using `assets/cheatsheet-template.md`.
   End with **Consulting takeaway** (how this applies to client work) and
   **Runbook takeaways** (one line each, in his runbook's style).
5. **Connect it.** Where it helps, link the lesson to his background
   (Databricks support operations, Salesforce, n8n, Claude), to earlier
   cheat sheets, or to the current lab. One or two lines, not a section.
6. **Save it.**
   - In the Claude app with the "Career & UWV" project attached: write it to
     the project as `claude/<topic>-cheatsheet.md` (update the file if the
     topic already has one).
   - In Claude Code inside the runbook repo: append the runbook takeaways to
     `inbox.md` under the current week, and save the cheat sheet where he says.
7. **Reply briefly**: what the material covers in two or three lines, the
   mistakes you found, and where you saved it. Don't repeat the cheat sheet.

## Gotchas
- Course slides are often images. If text extraction is empty or garbled,
  read the pages visually.
- Keep his course notes in his own words in the file; quote at most a short
  phrase from the slides.
- Use plain English; he reads quickly and wants the facts.
