# Anthropic Academy — Knowledge

Source: Anthropic Academy, "AI Capabilities and Limitations", lesson 5 — https://www.youtube.com/watch?v=IXTwysBoYDE · Transcript: `../transcripts/A5-anthropic-knowledge.md`

## Core idea
A model has read more than any human could, so it *feels* like it knows everything — but it has **predictable knowledge gaps**. Its knowledge comes **only** from training (text from the internet, public datasets, other written sources), and **training ends at a knowledge cutoff**. The right question is not "does the AI know this?" but **"how well represented was this in what it read?"**

## How the model knows things
Through billions of rounds of "what comes next?", it builds internal representations of concepts, relationships and facts. It has **no experiences** and **doesn't browse the web** unless a product gives it a search tool.

## The knowledge continuum
- **Capability zone:** mainstream science, popular programming languages, well-documented history — frequent, consistent, pre-cutoff. Example: "explain photosynthesis" → detailed, accurate.
- **Edge:** rare topics, **post-cutoff events**, niche domains, **local knowledge**. Example: "who is the current mayor of Toledo?" → may name someone who held the job two years ago; the model can't tell.

## Strengths
- Extraordinarily **broad** general knowledge; deep in well-represented domains.
- **Connections across fields**, because concepts that appear together end up close together in the model's internal representation — **embeddings** (meanings as points in a mathematical space where similar meanings cluster).

## Five characteristic limitations
1. **Knowledge cutoff** — nothing after training exists for the model.
2. **Staleness** — true at training time, maybe changed since; the model can't know.
3. **Uneven coverage** — rare topics, minority languages, niche domains, recent developments suffer.
4. **Inherited bias** — its sense of "normal" reflects training-data blind spots (what a doctor, a family or a professional "looks like").
5. **Source amnesia** — it usually can't say where a piece of knowledge came from.

## Product features that extend knowledge at runtime
- **Web search** — current information, routing around the cutoff.
- **MCP connections** — documents it never trained on (company wiki, specialised databases).
- **Tools** — real-time calculators or databases instead of absorbed patterns.
- **Explicit cutoff disclosure** — tells you when to double-check.

## When gaps are likely — and what to do
Likely when the topic is **time-sensitive** (current events, prices, who holds a position), **niche/local/less-represented language**, **after the cutoff**, relies on the model's sense of "typical", or **web search is off**.
Protect yourself: **verify time-sensitive facts**, **test before trusting in a new domain** (brilliance doesn't transfer next door), **watch for default assumptions**, **use search/retrieval when available**.

## Link to the 4 Ds
- **Delegation:** does the model know this domain, or must you bring the knowledge via context, documents or search?
- **Discernment:** claims in the weak zone (recent, rare, local) need independent verification.

## Common mistakes in answers
- Assuming the model knows current facts or browses the web by default.
- Assuming expertise in one domain means reliability in a neighbouring one.

## Likely exam questions
- Where does a model's knowledge come from, and what is a knowledge cutoff?
- Why can a model explain photosynthesis well but get the current mayor of a city wrong?
- Name limitations of model knowledge besides the cutoff.
- How can a company give a model knowledge it was never trained on?
