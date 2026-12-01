# What Is an AI Stack?

Source: IBM Technology — https://www.youtube.com/watch?v=RRKwmeyIc24 · Transcript: `../transcripts/18-what-is-an-ai-stack.md`

## Core idea
A useful AI system is much more than a model. The **AI stack** has **five layers — infrastructure, models, data, orchestration, application** — and choices at each layer affect the solution's **quality, speed, cost and safety**, whether you build everything yourself or use services that manage some layers.

Running example: an AI application that helps drug-discovery researchers analyse the latest scientific papers.

## The five layers
1. **Infrastructure:** LLMs usually need AI-specific hardware (**GPUs**). Deployment options: **on-premise** (buy your own), **cloud** (rent and scale up/down), **local** (a laptop, for smaller models).
2. **Models:** choose along three dimensions — **open vs proprietary**, **size** (large vs small language models; small ones fit lighter hardware but may be less capable), **specialisation** (reasoning, tool calling, code, languages). Over 2 million models on catalogs like Hugging Face.
3. **Data:** models have a **knowledge cutoff** and are trained on public data, so you add data: **data sources**, **pipelines** (pre-/post-processing), **vector databases** (data turned into embeddings) and **retrieval / RAG**.
4. **Orchestration:** complex tasks need more than one prompt → break the input into smaller tasks: **thinking/planning** (model reasoning), **execution** (tool/function calling), **reviewing** (the LLM critiques its own output, feedback loops). Evolving fast, with protocols like **MCP**.
5. **Application:** what the user works with.
   - **Interfaces:** text in/out, but also images, audio, datasets; plus **revisions and citations** so users can edit or question outputs.
   - **Integrations:** other tools sending inputs to the AI system, and outputs flowing automatically into the user's daily tools.

## Common mistakes in answers
- Naming only the model.
- Mixing up the data layer (what the system knows) and orchestration (how the task is broken down and executed).

## Likely exam questions
- What layers make up an AI stack, and what does each do?
- Why is the model "just one piece of the puzzle"?
- What are the options for deploying AI infrastructure?
- Why is a data layer needed if the model was trained on huge amounts of data?
