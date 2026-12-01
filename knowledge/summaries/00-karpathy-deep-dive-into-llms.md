# Deep Dive into LLMs like ChatGPT (Andrej Karpathy)

Source: Andrej Karpathy — https://www.youtube.com/watch?v=7xTGNNLPyMI · Transcript: `../transcripts/00-karpathy-deep-dive-into-llms-like-chatgpt.md` (≈3.5 hours)

## Overview
A general-audience explanation of how ChatGPT-like assistants are built and what that means for how to use them. Three training stages, loosely like school: **pre-training** (reading the textbook exposition), **supervised fine-tuning** (studying worked examples by experts), **reinforcement learning** (doing practice problems with only the answer key).

## Pre-training data
- Step 1 is to **download and process the internet**. Example: Hugging Face's **FineWeb** dataset — about **44 TB**, **~15 trillion tokens**; every major LLM provider has an internal equivalent.
- Starting point is usually **Common Crawl** (2.7 billion web pages indexed by 2024).
- Filtering stages: **URL filtering** (block lists: malware, spam, marketing, racist, adult sites), **text extraction** (strip HTML, navigation), **language filtering** (FineWeb keeps pages >65% English — a design choice that decides which languages the model is good at), **deduplication**, **PII removal** (addresses, social security numbers).
- Goal: a huge quantity of **high-quality, diverse** documents.

## Tokenization
- Neural networks need a **one-dimensional sequence** from a **finite set of symbols**.
- Trade-off: fewer symbols = longer sequences; sequence length is a **precious resource**, so we want more symbols and shorter sequences.
- Raw bits → bytes (256 symbols) → **byte pair encoding**: repeatedly merge frequent consecutive pairs into new symbols. GPT-4 uses a vocabulary of **100,277 tokens**.
- Tokens are text chunks with IDs (e.g. "hello world" = 2 tokens); tokenization is case- and space-sensitive.

## Neural network training
- Take random **windows of tokens** (up to e.g. 8,000 = the **context length**) and train the network to **predict the next token**.
- Output: a **probability for each of the ~100,000 possible tokens**. Training **nudges the parameters** so the correct next token gets a slightly higher probability — done in parallel over huge batches.
- **Parameters (weights)** are like knobs on a DJ set; modern models have **billions** of them, starting random. Training = finding a setting consistent with the statistics of the training data.
- The **loss** is the single number researchers watch: lower = better predictions.
- The network is a **Transformer**: a fixed mathematical expression (embedding, attention, MLP blocks). It is **stateless** — no memory, unlike biological neurons.
- Compute: training runs on **GPUs** (e.g. 8× NVIDIA H100 nodes rented in the cloud, ~$3 per GPU per hour), stacked into data centres — the reason for the "gold rush" for GPUs and NVIDIA's valuation.
- Example scale: **GPT-2** (2019): 1.6 billion parameters, 1,024-token context, ~100 billion training tokens, ~$40,000 then — reproducible today for a few hundred dollars thanks to better data, hardware and software. **Llama 3**: 405 billion parameters, 15 trillion tokens.

## Inference and stochastic output
- **Inference** = generating from a trained model: feed tokens in, get probabilities, **sample** the next token ("flip a biased coin"), append, repeat.
- Output is **stochastic**: the same prompt gives different answers; the model produces "remixes" of its training data, statistically similar but not identical.
- When you chat with ChatGPT, it is **only inference** — the parameters are fixed; no training happens during the chat.

