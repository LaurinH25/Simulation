# What are AI Agents?

Source: IBM Technology — https://www.youtube.com/watch?v=F8NKVhkZZWI · Transcript: `../transcripts/13-what-are-ai-agents.md`

## Core idea
Generative AI is shifting from **monolithic models** to **compound AI systems**, and from **programmatic control logic** to **putting an LLM in charge of the logic**. An **AI agent** is a system where the LLM **reasons, acts (with tools) and uses memory** to decide how to solve a problem.

## Shift 1: from models to compound AI systems
- Models alone are limited by their **training data** and are **hard to adapt** (tuning needs data and resources).
- Example: "How many vacation days do I have?" — a model alone will answer wrongly; it doesn't know who you are or have your data.
- A **compound AI system** gives the model access to the vacation database: the model writes a search query, the database returns the data, the model answers correctly ("you have ten days left").
- Systems are **modular**: models plus programmatic components (output verifiers, query decomposition, database search, tools). Faster to adapt than tuning a model. **RAG** is the most common compound AI system.

## Control logic
- The **control logic** is the path a program follows to answer a query. In most compound systems it is **programmatic** (defined by a human) — e.g. always search the vacation database, so a weather question fails.
- The agentic approach **puts the LLM in charge of the control logic**, possible because LLM reasoning has improved. Spectrum: "think fast, act as programmed" ↔ "think slow: plan, act, check, adjust".

## Three capabilities of LLM agents
1. **Reason:** plan and reason about each step.
2. **Act:** call **tools** — web or database search, calculator, code, another model (e.g. for translation), APIs.
3. **Memory:** the agent's inner logs of its reasoning and the **conversation history** with the user, enabling personalisation.

## ReAct
A popular way to configure agents, combining **Reasoning and Acting**: plan → act (call a tool) → **observe** the result → decide whether it answers the question or **iterate** on the plan, until a final answer. Example: how many 2-oz sunscreen bottles to bring to Florida (vacation days from memory, sun hours from the weather forecast, dosage from a health website, then math).

## Sliding scale of autonomy
- **Narrow, well-defined problems:** a programmatic system is more **efficient** (every query handled the same way; an agent might loop unnecessarily).
- **Complex, varied tasks** (e.g. solving GitHub issues independently): the agentic approach helps because configuring every path would be too much effort.
- A **human in the loop** remains in most cases while accuracy improves.

## Common mistakes in answers
- Calling any chatbot an "agent" — an agent has the LLM controlling the logic and uses tools and memory.
- Saying agents are always better — for narrow problems programmatic control is more efficient.

## Likely exam questions
- What is a compound AI system? Give an example.
- What makes an AI agent different from a plain LLM or a fixed RAG pipeline?
- Name the three capabilities of an agent.
- What is ReAct?
- When would you not use an agent?
