# What are Transformers?

Source: IBM Technology — https://www.youtube.com/watch?v=ZXiruGOCn9s · Transcript: `../transcripts/03-what-are-transformers.md`

## Core idea
A transformer is a deep learning model that **transforms one sequence into another** (e.g. an English sentence into French). Its key innovation is the **attention mechanism**, which captures the context of every word and lets the model process sequences **in parallel**.

## Key concepts
- **GPT-3** (Generative Pre-trained Transformer, 3rd generation): an **auto-regressive** language model producing human-like text.
- **Encoder:** works on the input sequence; its layers produce encodings that define which parts of the input are relevant to each other.
- **Decoder:** uses those encodings and their context to generate the output sequence.
- **Sequence-to-sequence learning:** takes a sequence of tokens and predicts the next word of the output sequence.
- **Semi-supervised learning:** pre-trained **unsupervised** on a large unlabeled dataset, then **fine-tuned supervised** to perform better.
- **Attention mechanism:** provides context around each item in the input instead of reading strictly word by word.

## Why transformers beat older models
- **Recurrent neural networks (RNNs)** must process input **in order**.
- Transformers don't need to: attention identifies the context that gives each word meaning, and they **run sequences in parallel**, which **vastly speeds up training**.
- Translation is not a word-by-word lookup: word order and phrasing differ between languages, which attention handles.

## Applications
Translation, document summaries, writing new documents (e.g. blog posts), playing chess, image processing rivalling convolutional neural networks.

## Common mistakes in answers
- Thinking a transformer translates word by word.
- Forgetting that parallel processing (thanks to attention) is why transformers train faster than RNNs.

## Likely exam questions
- What does a transformer do and what are its two parts?
- What is the attention mechanism and why does it matter?
- Why are transformers faster to train than RNNs?
- What does "semi-supervised" mean for transformers?
