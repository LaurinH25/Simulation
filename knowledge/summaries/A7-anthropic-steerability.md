# Anthropic Academy — Steerability

Source: Anthropic Academy, "AI Capabilities and Limitations", lesson 7 — https://www.youtube.com/watch?v=xPrUjVOLv68 · Transcript: `../transcripts/A7-anthropic-steerability.md`

## Core idea
Steerability is the model's **ability to follow your directions** — role, tone, format, word limit, rules — often on the first try. But **steerability is not understanding**: the model follows instructions through the same pattern completion it uses for everything else, so there is always a **gap between the words you typed and the intent you had**.

## Where it comes from
A pre-trained model is a document completer with no concept of helping. **Fine-tuning** on curated examples of good assistant behaviour teaches it to treat your text as a request, break tasks into steps and follow rules.

## Example: letter over spirit
"Summarize this report in under 100 words and make it punchy." The result is under 100 words and punchy — but the one qualified finding the user needed was cut because it made the text less punchy. The model **honoured what was said and missed what was meant**.

## The continuum
- **Capability zone:** short, concrete, easy-to-check directions ("respond as a table", "under 100 words", "use this exact schema").
- **Limitation zone:** **long chains of reasoning**, where a small mistake in step two carries through the later steps, and **abstract directions** such as "be insightful", where the model must guess.
- Question to ask: not "did I write a good prompt?" but **"how much room is there between what I typed and what I actually want?"**

## Strengths and failures
- **Strengths:** tight control over format and style, holding a persona, multi-step tasks, iterative refinement ("shorter", "more formal").
- **Failures:**
  1. **Reasoning drift** — small errors compound over long chains unnoticed.
  2. **Letter over spirit** — followed literally but uselessly.
  3. **Instructions as an attack surface** — malicious instructions hidden in a document or web page can be followed too (**prompt injection**).

## Product features that help
- **System prompts / custom instructions** — standing directions that don't dilute as the conversation grows.
- **Visible reasoning** — catch drift at step two, not in the final answer.
- **Structured output** (JSON schemas, function calling) — less room for letter-over-spirit results.

## What to do
1. **State the goal alongside the steps** ("I'm trying to persuade a skeptical audience").
2. **Break long chains with checkpoints** — ask for an intermediate result you can verify.
3. When an instruction lands literally but uselessly, **restate the goal, not the instruction**.
4. Keep **concrete, verifiable instructions near the task**.

## Link to the 4 Ds
Good **description** narrows the gap between words and intent. For **delegation**: tasks needing long reasoning chains or native numeric precision need tighter human checkpoints or a different tool.

## Common mistakes in answers
- Equating following instructions with understanding them.
- Repeating the same instruction more forcefully when the real problem is unclear intent.

## Likely exam questions
- What is steerability, and why is it not the same as understanding?
- Explain "letter over spirit" with an example.
- Which instructions are easy for a model to follow and which are hard?
- How would you set up a multi-step financial calculation with an AI so that errors don't compound?
