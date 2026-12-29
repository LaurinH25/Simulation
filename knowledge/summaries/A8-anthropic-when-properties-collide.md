# Anthropic Academy — When Properties Collide

Source: Anthropic Academy, "AI Capabilities and Limitations", lesson 8 — https://www.youtube.com/watch?v=b_wzPh4FQa4 · Transcript: `../transcripts/A8-anthropic-when-properties-collide.md`

## Core idea
The four properties (next-token prediction, knowledge, working memory, steerability) are interconnected. **Most real-world AI surprises are two properties meeting at the same time**, not one failing alone. If you can **name which two, the fix becomes obvious**.

## Collision 1: the fabricated citation
**Next-token prediction meets knowledge.**
- *Symptom:* on a niche topic the model gives a paper title and author names that sound right, but the paper doesn't exist.
- *Cause:* the model generates what a plausible citation looks like, while underneath there is a knowledge gap it doesn't know about. It **can't tell what it knows from what it is generating**.
- *Fix:* verify specifics independently, or better, use a tool with **source grounding** so real documents are retrieved.

## Collision 2: the ignored constraints
**Working memory meets steerability.**
- *Symptom:* you set careful constraints at the start; 20 messages later half of them are ignored.
- *Cause:* the early context has faded (pushed out of the window or given less attention), and the model follows the instructions that are **most salient right now**, so later messages quietly override earlier ones.
- *Fix:* **resupply the critical context**, or start a fresh conversation with the essentials up front.

## Diagnose before you fix
- Ask first: **"Which properties am I looking at with this task?"** The **diagnosis determines the fix**.
- A knowledge problem and a working memory problem can **look similar on the surface** but need completely different responses.
- Jumping straight to "how do I fix my prompt?" is guessing.

## Link to the 4 Ds
- **Discernment:** naming the failure turns "that wasn't quite right" into a targeted step, e.g. "I need to reground this in a source".
- **Delegation:** the same compound failure on the same kind of task is a signal to restructure it, break it into smaller pieces, or keep it for yourself.

## Common mistakes in answers
- Explaining a failure with one property only.
- Treating every bad output as a prompt-wording problem.

## Likely exam questions
- Which two properties cause a fabricated citation, and how do you fix it?
- Why does a model start ignoring rules you set at the beginning of a long chat?
- Why should you diagnose the properties before rewriting your prompt?
- An AI assistant invents an accounting standard reference in a report. Diagnose the failure and suggest a fix.
