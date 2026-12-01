# What AI Agent Skills Are and How They Work

Source: IBM Technology — https://www.youtube.com/watch?v=Lg-meK5IU8Q · Transcript: `../transcripts/15-what-ai-agent-skills-are-and-how-they-work.md`

## Core idea
LLMs know many **facts** but lack **procedural knowledge** — how work actually gets done (e.g. a 47-step workflow for a compliant financial report). Without it, someone must prompt every step every time, or the agent guesses. A **skill** adds that procedural knowledge: a **SKILL.md file in a folder**.

## Anatomy of a skill
- **YAML front matter** with two **mandatory** fields:
  - **name** — identifies the skill
  - **description** — what it does and **when to use it**; this is the **trigger condition** (e.g. "use this when the user asks to extract a PDF"). Optional fields: author, version.
- **Body:** the instructions in plain Markdown — step-by-step workflows, rules, input/output examples.
- **Optional folders:** `scripts/` (executable Python, JavaScript, bash), `references/` (extra documentation loaded if needed), `assets/` (templates, data files).

## Progressive disclosure (three tiers)
Loading hundreds of skills at startup would blow the token budget, so:
1. **Metadata only:** at startup only name + description of each skill (a few tokens each) — a table of contents.
2. **Full instructions:** when a request matches a description, the full SKILL.md body is loaded. The match is made by the **LLM's own reasoning** — which is why a good description matters.
3. **Resources:** scripts, references and assets load **only when a task needs them**.

## Skills vs other ways to give agents knowledge
| Method | Type of knowledge |
|---|---|
| **MCP** | **Tool access** — what the agent can reach, but not when or what to do with it |
| **RAG** | **Factual knowledge** — reference material retrieved at runtime; doesn't teach how to do something |
| **Fine-tuning** | Knowledge baked into the **model weights** — permanent but expensive; must be redone when the model changes |
| **Skills** | **Procedural knowledge** — how to do things, in what order, with what judgment; plain files, so version-controllable, easy to update and portable |

Skills often combine with MCP: MCP provides the capability, the skill provides the judgment on when and how to use it.

## Open standard
The SKILL.md format is an **open standard** (agentskills.io, Apache 2.0), adopted by e.g. **Claude Code** and **OpenAI Codex** — a skill built for one platform works on any that supports it.

## Memory analogy (cognitive science)
- **Semantic memory** (facts) ↔ RAG / knowledge bases
- **Episodic memory** (experiences) ↔ conversation logs and interaction history
- **Procedural memory** (skills) ↔ skill files

## Security warning
Skills can contain scripts with access to the file system, environment variables and API keys, running locally. Audits found public skills with **prompt injection, tool poisoning and hidden malware** → review a skill like any software dependency before installing.

## Common mistakes in answers
- Confusing skills with tools/MCP or with RAG.
- Forgetting that the **description** is what triggers the skill.

## Likely exam questions
- What is an agent skill and what problem does it solve?
- What are the mandatory fields of a SKILL.md and why is the description so important?
- Explain progressive disclosure.
- How do skills differ from MCP, RAG and fine-tuning?
- What security risks do skills bring?
