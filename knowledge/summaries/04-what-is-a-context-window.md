# What is a Context Window?

Source: IBM Technology — https://www.youtube.com/watch?v=-QVoIxEpFkM · Transcript: `../transcripts/04-what-is-a-context-window.md`

## Core idea
The context window is an LLM's **working memory**: the maximum amount of text, measured in **tokens**, that the model can pay attention to at once. Anything outside it is no longer available to the model.

## Key concepts
- **Token:** the smallest unit of language a model uses — a character, part of a word, a whole word or a short phrase. Created by a **tokenizer**; different tokenizers split text differently. Rule of thumb: **1 English word ≈ 1.5 tokens** (100 words ≈ 150 tokens).
- **Self-attention:** computes weights showing how relevant each token is to every other token; the window size is the maximum number of tokens it can attend to.
- **Size:** early LLMs had ~2,000 tokens; IBM Granite 3 has 128,000; other models more.

## When a conversation is too long
Earlier messages fall outside the window and are no longer available. The model then makes educated guesses about what came earlier, which can lead to **hallucinations**.

## What fills the context window (more than the chat)
- User prompts and model responses
- The **system prompt** (often hidden; conditions what the model can and cannot do)
- Attached documents and source code
- Information retrieved for **RAG**

## Why bigger is not always better — three challenges
1. **Compute:** requirements scale **quadratically** — doubling the input tokens needs about **four times** the processing, because each new token is compared with every previous token.
2. **Performance:** models can be overwhelmed by detail and take shortcuts; a 2023 paper found they do best when relevant information is at the **beginning or end** and worse when it is **in the middle** of a long context.
3. **Safety:** a longer window is a bigger **attack surface**; malicious content hidden deep in a long input can make **jailbreaking** harder for safety mechanisms to detect.

## Common mistakes in answers
- Measuring the window in words or characters instead of tokens.
- Saying "bigger is always better" without naming the trade-offs.

## Likely exam questions
- What is a context window and how is it measured?
- What happens when a conversation exceeds the context window?
- What, besides the conversation, takes up space in the context window?
- Why isn't a bigger context window always better?
