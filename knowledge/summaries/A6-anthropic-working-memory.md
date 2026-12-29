# Anthropic Academy — Working Memory

Source: Anthropic Academy, "AI Capabilities and Limitations", lesson 6 — https://www.youtube.com/watch?v=i5MB0wrXtSo · Transcript: `../transcripts/A6-anthropic-working-memory.md`

## Core idea
Everything the model can pay attention to sits in one **fixed-size workspace, the context window**: your instructions, its earlier replies, uploaded documents, the conversation. The model can only attend to what is **inside** it. Unlike the other three properties, which degrade gradually, working memory **has a cliff**: it tends to work right up until it doesn't.

## How the window behaves
- **Hard size limit:** when it is exceeded, something falls off — usually the **oldest** material, and usually **silently**. The model doesn't announce it.
- **Empties between sessions** by default: a new chat starts from zero, unless a feature such as memory or a CLAUDE.md file carries something forward.
- **Why it is fixed:** the model processes the **entire context as a single block** every time it generates a response, and there is a ceiling on how much it can hold and still answer coherently.
- **Lost in the middle:** material buried in the middle of a very long input tends to carry less weight than material at the beginning or end.

## The continuum
- **Capability zone:** material fits comfortably and you stay in the current session. Context is **genuine leverage**: upload a style guide, glossary or constraints and the model adapts immediately, with **no retraining**.
- **Limitation zone:** very long documents, long-running conversations, expecting it to remember last week.

## Product features that soften the edge
- **Memory** — saves selected facts across sessions.
- **Compaction / summarisation** — condenses the history to free up room.
- **Projects and workspaces** — keep standing documents in context without re-uploading.
- **Skills** — keep instructions minimal until a task needs them.
- **Multi-agent workflows** — each agent has its own context window.
- **Larger context windows** — push the cliff further out.

## Warning signs
Quality slips in a very long conversation; details from the middle of a long document are missing; you expect recall from an earlier session without a memory feature.

## What to do
1. **Lead with what matters** — most important material near the top.
2. **Chunk long work into passes** instead of one giant upload.
3. **Use features that save context**, such as projects or skills.
4. **Start fresh** when quality degrades: a new chat with a short summary can outperform pushing through. The slippage is often a **context limit, not a capability limit**.

## Link to the 4 Ds
Working memory is what makes **description** work: instructions, constraints and examples only have an effect if they are inside the window.

## Common mistakes in answers
- Assuming the model remembers earlier chats by default.
- Expecting a warning when content drops out of the window.
- Saying that giving the model a document "trains" it — it only adapts within the session.

## Likely exam questions
- What is in the context window, and what happens when it is full?
- Why does working memory have a "cliff" while the other properties degrade gradually?
- What is the "lost in the middle" effect, and how should you structure a long document because of it?
- A long chat with an AI assistant is getting worse. What is probably happening and what do you do?
