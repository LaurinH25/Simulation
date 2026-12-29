# Knowledge base index

The knowledge base has two layers:

- **`summaries/`** — one structured summary per course video: core idea, key concepts, how it works,
  business relevance, common mistakes in answers, likely exam questions. **Use these first** — they
  are the answer key for the interview.
- **`transcripts/`** — the full original transcripts. Use them to **check a detail** that the
  summary does not settle (search them; don't read the long Karpathy one in full).
- Files starting with **`A`** are the Anthropic Academy course "AI Capabilities and Limitations"
  (YouTube playlist PLB69BOmBztIs0bGPJ7rCxv3a1zoNbaj-3). See `anthropic-academy/README.md` for the lesson list.

Levels: **B** = basic (definitions), **I** = intermediate (how it works / compare),
**A** = advanced (apply to a business case, trade-offs).

## Topics

| Summary | Topic | Levels it supports |
|---------|-------|--------------------|
| `00-karpathy-deep-dive-into-llms.md` | How ChatGPT-like models are built: pre-training data, tokenization, training, inference, base model, SFT, hallucinations, knowledge vs working memory, "tokens to think", jagged intelligence, RL and thinking models, RLHF | B, I, A — use one **section** per question |
| `01-how-large-language-models-work.md` | What an LLM is; foundation models; data + architecture + training; fine-tuning; business uses | B, I |
| `02-ai-ml-deep-learning-generative-ai.md` | AI ⊃ ML ⊃ deep learning ⊃ generative AI; expert systems; foundation models | B |
| `03-what-are-transformers.md` | Encoder/decoder, attention, parallel processing vs RNNs, semi-supervised learning | B, I |
| `04-what-is-a-context-window.md` | Tokens, what fills the window, three challenges of long windows | B, I |
| `05-why-llms-hallucinate.md` | Types, causes, mitigations (prompts, temperature, multi-shot) | B, I |
| `06-ai-agents-vs-business-rules.md` | Deterministic rules vs probabilistic agents; hybrid flow with guardrails and human in the loop | I, A |
| `07-what-are-word-embeddings.md` | Words as vectors; TF-IDF, word2vec, GloVe; contextual embeddings | B, I |
| `08-what-is-a-vector-database.md` | Vectors, embeddings, similarity search; flexibility, scalability, speed | B, I |
| `09-retrieval-augmented-generation-rag.md` | Retrieve-then-generate; up to date, sourced, "I don't know"; retriever quality | B, I, A |
| `10-context-vs-prompt-engineering.md` | Prompt techniques vs context components (memory, state, RAG, tools, dynamic prompts) | I, A |
| `11-what-is-tool-calling.md` | LLM recommends, app executes; tool definitions; embedded tool calling | B, I |
| `12-mcp-vs-api.md` | MCP architecture and primitives; REST APIs; discovery and standardisation; MCP wraps APIs | I |
| `13-what-are-ai-agents.md` | Compound AI systems, control logic, reason/act/memory, ReAct, autonomy scale | B, I, A |
| `14-ai-agents-in-real-world-workflows.md` | Agents as coordination layers; onboarding, IT support, invoice processing, triage | A |
| `15-ai-agent-skills.md` | SKILL.md, progressive disclosure, skills vs MCP/RAG/fine-tuning, security | I |
| `16-four-types-of-agent-memory.md` | Working, semantic, procedural, episodic memory (CoALA) | I, A |
| `17-large-reasoning-models.md` | Thinking before answering; how LRMs are trained; test-time compute; cost trade-off | I, A |
| `18-ai-stack.md` | Infrastructure, models, data, orchestration, application | I |
| `19-prompt-injection.md` | Direct/indirect injection, jailbreaks, consequences, defences | I, A |
| `20-llm-benchmarks.md` | Three steps, metrics, limitations | I |
| `21-llm-as-a-judge.md` | Direct assessment vs pairwise; benefits; positional, verbosity, self-enhancement bias | I |
| `22-explainable-ai.md` | Black box; LIME, DeepLIFT, decision understanding; drift; regulation | I, A |
| `23-synthetic-data.md` | Definition, uses (finance, healthcare), risks, generation | B, I |
| `24-selecting-ai-use-cases.md` | GenAI not always right; problem↔tech; needs, capabilities, integration, skills | A |
| `A1-anthropic-intro-capabilities-and-limitations.md` | Course frame: 4 Ds of AI fluency; four properties as continua; failures = two properties meeting | B, I |
| `A2-anthropic-what-we-mean-by-ai.md` | Generative vs other AI; prediction system; capability and limitation from one mechanism; calibrated trust | B, I |
| `A3-anthropic-how-ai-gets-its-character.md` | Pre-training (document completer) vs fine-tuning (assistant); sycophancy, verbosity, overcaution, loose confidence calibration | B, I, A |
| `A4-anthropic-next-token-prediction.md` | Autocomplete not search; well-worn vs thin paths; where fabrication concentrates; how to verify | B, I, A |
| `A5-anthropic-knowledge.md` | Knowledge cutoff, staleness, uneven coverage, inherited bias, source amnesia; search/MCP/tools as fixes | B, I, A |
| `A6-anthropic-working-memory.md` | Context window as fixed workspace; silent drop-off, resets between sessions, "cliff", lost in the middle; how to structure long work | B, I, A |
| `A7-anthropic-steerability.md` | Following instructions vs understanding; letter over spirit, reasoning drift, prompt injection; goals and checkpoints | B, I, A |
| `A8-anthropic-when-properties-collide.md` | Failures as two properties meeting: fabricated citation, ignored constraints; diagnose before fixing | I, A |
| `A9-anthropic-next-steps.md` | Four properties mapped to the 4 Ds; calibrated trust as a habit with four checks | I, A |

Each summary ends with **"Likely exam questions"** — use them as inspiration, but vary the wording.

## Cross-topic advanced questions (for the last questions of an interview)

- An accounting firm wants a chatbot that answers questions about its internal policies. Which
  techniques does it need and why? (`09`, `07`, `08`, `04`)
- A company wants an agent that reads supplier emails and pays invoices. What could go wrong and how
  would you design it? (`14`, `19`, `06`, `05`)
- You must show management that an AI system works. How would you evaluate it? (`20`, `21`)
- Why might you combine a business rules engine with an AI agent rather than choose one? (`06`, `22`)
- An agent forgets a customer's preferences between sessions. Which memory is missing and how would
  you add it? (`16`, `10`)
- A manager wants to use GenAI for the monthly financial forecast. What do you advise? (`24`, `00`
  "tokens to think", `17`)
- A bank trains its fraud model partly on synthetic data. What risks do you see? (`23`, `22`)
