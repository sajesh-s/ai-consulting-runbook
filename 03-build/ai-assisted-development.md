# AI-assisted development (coding agents, low-code, vibe coding)

`Status: draft` · **Source:** Ironhack Week 2, Day 2 — Python for Low Code (8 Dec 2026) · **Last updated:** 2026-12-08

## Problem it solves
Using coding agents, MCP servers and low-code tools to build faster — without shipping code nobody understands.

## Mindset (course position)
- Coding isn't dead; the tools changed. Vibe/low coding lowers the barrier to *start*, not the skill needed to *finish*.
- **Use AI openly** — but you own the output: it must be good, tested and high quality.
- AI isn't a shortcut, isn't cheating and isn't easy to use well.
- The hard part was never typing code; it's thinking clearly about the problem.

## Known risks
1. **Technical debt** — fast code, slow maintenance → [Production-ready Python](production-ready-python.md).
2. **AI can't see the big picture.** "Optimise this slow query" can produce a fix that exhausts memory, fills temp space and locks the whole database. The AI only knows what you showed it.
3. **Perception at work (course study, 1,026 engineers):** identical code was rated ~9% less competent when reviewers thought AI was used (13% for women, 6% for men); non-adopters judged harsher. Course advice: be careful how you label AI-assisted work where the culture isn't ready — while still owning quality.

## Skills to practise
- **Read code** in different styles; map dependencies; know which debt actually matters.
- **First-principles thinking** — ask what the client's problem really is; separate convention from necessity; ask "how could this be delivered and still be useless?"
- **Intellectual honesty** — notice what you *don't* understand; fail fast and fix it.
- **Diffuse thinking** — ask how a change affects other parts of the system.
- **Don't ask a chatbot why it made a mistake** — it doesn't know; check the facts instead.

## Working routine
1. **One goal per chat.**
2. **Finish one workflow** before opening another; don't run ten agents at once.
3. **Small increments** — review and understand each output before the next step.
4. **Capture system** — a to-do list for problems you couldn't fix yet.
5. **Stop when tired** — tired reviewing means bad outputs get accepted.
6. **Ask the AI to write tests**, then read and run them yourself.

## Tools landscape (Dec 2026)
- Coding agents in the IDE: Claude Code, Codex, Copilot, Cline/Roo, Augment, and many more.
- **MCP servers** connect agents to tools and data (GitHub, Playwright, Notion, Supabase, Firecrawl, Microsoft Learn…).

## Code
- Practised in Lab M2.02: [ironhack-w2-d2-lab-python-low-code @ refactor-product-generator](https://github.com/sajesh-s/ironhack-w2-d2-lab-python-low-code/tree/refactor-product-generator)
