# What is Tool Calling?

Source: IBM Technology — https://www.youtube.com/watch?v=h8gMhXYAv1k · Transcript: `../transcripts/11-what-is-tool-calling.md`

## Core idea
Tool calling lets an LLM use **real-time data and actions** — databases, APIs, code — that it does not have on its own. **The LLM does not run the tool itself**: it **recommends** a tool call, and the application (or a library) **executes** it and sends the result back.

## Traditional tool calling — step by step
1. The **client application** sends the **messages** together with a **list of tool definitions** to the LLM.
2. The LLM looks at the message and the tools and **recommends which tool to call** and with which inputs.
3. The **application calls the tool** (e.g. the weather API).
4. The application sends the **tool result back to the LLM**.
5. The LLM interprets it and either recommends the **next tool** or gives the **final answer**.

Example: "What is the temperature in Miami?" → LLM recommends the weather API call → app calls it → 71 degrees → LLM answers "The weather in Miami is pretty nice, it's 71 degrees."

## The tool definition (written by the application developer)
- **Name** of the tool
- **Description**: what it does and when/how to use it
- **Input parameters** needed to call it

Tools can be APIs, databases, or code run by a code interpreter.

## Downsides and embedded tool calling
- In traditional tool calling the LLM can **hallucinate** or create **incorrect tool calls**.
- **Embedded tool calling:** a **library or framework** sits between the application and the LLM. It holds the tool definitions **and executes the tool calls**, and **retries** them if needed, then returns the final answer. This helps prevent hallucinated or wrong tool calls.

## Links to other topics
Tools are what lets an agent "act" (`13`); MCP standardises how tools are offered to agents (`12`); context engineering covers writing good tool descriptions (`10`).

## Common mistakes in answers
- Saying the LLM "uses the internet" or "runs the tool" itself — it only **proposes** the call.
- Leaving out that the tool result goes **back to the LLM** to produce the final answer.

## Likely exam questions
- What is tool calling?
- Who executes the tool — the model or the application?
- What does a tool definition contain?
- What is embedded tool calling and why is it used?
