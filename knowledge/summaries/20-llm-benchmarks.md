# What are Large Language Model Benchmarks?

Source: IBM Technology — https://www.youtube.com/watch?v=kDY4TodQwbg · Transcript: `../transcripts/20-what-are-large-language-model-benchmarks.md`

## Core idea
LLM benchmarks are **standardised frameworks for assessing LLM performance**: they give the model a task, evaluate it with a specific **metric**, and produce a **score**. They help **compare models** for a specific task (e.g. coding, translation, summarisation) and **fine-tune** models to improve them.

## Three steps of a benchmark
1. **Set up and prepare sample data** — the test material (text documents, coding problems, math problems, depending on the use case).
2. **Test the LLM** — using a **zero-shot**, **few-shot** or **fine-tuned** approach (how many labeled examples the model gets before the test).
3. **Scoring** (arguably the most important) — a metric measures how close the output is to the expected solution:
   - **Accuracy:** number of correct predictions
   - **Recall:** number of true positives
   - **Perplexity:** how well a model predicts
   Usually several metrics are combined into a **score from 0 to 100**.

## Examples from the video
- **Track team analogy:** candidates must pass 200 m, 400 m and 800 m races; passing all three = 100, two = 66, one = 33.
- **Three LLMs on a science test**, scored by accuracy: 90, 70, 30 → LLM 1 is theoretically best *for this specific test*.

## Limitations
1. May not capture **edge cases** or very specific, unusual scenarios — not specific enough for your problem.
2. Can be **too specific** and cause the model to **overfit** — a high score doesn't show how it performs on new, unseen data.
3. **Finite lifespan:** once models reach the top score, the benchmark must be changed and new benchmarks developed.

Despite this, benchmarks are a good, quick way to compare models on different tasks.

## Link to other topics
For subjective outputs without a reference answer, **LLM-as-a-judge** (`21`) is an alternative evaluation method.

## Common mistakes in answers
- Treating a high benchmark score as proof the model will work for *your* business task.

## Likely exam questions
- What is an LLM benchmark and what is it used for?
- What are the three steps of running a benchmark?
- Name metrics used in benchmarks.
- What are the limitations of benchmarks?
