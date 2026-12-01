# The Four Types of Memory Every AI Agent Needs

Source: IBM Technology — https://www.youtube.com/watch?v=BacJ6sEhqMo · Transcript: `../transcripts/16-the-four-types-of-memory-every-ai-agent-needs.md`

## Core idea
Based on the **CoALA** framework (Cognitive Architectures for Language Agents, Princeton), agents need up to **four types of memory**, mirroring human memory. **Memory is what separates a chatbot from an agent**: an agent's responses are shaped by persistent knowledge and accumulated experience.

## The four types
| Type | Human analogy | In an agent | Notes |
|---|---|---|---|
| **1. Working memory** | What's active in your mind right now | The **context window**: current conversation, system instructions, loaded files | Like **RAM**: fast but **volatile** (gone when the session ends) and **limited**; overfilling degrades performance (things in the middle get lost). Every chatbot has it. |
| **2. Semantic memory** | Factual knowledge (company security policies, "Python is interpreted") | The **knowledge base**: facts, rules, conventions, documentation | Academically vector databases or knowledge graphs, but in production often simple **Markdown files** — e.g. **CLAUDE.md** in a project root (architecture, conventions, build commands, what not to do), **loaded at the start of every session**. Without it the agent repeats the same mistakes. |
| **3. Procedural memory** | Learned skills | **Agent skills** (SKILL.md) | Loaded via **progressive disclosure**: index of name + description (~100 tokens per skill), full instructions when a task matches, resources only when needed. Unlike semantic memory, not always in context. |
| **4. Episodic memory** | Personal experiences | Record of **past interactions and decisions** and what was learned | Saving every transcript is naive; production systems **distil** notes worth remembering ("last time the auth bug was in the middleware layer"). This looks like learning. **Hardest to get right**: what to delete, when information is obsolete — **forgetting is an engineering problem**. |

## Not every agent needs all four
- **Simple reflex agent** (thermostat, basic routing bot): working memory only.
- **Narrow support agent** (password resets): working + procedural (the reset skill).
- **Coding agent:** all four — context window, project knowledge (semantic), skills (procedural), auto-memory across sessions (episodic).

## Common mistakes in answers
- Mixing up semantic (facts) and episodic (experiences).
- Saying the context window is long-term memory — it's working memory and volatile.

## Likely exam questions
- Name the four types of agent memory with an example of each.
- What is the difference between semantic and episodic memory?
- Why is episodic memory the hardest to implement?
- An agent forgets a customer's preferences between sessions — which memory is missing?
- Which memory types does a simple password-reset bot need?