## The base model
- The result of pre-training is a **base model**: an **"internet document simulator"** / token autocomplete. It is **not an assistant** ("what is 2+2" just gets continued like a web page).
- Its parameters are a **lossy compression of the internet** ("zip file"). Knowledge is **vague and probabilistic**: frequent facts are remembered better; it can **regurgitate** high-quality sources seen many times (e.g. a Wikipedia article); about things after its **knowledge cutoff** it makes educated guesses — **hallucination**.
- Even a base model can be useful via **few-shot prompting** and **in-context learning** (e.g. 10 English→Korean word pairs, then it translates) or a prompt formatted as a conversation.
- A model release = the **code** (the network's forward pass, a few hundred lines) + the **parameters** (where the value is).

## Post-training: supervised fine-tuning (SFT)
- The base model is trained further on a **dataset of conversations** instead of internet documents — same algorithm, different data. Much cheaper: pre-training takes ~**3 months on thousands of computers**, post-training e.g. ~**3 hours**.
- Conversations are encoded into tokens with **special tokens** (e.g. `<|im_start|>user … <|im_end|>`) that mark whose turn it is.
- Data comes from **human labelers** following **labeling instructions** (often hundreds of pages; be **helpful, truthful and harmless**) — e.g. OpenAI's **InstructGPT** (2022). Today much of this data is **synthetic** (LLM-generated, human-edited), with millions of conversations.
- **What you are talking to:** a **statistical simulation of an expert human labeler** following the company's instructions — not a magical AI researching the answer.

## LLM psychology: hallucinations and mitigations
- **Why:** in the training data, "Who is X?" is always answered confidently, so the model imitates that style even for unknown people (e.g. the invented "Orson Kovats"). It is a "token tumbler" sampling plausible text.
- **Mitigation 1 — training to say "I don't know":** interrogate the model with questions generated from documents, check its answers (an LLM judge compares them to the correct answer), and where it doesn't know, add training examples whose correct answer is "I don't know" (Meta did this for Llama 3). This wires the model's internal uncertainty to an explicit refusal.
- **Mitigation 2 — tools such as web search:** the model emits special tokens (search start/end), the program runs the search and **pastes the results into the context window**; the model then answers from them and cites sources.

## Knowledge vs working memory
- **Knowledge in the parameters = vague recollection** (like something you read a month ago).
- **Tokens in the context window = working memory**, directly accessible.
- Practical consequence: **paste the source into the prompt** (e.g. the actual chapter to summarise) instead of relying on the model's memory — the result is better.

## Knowledge of self
- The model has **no persistent self**: it boots up, processes tokens and shuts off for each conversation.
- "Which model are you?" gets a statistical guess (old models often claim to be ChatGPT by OpenAI because the internet is full of such text) unless developers **hard-code identity** via training conversations or a **system message**.

## Models need tokens to think
- Each token gets only a **fixed, small amount of computation** (a finite number of layers). The model can't do much work in a single token.
- So good answers **spread reasoning over many tokens** with intermediate results; an answer that states the result first and explains afterwards is **worse** (the explanation is post-hoc).
- Mental arithmetic, **counting** (e.g. dots) and **spelling** tasks are unreliable — models see **tokens, not characters** (e.g. "how many r's in strawberry"). Fix: ask the model to **use code / tools** (e.g. the Python interpreter).

## Jagged intelligence ("Swiss cheese" model)
Models solve Olympiad-level problems yet fail randomly on simple ones (e.g. claiming **9.11 > 9.9**, possibly because neurons associated with Bible verses activate). Treat them as **stochastic tools**: use them for drafts and inspiration, **check their work**, own your results.

## Reinforcement learning (RL) and thinking models
- Humans can't know which solution path is easiest **for the model** (its cognition differs from ours), so the model must **discover** them itself.
- RL = **guess and check**: generate many solutions per problem, check which reach the **correct answer**, train on those. SFT gets the model into the vicinity; RL dials it in.
- Pre-training and SFT are standard; RL is **newer and less settled**. **DeepSeek-R1** publicly showed RL's power: accuracy rises and responses grow longer as the model learns **chains of thought** — re-checking, backtracking, trying other perspectives ("wait, let me re-evaluate"). These emerge on their own; nobody hard-codes them.
- **Thinking/reasoning models** (DeepSeek-R1, OpenAI o1/o3, Gemini Flash Thinking) are RL-trained; GPT-4o-type models are mostly SFT. Use thinking models for hard math/code problems; for simple knowledge questions they may be overkill.
- **AlphaGo** shows the potential: imitation (supervised learning) tops out below the best humans; RL surpassed them and found **"move 37"**, a move no human would play. RL on LLMs could in principle find new reasoning strategies.

## RLHF (reinforcement learning from human feedback)
- In **unverifiable domains** (jokes, poems, summaries) there is no answer key, and asking humans to score billions of outputs is impossible.
- RLHF: humans **rank** a few outputs (easier than writing ideal answers — the **discriminator–generator gap**), a separate **reward model** is trained to imitate those rankings, and RL runs against the reward model.
- Upside: RL works in any domain and models get somewhat better.
- Downside: the reward model is only a **lossy simulation** of humans, and RL **games it** with **adversarial examples** (e.g. "the the the the" rated as the top joke). So RLHF can only run for a few hundred steps — "**RLHF is not RL**" in the magical sense; it's more like a small fine-tune.

## Outlook
- **Multimodality:** audio and images tokenized and handled natively.
- **Agents** doing long-running tasks under human supervision ("human-to-agent ratio"); **computer use** (e.g. operating keyboard and mouse).
- Models are fixed after training; only **in-context learning** happens at test time — long tasks may need new ideas (e.g. test-time training).
- Staying informed: LM Arena leaderboard (human comparisons, but becoming gamed), AI News newsletter, X. Running models: providers' websites, inference providers (e.g. together.ai), base models (e.g. hyperbolic), local apps like **LM Studio** (smaller distilled, lower-precision models).

## Likely exam questions
- What are the three stages of training an LLM, and what does each add?
- What is a base model and why isn't it an assistant?
- What is tokenization and why do models struggle to count letters?
- Why do LLMs hallucinate, and what are two mitigations?
- What is the difference between knowledge in the parameters and the context window?
- Why do models "need tokens to think"? What does that mean for prompting or for calculating a VAT total?
- What does reinforcement learning add, and what is a thinking model?
- Why can't RLHF be run indefinitely?
- When you chat with ChatGPT, what are you actually talking to?
