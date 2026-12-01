# Anthropic Academy — Intro to AI Capabilities and Limitations

Source: Anthropic Academy, "AI Capabilities and Limitations", lesson 1 — https://www.youtube.com/watch?v=Mx9NLabVtg0 · Transcript: `../transcripts/A1-anthropic-intro-to-ai-capabilities-and-limitations.md`

## Core idea
The course is the companion to Anthropic's **AI Fluency** course. AI Fluency covers the **human competencies — the "4 Ds": Delegation, Description, Discernment, Diligence**. This course covers **what the machine does** when prompted and why, giving you a **durable mental model** of where AI outputs come from.

## Why it matters
- You **can't delegate** a task well without knowing where the model is strong and weak.
- You **can't discern** output quality without knowing how the output was produced.
- Examples: knowing that AI is a **prediction engine** changes how you **describe** tasks; knowing the **context window** changes how you **delegate** long tasks.

## Course roadmap
1. **Two training stages** that give AI its character: **pre-training** (builds a **document completer**) and **fine-tuning** (shapes it into an **assistant**).
2. **Four core properties** of generative AI: **next-token prediction, knowledge, working memory, steerability**. Each is a **continuum** from a **capability zone** to an **edge/limitation zone**; you learn to place your task on it.
3. **How properties interconnect:** most real failures are **two properties meeting**:
   - a **hallucinated citation** = next-token prediction meeting a **knowledge gap**;
   - **drift in a long conversation** = working memory meeting steerability.

## Durable, not product-specific
Models change (bigger context windows, fewer hallucinations, new features), but the **shape of the properties stays**: there will still be next-token prediction, a knowledge cutoff, and a context-window edge.

## Learning approach
Test each property on **your own real tasks in a domain where you are the expert**, so you can tell when something is off — "a calibration you can feel, not a list of terms."

## Likely exam questions
- What are the 4 Ds of AI fluency, and how does this course relate to them?
- What are the four core properties of generative AI?
- Give an example of a failure caused by two properties meeting.
