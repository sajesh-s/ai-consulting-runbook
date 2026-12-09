---
name: ai-discovery-intake
description: >
  Use this skill at the start of an AI consulting engagement, when a client,
  prospect or employer describes a problem and the question is whether and
  how AI should solve it: "a client wants to use AI for…", "should we build
  an AI tool that…", "is this a good AI use case?", or a discovery call to
  prepare or write up. Produces a one-page problem statement with a
  recommendation. Not for designing the architecture of a project that is
  already scoped, detailed cost modelling, or general questions about AI.
---

# AI discovery intake

Breaks a client problem down to its core before any solution is proposed,
and ends with a clear recommendation. Based on the runbook's
[problem breakdown checklist](../../01-discovery/problem-breakdown-checklist.md).

## Steps

1. **Start from what's already known.** Read everything given: notes, call
   transcript, emails, the client's website. Pre-fill every answer you can
   and note where it came from.

2. **Check it's a real project.** Read `references/project-check.md` and run
   the 7-point check. If any answer is no, say so: it may be ongoing
   operations, a one-off task, or too vague to scope yet.

3. **Run the five discovery areas** from
   `references/problem-breakdown-checklist.md`, in order:
   solved before? → type of AI → consequences of failure → scale →
   organisation's AI maturity.
   Ask about gaps in batches of at most five questions, grouped by area.
   If the user doesn't know an answer, record `Unknown – ask client` and
   move on; don't stall the intake.

4. **Map the stakeholders.** Place each person or group named in the
   quadrants in `references/project-check.md` and note how to involve them.

5. **Decide.** Pick exactly one recommendation:
   - **Buy**: an existing tool already solves it
   - **Automate without AI**: rules, process change or n8n/Zapier is enough
   - **Classic ML**: prediction or classification on structured data
   - **GenAI**: LLM, RAG or agents, with the human-in/on-the-loop level
   - **Don't build (yet)**: failure cost too high, no data, or no owner
   - **Need more information**: list exactly what's missing
   Give the reason in one or two sentences, tied to the answers above.

6. **Write the problem statement** using `assets/problem-statement.md`.
   Keep it to one page. Every open question goes in the last section with
   who should answer it.

## Rules
- Solution-neutral until step 5: don't name tools or models earlier.
- Objectives must be quantifiable (time saved, error rate, cost per ticket).
  If the client's goal is vague, turn it into a measurable one and mark it
  `proposed – confirm with client`.
- High stakes (customer-facing, legal, medical, financial, hiring) always
  gets human-in-the-loop and a note to check the EU AI Act risk category.
- Never invent client facts. Unknowns stay visible.

## Gotchas
- "We want AI" is not a problem. Ask what's slow, costly or error-prone today,
  and how they measure it.
- Buy and non-AI options are often the right answer; recommending them builds
  trust and is a valid outcome.
- Privacy and data location decide the hosting option (EU provider,
  self-hosted) before model quality does.
- Ask who will maintain it after handover. No owner is a reason to wait.
