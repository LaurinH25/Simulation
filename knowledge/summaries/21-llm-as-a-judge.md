# LLM as a Judge: Scaling AI Evaluation Strategies

Source: IBM Technology — https://www.youtube.com/watch?v=trfUBIDeI1Y · Transcript: `../transcripts/21-llm-as-a-judge.md`

## Core idea
Manually labeling hundreds of AI outputs takes a long time, and traditional metrics may not fit. **LLM-as-a-judge** uses an LLM to **evaluate other LLMs' outputs** — scalable, adaptable and able to explain its judgments — but it has **biases** you must watch for.

## Two strategies (reference-free evaluation)
1. **Direct assessment:** you design a **rubric** (e.g. "Is this summary clear and coherent? Yes / No") and each output is judged against it.
2. **Pairwise comparison:** the model compares two outputs ("Which is better, A or B?"); with many outputs, a **ranking algorithm** turns comparisons into an overall ranking.

User research on IBM's open-source framework **EvalAssist**: ~**half** preferred direct assessment (clarity and control over the rubric), ~**a quarter** preferred pairwise comparison (especially for subjective tasks), the rest a **combination** (direct assessment for compliance, then pairwise ranking to pick the best). The choice is task- and user-dependent.

## Benefits
1. **Scale:** handles hundreds or thousands of outputs quickly, in a structured way.
2. **Flexibility:** criteria often shift as you see more data; you can refine the rubric/prompt easily.
3. **Nuance:** traditional metrics like **BLEU and ROUGE** measure word overlap with a reference; LLM-as-a-judge can evaluate subjective qualities ("does it sound natural / human?") **without a reference**.

## Drawbacks — three biases
- **Positional bias:** favours an output because of its **position** (e.g. always option A).
- **Verbosity bias:** favours **longer** outputs even if repetitive or off-track — length mistaken for quality.
- **Self-enhancement bias:** favours outputs **it generated itself**.

Mitigation: good frameworks catch these, e.g. **positional swaps** (swap A and B and check whether the judgment changes). Bias doesn't mean the system is broken, just that you must stay vigilant.

## Common mistakes in answers
- Confusing it with benchmarks (`20`), which use fixed test sets and metrics.
- Naming biases that are not in the video instead of positional, verbosity and self-enhancement.

## Likely exam questions
- What is LLM-as-a-judge and why use it?
- What is the difference between direct assessment and pairwise comparison?
- What biases can an LLM judge have, and how can you detect them?
- How would you evaluate whether a company chatbot gives good answers?
