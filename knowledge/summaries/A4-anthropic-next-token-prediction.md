# Anthropic Academy — Next Token Prediction

Source: Anthropic Academy, "AI Capabilities and Limitations", lesson 4 — https://www.youtube.com/watch?v=3m_Fd5WgMQI · Transcript: `../transcripts/A4-anthropic-next-token-prediction.md`

## Core idea
The operation at the heart of generative AI is **prediction**: given everything so far, predict what comes next, one fragment at a time. It is closer to an **extraordinarily sophisticated autocomplete than to a search engine** — so a citation that merely *looks* real satisfies the pattern just as well as a real one.

## Well-worn vs thin paths
- **Well-worn path (capability zone):** tasks seen in countless variations — **summarising, reformatting, explaining common concepts, drafting in a familiar style**. Patterns are dense and consistent. Example: summarising a well-known essay.
- **Thin path (edge):** **novel territory, obscure topics**. Example: listing three papers by a mid-level researcher in a niche field with years — same confident, fluent tone, but some may be **fabricated**.
- The **same generative process** always runs; what changes is how well-worn the path is.

## Strength and weakness are the same property
- **Strengths:** fluent text in any register, rapid synthesis across fields, strong on anything resembling training data, coherent continuation.
- **Failures:** **hallucinations, inconsistency, misplaced confidence**.

## Product features that help
- **Citations and source grounding** — trace what's backed vs generated.
- **Trained uncertainty signalling** ("I'm not sure about this").
- **Constrained generation and skills** — narrow the space for fabrication.
- **Generator–verifier agent loops** — outputs checked against an outside source.

## How to work with outputs
1. **A confident tone does not signal accuracy** — smoothness and correctness are independent.
2. **Specificity is where fabrication concentrates:** names, dates, statistics, citations, quotes, URLs → check them.
3. Treat outputs as **drafts to verify**, especially for high stakes or unfamiliar domains.
4. Ask **where your task sits on the continuum** — well-worn paths are safer handoffs.
5. **Use product features** like citations; the model can't reliably tell grounded from invented — you must.

## Link to the 4 Ds
Next-token prediction is at the heart of **discernment** (evaluating output) and informs **delegation** (capability-zone tasks are safer to hand off).

## Common mistakes in answers
- Saying the model "looks up" or "retrieves" answers by default.
- Treating fluency or confidence as evidence of correctness.

## Likely exam questions
- Why is generative AI closer to autocomplete than to a search engine?
- Why can the same mechanism produce both fluent writing and fabricated facts?
- Which kinds of claims in an AI output should you check first, and why?
- Which tasks are "well-worn paths" and which are near the edge?
