# What are Word Embeddings?

Source: IBM Technology — https://www.youtube.com/watch?v=wgfSDrqYMJ4 · Transcript: `../transcripts/07-what-are-word-embeddings.md`

## Core idea
Word embeddings represent **words as numeric vectors** so that **words with similar meanings are close together** in vector space; distance and direction encode similarity. This is needed because most ML algorithms **can't process raw text — they need numbers**.

## Applications (natural language processing, NLP)
- **Text classification:** spam detection, topic categorisation.
- **Named entity recognition (NER):** identifying names of people, places, organisations.
- **Word similarity and analogies:** king is to queen as man is to woman.
- **Question answering, clustering, recommendations:** measuring semantic similarity between words or documents.

## How embeddings are created
1. Train a model on a large corpus (e.g. all of Wikipedia).
2. Preprocess: tokenization, removing stop words and punctuation.
3. A **sliding context window** identifies target and context words.
4. The model learns to predict words from their context, placing similar words close together and adjusting parameters to minimise prediction errors.

Real embeddings have **hundreds of dimensions** (the toy example uses 3: apple and orange close together; happy and sad pointing in opposite directions).

## Two approaches
- **Frequency-based**, e.g. **TF-IDF** (term frequency–inverse document frequency): highlights words frequent in one document but rare across the corpus ("espresso" in a coffee document; "the" scores low).
- **Prediction-based:** learns semantic relationships from context ("dog" associated with bark, wag, tail). Models: **word2vec** (Google, 2013; CBOW predicts a word from its context, skip-gram predicts the context from a word) and **GloVe** (Stanford, 2014; uses global co-occurrence statistics).

## Contextual embeddings (transformers)
Classic embeddings give each word **one fixed vector**. Transformers use **contextual embeddings**: the vector changes with the context ("bank" as in money vs river bank).

## Common mistakes in answers
- Describing embeddings as a dictionary or index of words rather than vectors that capture meaning.
- Forgetting the difference between fixed and contextual embeddings.

## Likely exam questions
- What is an embedding and why do models need it?
- How does an embedding capture meaning?
- What is the difference between static (word2vec) and contextual (transformer) embeddings?
- Why are embeddings useful for search and RAG?
