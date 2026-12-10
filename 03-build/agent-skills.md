# Agent skills

`Status: tested` · **Source:** Ironhack Week 2, Day 3 (9 Dec 2026) — AI agent skills lesson (morning skills session + afternoon lab, TA daily revision); Lab "Reflection skills"; review of [probabl-ai/skore-skills](https://github.com/probabl-ai/skore-skills) · **Last updated:** 2026-12-10

## Problem it solves
Clients (and I) re-explain the same procedure to an AI assistant every time, and results vary. A skill packages that procedure once so the agent follows it the same way every time.

## When to use it / when NOT to use it
- ✅ A workflow done at least twice, with steps, checks or conventions the model wouldn't know
- ❌ One-step tasks the model already does well
- ❌ Something that must run unattended on a schedule or webhook → n8n / LangGraph workflow
- ❌ Giving the agent access to a system → MCP

| | Skills | MCP |
|---|---|---|
| Gives the agent | Know-how: procedures, checks, team defaults | Abilities: tools and services |
| Answers | *How* should this be done? | *What* can the agent reach? |

## Format
```
my-skill/
├── SKILL.md      # YAML frontmatter (name, description) + instructions
├── scripts/      # tested helpers for deterministic steps
├── references/   # long docs, opened only when SKILL.md says so
├── assets/       # templates, samples
└── evals/        # prompts that should / shouldn't trigger it (my convention)
```
**Progressive disclosure:** the agent sees only each skill's name and description until one matches, then reads `SKILL.md`, then opens references only when told to.

## Steps
1. Pick one workflow you've already done manually or with an agent at least twice.
2. Write down the steps, checks and corrections you had to make.
3. Write the description first:
   - "Use this skill when…", describing the user's goal and situations, including when they don't name the domain
   - a "Not for…" / "Do not use for…" line naming the near-miss tasks and which skill handles them
   - under 1024 characters; keep how-to steps out of it
4. Write a lean body: steps, output template, Gotchas. Cut every line the model would get right without you.
5. Move long material to `references/` and repeated commands to `scripts/` (with tests).
6. Validate: one `SKILL.md` per folder, YAML parses, `name` matches the folder, description under the limit.
7. Test triggering in a **fresh session**: plain-language "should load" phrases *and* "should not load" phrases. Tune the description until both pass.
8. Keep the master copy in git; install per tool.

## Where skills live
| Use | Location |
|---|---|
| Claude Code, all projects | `~/.claude/skills/<name>/SKILL.md` |
| Claude Code, one repo | `<repo>/.claude/skills/<name>/SKILL.md` |
| Claude app | Zip the folder → upload under Explore → Skills |
| Claude API | Skills API, referenced by ID |
| Codex, one repo (project level) | `<repo>/.agents/skills/<name>/SKILL.md` |
| Codex, every project (user level) | User-level skills folder (see developers.openai.com/codex/skills) |

Claude Code picks up a new skill as soon as `SKILL.md` is saved; no restart needed.

**Codex specifics**
- Create by hand or with Codex's built-in skill creator.
- Trigger: automatic when the prompt matches the description, or manual by tagging the skill. Type `$` to list skills (`/` doesn't show them).
- Install: ask the agent "install this skill". If it's blocked or stuck, create the folder and paste `SKILL.md` by hand.
- Codex only opens when a folder is open in VS Code.

**Troubleshooting order (cheapest check first)**
1. Skill doesn't appear → restart or reload the client.
2. Skill never used → file is exactly `SKILL.md` (capitals), in a folder with the same name as the skill's `name`, under the right skills folder.
3. Still not used → rewrite the description, then call the skill manually to confirm the body works.

## Keeping a skills library healthy
- **10–15 skills, max 20**, improved over time. Hundreds of skills confuse the agent's routing and leave you checking its work. The same problem makes agents that write their own skills hit-and-miss for now.
- **Verify the source before installing.** A skill can ship scripts; one from an unknown source can put malware or unwanted software on the machine. For clients: treat third-party skills like third-party code, with review and an approved list.
- **Writing-style rules go in a skill, not in custom instructions.** A style skill like unslop has ~30 rules; in custom instructions they'd also apply when the model writes code. Add one line instead: "use the unslop skill when writing content for people to read".
- **User level vs project level:** user level for personal workflows you want everywhere; project level for anything tied to one repo or one client, versioned with that repo.
- Expect the first run to overshoot (the in-class fact-extractor listed every event in the text). Test, change one line, run again.

## Code
- My skills: [`skills/`](../skills/) in this repo (install commands in its README)
- Lab "Reflection skills": [`ironhack-w2-d3-lab-learning-environment-skills`](https://github.com/sajesh-s/ironhack-w2-d3-lab-learning-environment-skills/tree/lab-submission) — post-task-retro, error-autopsy, weekly-skill-review

## How to test it
Each skill has `evals/evals.json` with should/shouldn't-trigger prompts. Run each in a fresh session and record the result with a screenshot.

## Gotchas
- Calling a skill directly proves it *works*, not that it *triggers*. Test plain wording.
- The broadest skill is the hardest to describe: anything about "debugging" matches almost every coding request. Name concrete signals (stack trace, failing test, red CI) instead.
- Skills installed outside the repo need proof planned up front: copy into the repo, `diff` against the installed file, record paths.
- Check which Python runs before validating YAML (`which -a python3`); several interpreters on the PATH caused a `ModuleNotFoundError` in the lab.
- Vendor extras (Codex `agents/openai.yaml`) aren't portable.
- Codex sign-in asks for an API key: use the course/client key for the tool, not the key in your project's `.env`.

## Patterns worth copying (from skore-skills)
- `TRIGGER when… / Not when… / STOP when…` lines in the description
- "Does not…" lines that fence off neighbouring jobs
- A script returns JSON saying what's missing and what's next, so the agent follows a fixed menu instead of improvising
- One reference file per decision; the agent opens only what it needs
- Behaviour evals (workspace state + expected action), not just trigger tests
- `metadata.modelTier` to mark which skills can run on small local models
- Avoid: long step-by-step "HOW TO USE" text inside the description

## Consulting angle
A client's SOPs and runbooks can become a skills library: quick to deliver, versioned in git, and portable across tools thanks to the open standard (agentskills.io).

## Related
- [AI-assisted development](ai-assisted-development.md) · [Prompt engineering](prompt-engineering.md)
