# AI Agents vs Business Rules: Probabilistic vs Deterministic

Source: IBM Technology — https://www.youtube.com/watch?v=i1ZmNUbRGD4 · Transcript: `../transcripts/06-ai-agents-vs-business-rules-probabilistic-vs-deterministic.md`

## Core idea
Business rules and AI agents both automate decisions. **Rules are deterministic** (same input → same output); **agents are probabilistic** (they pick from a probability distribution, so the same request can get different answers). Most real systems use a **hybrid** of both.

## Business rules engine
- Logic written down explicitly by a person: **conditions + action** ("IF order < 30 days old AND not final sale THEN approve refund").
- Boolean logic, no guesswork → **deterministic**: the output is a fixed function of the input.
- Best when the decision is **well-defined** and inputs are **structured**: refund policies, loan eligibility checks, insurance pricing tiers.
- Advantages: the rule that fired **is the explanation** (great for **audits** and regulated work); each branch can be **unit-tested**; **no AI inference cost**.
- Weakness: only handles what was **anticipated**.

## AI agent
- You give it a **goal, context and tools**; it works out the steps itself.
- Built on an LLM that predicts next tokens → picks from a range of likely answers → **probabilistic**.
- Best when the logic can't be written in advance: **messy, unstructured input** (free text, photos) or cases nobody anticipated, where **judgment** is needed (e.g. returning dumbbells "because they're too heavy").
- **Generalises** from patterns instead of fixed branches; can call tools (e.g. a vision model to inspect a photo of a broken blender, or the order system for purchase history).

## The hybrid flow
1. Request → **rules engine first** (cheap and fast): clear cases are approved or declined directly. Most cases are clear-cut.
2. Only cases the rules can't decide are **escalated to the agent**, which gathers context with tools and **recommends** a decision.
3. The recommendation passes **deterministic guardrails** (e.g. above an amount threshold → **human in the loop**) before the final decision.

## Common mistakes in answers
- Saying agents have replaced business rules.
- Calling the agent deterministic, or forgetting that probabilistic means the same input can produce different outputs.

## Likely exam questions
- What is the difference between deterministic and probabilistic decisions?
- When should a company use business rules and when an AI agent?
- Design a refund (or invoice approval) process that uses both.
- Why are business rules easier to audit?
