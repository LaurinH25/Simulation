# What Are Large Reasoning Models?

Source: IBM Technology — https://www.youtube.com/watch?v=enLbj0igyx4 · Transcript: `../transcripts/17-what-are-large-reasoning-models.md`

## Core idea
LLMs predict the next token by statistical pattern matching — a "reflex". **Large reasoning models (LRMs)** still do that, but **think before they talk**: they plan, weigh options and double-check (e.g. calculations in a sandbox) through an internal **chain of thought** before answering. This gives **deeper reasoning at the cost of more compute and latency**.

## When it matters
- "Write a fun social media post" → an LLM's reflex is fine.
- "Debug this stack trace" or "trace my cash flow through four shell companies" → reasoning helps: the model tests hypotheses and discards dead ends.

## How LRMs are built
1. **Pre-training** of an existing LLM on massive data (web pages, books, code) → language skills and broad knowledge.
2. **Reasoning-focused tuning:** curated datasets of logic puzzles, multi-step math and coding tasks, each with a **full chain-of-thought answer key** — problem → plan → steps → solution. The model learns to show its work.
3. **Reinforcement learning:** the model solves new problems and is rewarded per step, either by humans (**RLHF**, thumbs up/down) or by judging models such as **process reward models** that rate each reasoning step. It learns to produce thought sequences that maximise reward.
4. Optionally **distillation:** a larger **teacher model** generates reasoning traces used to train a smaller or newer model.

## Inference-time (test-time) compute
How much thinking time the model gets per question. Harder questions get more compute; the model may run **several chains of thought and vote**, **backtrack with a tree search**, or call tools (calculator, database, code sandbox). Each extra pass costs **more compute** and **higher latency**, hopefully for **higher accuracy** — worth it depending on the problem.

## Pros and cons
| Pros | Cons |
|---|---|
| Complex multi-step logic, planning, abstract reasoning | Higher computational cost (VRAM, energy, cloud bill) |
| Better decisions: internal verification and deliberation | Higher latency — slower replies |
| Less prompt engineering ("let's think step by step" is built in) | |

The most intelligent models today, which score highest on benchmarks, tend to be reasoning models.

## Common mistakes in answers
- Saying LRMs don't predict tokens — they still do, but plan and check first.
- Ignoring the cost/latency trade-off when recommending one.

## Likely exam questions
- How does a reasoning model differ from a standard LLM?
- How are reasoning models trained?
- What is inference-time (test-time) compute?
- When is a reasoning model worth the extra cost, and when not?
