# AI Consulting Runbook

A practical, step-by-step runbook for running AI consulting and integration engagements — from the first client conversation to handover. Built from the Ironhack AI Consulting & Integration Bootcamp (Nov 2026 – Feb 2027) and my own projects.

**Author:** Sajesh Sankaranarayanan · [GitHub](https://github.com/sajesh-s)

---

## How the runbook is organised

The sections follow the lifecycle of an engagement, not the order of the course:

| # | Section | Question it answers |
|---|---|---|
| 01 | [Discovery](01-discovery/) | Should we use AI at all, and for what exactly? |
| 02 | [Solution design](02-solution-design/) | Which approach, model and architecture? |
| 03 | [Build](03-build/) | How do I actually build it? (recipes + code) |
| 04 | [Deploy & operate](04-deploy-and-operate/) | How do I run it safely in production? |
| 05 | [Client delivery](05-client-delivery/) | How do I scope, sell, demo and hand it over? |
| — | [Best practices](best-practices.md) | One-line rules of thumb |
| — | [Case studies](case-studies/) | Real projects, start to finish |

Start with [00-how-to-use.md](00-how-to-use.md).

## Quick links

**Discovery**
- [Problem breakdown checklist](01-discovery/problem-breakdown-checklist.md) — run this before every project

**Solution design**
- [Classic ML model selection](02-solution-design/classic-ml-model-selection.md)
- [Evaluation metrics](02-solution-design/evaluation-metrics.md)
- [LLM architectures (transformers & beyond)](02-solution-design/llm-architectures.md)
- [Cost estimation for Gen AI](02-solution-design/cost-estimation.md)

**Build**
- [Calling LLM APIs from Python](03-build/calling-llm-apis.md)
- [Structured outputs & validation](03-build/structured-outputs-and-validation.md)
- [Prompt engineering](03-build/prompt-engineering.md) · [Prompt troubleshooting](03-build/prompt-troubleshooting.md)
- [Speech-to-text](03-build/speech-to-text.md) · [Text-to-speech](03-build/text-to-speech.md)
- [Production-ready Python](03-build/production-ready-python.md)
- [AI-assisted development](03-build/ai-assisted-development.md)
- [Agent skills](03-build/agent-skills.md)

**Deploy & operate**
- [Risk register](04-deploy-and-operate/risk-register.md)

**Client delivery**
- [Scoping and change control](05-client-delivery/scoping-and-change-control.md)
- [Project management basics](05-client-delivery/project-management-basics.md)

**Case studies**
- [AI product-listing generator](case-studies/product-listing-generator.md)

## Skills

The runbook's repeatable procedures are also packaged as agent skills for Claude Code, Codex and the Claude app: see [`skills/`](skills/).
- [ai-discovery-intake](skills/ai-discovery-intake/SKILL.md) — first client conversation → one-page problem statement
- [runbook-weekly-update](skills/runbook-weekly-update/SKILL.md) — the Friday routine, automated
- Course: [lecture-to-notes](skills/lecture-to-notes/SKILL.md), [lab-coach](skills/lab-coach/SKILL.md), [lab-submit](skills/lab-submit/SKILL.md)
- Learning: [post-task-retro](skills/post-task-retro/SKILL.md), [error-autopsy](skills/error-autopsy/SKILL.md), [weekly-skill-review](skills/weekly-skill-review/SKILL.md)

## Code

All lab repos are indexed in [`code/README.md`](code/README.md), with links from each entry. Small snippets live in [`code/`](code/).

## Reading it

GitHub renders all the Markdown, tables and checklists directly — just browse the repo. Publishing it as a website (MkDocs / GitHub Pages on sajesh.dev) is planned for the end of the course.
