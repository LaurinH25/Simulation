# Context Engineering vs. Prompt Engineering

Source: IBM Technology — https://www.youtube.com/watch?v=vD0E3EUb8-8 · Transcript: `../transcripts/10-context-engineering-vs-prompt-engineering.md`

## Core idea
- **Prompt engineering** = crafting the **input text** (instructions, examples, formatting cues) that steers the LLM. It gives you **better questions**.
- **Context engineering** = the broader, **system-level** discipline of **programmatically assembling everything the LLM sees** during inference: prompts, retrieved documents, memory, tools. It gives you **better systems**.
Prompt engineering is **part of** context engineering.

## The example: "Agent Graeme" books a hotel
- "Book me a hotel in Paris for the DevOps conference" → books Paris, **Kentucky** instead of Paris, France. A prompt failure (not specific), but also a context failure: the agent could have used a tool to check the calendar or look up the conference.
- "My conference is in Paris, France" → books the Ritz at €900/night. Not the agent's fault: it lacked the **company travel policy** (e.g. a JSON file with maximum hotel rates) as context.

## Prompt engineering techniques
1. **Role assignment:** "You are a senior Python developer reviewing code for security vulnerabilities" — the model adopts the persona's expertise and vocabulary.
2. **Few-shot examples:** show 2–3 input/output pairs — "show, don't just tell" (e.g. for an exact JSON format).
3. **Chain-of-thought (CoT):** "let's think step by step" — makes the model show its work; popular before reasoning models trained with reinforcement learning.
4. **Constraint setting:** explicit boundaries — "max 100 words", "only use information from the provided context".

## Context engineering components
1. **Memory:** short-term (e.g. summarising long conversations to stay within the context window) and long-term (vector databases for user preferences, past trips, learned patterns).
2. **State management:** where are we in a multi-step process (did the flight booking succeed? arrival time for the transfer?).
3. **RAG:** connects the agent to dynamic knowledge; uses **hybrid search** (semantic + keyword) and returns **only the relevant sections** of e.g. the travel policy, not the whole document.
4. **Tools:** LLMs alone can't query databases, call APIs or run code; tools bridge that gap. Context engineering defines the **tool descriptions**: what the tool does, when to use it, its constraints.
5. **Dynamic prompts:** a static base prompt is filled at runtime from state, memory and RAG — the final prompt may be **~80% dynamic content, ~20% static instructions**.

## Common mistakes in answers
- Treating them as opposites — prompt engineering is a part of context engineering.
- Describing context engineering as "writing a longer prompt" rather than building the system that supplies memory, state, retrieval and tools.

## Likely exam questions
- What is the difference between prompt engineering and context engineering?
- Name prompt engineering techniques.
- What components does context engineering manage for an agent?
- Why did the agent book the wrong hotel — prompt or context problem?
