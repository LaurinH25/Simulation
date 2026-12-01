# Anthropic Academy — What We Mean by AI

Source: Anthropic Academy, "AI Capabilities and Limitations", lesson 2 — https://www.youtube.com/watch?v=hHloEgJCuzA · Transcript: `../transcripts/A2-anthropic-what-we-mean-by-ai.md`

## Core idea
"AI" is a broad term. Most everyday AI — **recommendation engines, spam filters, fraud models, call routing** — **sorts, ranks, classifies and predicts**, but is **not generative**. **Generative AI** produces **new content** (text, images, code, audio, video). At its core, generative AI is a **prediction system**.

## How generative AI is created
1. **Pre-training:** trained on massive data to learn patterns.
2. **Fine-tuning:** refined to be broadly **safe, ethical and helpful**.

## Capability and limitation come from the same property
- AI is not uniformly capable or unreliable; it is strong and weak along **specific, predictable axes**.
- The **same mechanism** creates the strength and the weakness: AI writes compellingly **because** it is a prediction engine — and hallucinates **for the same reason**.
- Picture a line: **capability zone** at one end, **limitation zone** at the other. The mechanism always works the same way; what varies is **where your task lands**.

## The four properties (overview)
| Property | Question it answers |
|---|---|
| **Next-token prediction** | Where do the answers come from? Unless connected to an external source, the model isn't looking things up — it writes what comes next, one fragment at a time. |
| **Knowledge** | What does the model know? Broad but uneven, **frozen at a training cutoff**, shaped by its training data. |
| **Working memory** | What is it paying attention to now? Only what's in the **context window** is available. |
| **Steerability** | How much are you in control? Models are very directable, but there can be a **gap between what you intended and what landed**. |

## Goal: calibrated trust
Neither blind trust nor blanket distrust. For each task ask: **Where does it sit on each continuum? Well-trodden territory or near an edge? What are the stakes if it's wrong?**

## Common mistakes in answers
- Equating all AI with generative AI (fraud models and spam filters are AI but not generative).
- Treating capabilities and limitations as separate features rather than two sides of one mechanism.

## Likely exam questions
- What is the difference between generative AI and other AI such as a fraud detection model?
- Why can the same property make AI both strong and unreliable?
- What does "calibrated trust" mean?
