# What is Retrieval-Augmented Generation (RAG)?

Source: IBM Technology (Marina Danilevsky, IBM Research) — https://www.youtube.com/watch?v=T-D1OfcDW1M · Transcript: `../transcripts/09-what-is-retrieval-augmented-generation-rag.md`

## Core idea
RAG makes LLMs **more accurate and up to date** by first **retrieving relevant content** from a content store and then generating the answer **grounded in that content**, instead of relying only on what the model learned in training.

## The two LLM problems RAG addresses
The video's anecdote: asked which planet has the most moons, the presenter answers "Jupiter, 88 moons" from an article she read long ago.
1. **No source:** the answer is given confidently but without evidence.
2. **Out of date:** the knowledge is old (the current answer was Saturn, 146 moons, and it keeps changing).

An LLM on its own behaves the same way: it answers confidently from its parameters, even when wrong.

## How RAG works
1. The user asks a question.
2. The model is instructed: **first retrieve relevant content** from the **content store** — open (the internet) or closed (a collection of documents, policies, etc.).
3. The prompt now has **three parts**: the **instruction**, the **retrieved content**, and the **user's question**.
4. The model generates the answer and can **give evidence** (its source).

## Benefits
- **Up to date without retraining:** when information changes, you **update the data store**, not the model.
- **Sourced answers:** the model pays attention to primary source data and can cite evidence.
- **Less hallucination and less data leakage**, because it relies less on what it learned in training.
- It can say **"I don't know"** when the data store can't reliably answer the question, instead of making up something believable.

## Limitation
If the **retriever** is not good enough, the model doesn't get the best grounding information, and a question that *could* be answered may go unanswered. That's why work goes into improving both the **retriever** and the **generator**.

## Links to other topics
Embeddings (`07`) and vector databases (`08`) are typically used to find the relevant content; context engineering (`10`) describes RAG returning only the relevant sections of a document (hybrid semantic + keyword search).

## Common mistakes in answers
- Saying RAG **retrains** or fine-tunes the model on the documents — it **retrieves** them at question time and puts them into the prompt.
- Forgetting the "I don't know" benefit and the retriever-quality limitation.

## Likely exam questions
- What is RAG and which two LLM problems does it solve?
- What are the three parts of a RAG prompt?
- Why is RAG better than retraining when company policies change?
- What happens if the retriever is poor?
- A firm wants a chatbot for its internal policies — how would you build it?
