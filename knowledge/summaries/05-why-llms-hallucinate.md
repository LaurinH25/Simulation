# Why Large Language Models Hallucinate

Source: IBM Technology — https://www.youtube.com/watch?v=cfqtFvWOfg0 · Transcript: `../transcripts/05-why-large-language-models-hallucinate.md`

## Core idea
Hallucinations are LLM outputs that **deviate from facts or contextual logic** — "plausible-sounding nonsense", ranging from minor inconsistencies to completely fabricated statements. They have several causes, and users can reduce them.

## Types (from lowest granularity up)
1. **Sentence contradiction:** a sentence contradicts an earlier one ("the sky is blue" … "the sky is green").
2. **Prompt contradiction:** the output contradicts the prompt (asked for a positive review, writes a negative one).
3. **Factual contradiction / factual error:** a plain fact is wrong (e.g. Bard's claim about the James Webb telescope's first exoplanet picture).
4. **Nonsensical or irrelevant information:** content that doesn't belong ("Paris is also the name of a famous singer").

## Why they happen (the model is a black box, but common causes are known)
- **Data quality:** training data (e.g. Wikipedia, Reddit) contains noise, errors, biases and gaps; the model generalises without being able to verify accuracy.
- **Generation method:** methods such as beam search, sampling, maximum likelihood estimation or reinforcement learning trade off fluency vs diversity, coherence vs creativity, accuracy vs novelty (beam search favours generic, high-probability words).
- **Input context:** unclear, inconsistent or contradictory prompts mislead the model (e.g. "Can cats speak English?" without saying the conversation is about Garfield).
- As reasoning capabilities improve, hallucinations tend to decline.

## How to reduce them
1. **Clear and specific prompts** — say exactly what you want.
2. **Active mitigation:** adjust generation settings, e.g. a **lower temperature** gives more conservative, focused output; a higher temperature is more creative but raises the hallucination risk.
3. **Multi-shot prompting:** give several examples of the desired output so the model recognises the pattern.

Other course materials add **RAG** (see `09`) and **tool use such as web search** (Karpathy, see `00`) as further mitigations.

## Common mistakes in answers
- Saying hallucinations are simple "bugs" that can be fully removed.
- Naming only one cause; the video names data quality, generation method and input context.

## Likely exam questions
- What is a hallucination? Give an example.
- Why do LLMs hallucinate?
- How can a user reduce hallucinations?
- What does the temperature setting do?
