# What is a Vector Database?

Source: IBM Technology — https://www.youtube.com/watch?v=t9IDoenf-lo · Transcript: `../transcripts/08-what-is-a-vector-database.md`

## Core idea
A vector database stores data — text, images, audio — as **vectors (embeddings)** so that AI applications can quickly find **similar items by meaning**. It is the newest step after SQL, NoSQL and graph databases.

## Database history (as told in the video)
- **SQL:** structured data in tables.
- **NoSQL:** unstructured data as documents (real-time web apps, big data).
- **Graph:** data in nodes with relationships.
- **Vector:** numeric representations for AI applications.

## Key concepts
- **Vector:** an array of numbers representing a complex object (image, text, document).
- **Embedding:** many vectors stored in a multi-dimensional format, which can be grouped and compared.

## Use cases
- **Natural language processing / chatbots:** understanding semantics (e.g. that "car" is related to "engine").
- **Image, video and voice recognition:** turning images or sound waves into numbers so they can be compared.
- **Similarity search and recommendation engines:** finding what is related to what you searched for.

## Benefits over storing vectors in other databases
1. **Flexibility:** insert any type of unstructured data (documents, images, text, speech) without heavy preparation.
2. **Scalability:** millions or billions of vectors for comparison.
3. **Speed and performance:** vectors are **indexed**, so queries run with low latency.

The presenter recommends a **polyglot** architecture: use several database types side by side instead of only one.

## Link to other topics
Vector databases are the retrieval store in **RAG**: documents are embedded and stored, and the most similar ones are retrieved for a question (see `07` and `09`).

## Common mistakes in answers
- Saying a vector database searches by exact keywords — it searches by **similarity of meaning**.

## Likely exam questions
- What is a vector database and how does it differ from a SQL database?
- What are vectors and embeddings?
- Why do AI applications such as RAG chatbots use vector databases?
