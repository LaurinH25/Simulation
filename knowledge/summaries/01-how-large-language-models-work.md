# How Large Language Models Work

Source: IBM Technology — https://www.youtube.com/watch?v=5sLYAQS9sWQ · Transcript: `../transcripts/01-how-large-language-models-work.md`

## Core idea
A large language model (LLM) is a **foundation model applied to text** (and text-like data such as code). It is built from three things — **data, architecture and training** — and learns to generate human-like text by repeatedly predicting the next word.

## Key concepts
- **Foundation model:** pre-trained on large amounts of unlabeled data in a self-supervised way, so it learns general patterns that can be adapted to many tasks.
- **Large:** models of tens of gigabytes, trained on up to petabytes of text (1 GB ≈ 178 million words). GPT-3: 45 TB of data, 175 billion parameters.
- **Parameter:** a value the model can adjust as it learns; more parameters = more complex model.
- **GPT** = Generative Pre-trained Transformer.

## How it works
1. **Data:** huge text corpora (books, articles, conversations).
2. **Architecture:** a neural network — for GPT a **transformer**, which handles sequences and understands each word in relation to every other word in the sentence.
3. **Training:** the model predicts the next word ("the sky is …"), starts with random guesses, and adjusts its parameters each iteration to reduce the difference between prediction and actual word, until it produces coherent text.
4. **Fine-tuning:** further training on a smaller, task-specific dataset turns the general model into an expert at a specific task.

## Business relevance
- Customer service chatbots that handle routine queries and free human agents for complex cases.
- Content creation: articles, emails, social media posts, scripts.
- Software development: generating and reviewing code.

## Common mistakes in answers
- Saying an LLM "looks up" answers in a database — it generates text from patterns learned in training.
- Forgetting fine-tuning as the step that specialises a general model.

## Likely exam questions
- What is an LLM and how does it relate to a foundation model?
- What three components make up an LLM?
- How does an LLM learn during training?
- What is fine-tuning and why is it used?
