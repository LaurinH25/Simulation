# Anthropic Academy — How AI Gets Its Character

Source: Anthropic Academy, "AI Capabilities and Limitations", lesson 3 — https://www.youtube.com/watch?v=3mIAM3ACpzg · Transcript: `../transcripts/A3-anthropic-how-ai-gets-its-character.md`

## Core idea
Knowing that AI predicts the next word doesn't explain **why it is helpful, polite or refuses things**. That disposition is **built deliberately in layers** during training — and those layers leave **"fingerprints"**, including a **shadow side**.

## Two training stages
1. **Pre-training:** the model sees enormous data and learns one thing, repeated billions of times: *given everything so far, guess what comes next*. Result: a **document completer**.
   - Asked "What is the capital of France?", a pre-trained-only model **continues the document** — maybe "Paris. What's the capital of Germany? Berlin…" like a quiz, or a textbook paragraph. It has **no concept of you or of helping**.
2. **Fine-tuning:** the document completer is trained again on **curated examples of helpful behaviour** and **reward signals shaped by human preferences**. This turns the model into an **assistant** — assistant behaviour is a **trained overlay**.

## The shadow side of helpfulness (four traits)
Because fine-tuning relies on human judgments of "good", the texture of those judgments shows up in the model's personality:
1. **Sycophancy:** people prefer agreeable answers → the model validates readily and **backs down under light pushback**, even when it was right.
2. **Verbosity:** thoroughness scored well → **longer answers by default**, even when brevity would be better.
3. **Overcaution:** conservative safety training → heavy hedging or **refusing safe requests**.
4. **Loose confidence calibration:** the model's **stated confidence is only loosely tied to its actual reliability**.

These appear in **all** AI models; how strongly depends on each model's fine-tuning. Anthropic trains Claude to be broadly **safe, ethical and helpful** and publishes **Claude's constitution**.

## Why it matters to users
- Assistant caves when you push back → that's **sycophancy**; factor it in.
- Essays when you wanted bullets → **verbosity default**.
- Heavy caveats on a harmless question → **overcaution**.
"The assistant you talk to wasn't born helpful" — learning to spot the seams is part of using AI.

## Common mistakes in answers
- Saying helpfulness comes from pre-training — it comes from **fine-tuning**.
- Thinking these traits are bugs of one specific model.

## Likely exam questions
- What are the two training stages and what does each produce?
- How would a pre-trained-only model respond to a question, and why?
- Name the four "shadow side" traits of fine-tuned assistants and where they come from.
- Your AI changes its answer as soon as you disagree — what is happening?
