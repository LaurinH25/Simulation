# MCP vs API

Source: IBM Technology — https://www.youtube.com/watch?v=7j1t3UZA1TY · Transcript: `../transcripts/12-mcp-vs-api.md`

## Core idea
The **Model Context Protocol (MCP)**, introduced by **Anthropic in late 2024**, is an **open standard** for connecting AI applications to external data and tools — "a **USB-C port** for AI applications". **APIs** are the general-purpose way one system uses another's functionality. They are **not rivals but layers**: many MCP servers wrap existing APIs.

## MCP architecture
- **MCP host** (e.g. the AI application — the "laptop") runs **MCP clients**.
- Each client opens a **JSON-RPC 2.0** session to an **MCP server** (the "peripherals": a database, a code repository, an email server).
- Client-server relationship; the MCP protocol is the "USB-C connection".

## What MCP provides
Two main needs of AI agents: **contextual data** (documents, knowledge base entries, database records) and **tools** (web search, external services, calculations). Servers advertise **primitives**:
1. **Tools:** discrete actions the AI can call (e.g. get_weather, create_event); the server lists name, description, input/output schema and **executes** the function when invoked.
2. **Resources:** read-only data or documents (text files, database schemas).
3. **Prompt templates:** predefined suggested prompts.
Agents can **query a server at runtime** (tools/list, resources/list, prompts/list) to discover capabilities and use new functions **without redeploying code**.

## APIs
- A set of rules for requesting information or services from another system; an **abstraction layer** — the client doesn't need to know the server's internals (e.g. an e-commerce site using a payment API).
- **REST APIs** communicate over HTTP with **GET** (retrieve), **POST** (create), **PUT** (update), **DELETE** (remove), usually returning **JSON** (e.g. GET /books/123). Many commercial LLMs are offered over REST.

## Similarities
Both are **client-server** architectures, both **abstract away** internal details, and both **simplify integration**.

## Differences
| | MCP | API |
|---|---|---|
| Purpose | **Purpose-built** for LLM applications and agents | **General purpose**, not designed with AI in mind |
| Discovery | **Dynamic discovery** at runtime ("what can you do?") | Usually none; when endpoints change, a developer must update the client |
| Standardisation | Every server speaks the **same protocol** — "build once, integrate many" | Each API is unique (endpoints, parameters, authentication); five APIs may need five adapters |

## The kicker
Many MCP servers are **wrappers around existing APIs** (e.g. the GitHub MCP server translates tool calls into GitHub REST API requests). MCP servers exist for file systems, Google Maps, Docker, Spotify and many enterprise data sources.

## Common mistakes in answers
- Saying MCP replaces APIs.
- Forgetting dynamic discovery and standardisation as MCP's main advantages.

## Likely exam questions
- What is MCP and what problem does it solve?
- What is the difference between MCP and an API?
- What are the three MCP primitives?
- Why can an agent use a new MCP tool without code changes?
