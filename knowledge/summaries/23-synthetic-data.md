# What is Synthetic Data?

Source: IBM Technology — https://www.youtube.com/watch?v=HIusawrGBN4 · Transcript: `../transcripts/23-what-is-synthetic-data.md`

## Core idea
Synthetic data is information that is **artificially generated** rather than produced by real-world events. It is computer-generated, derived from existing datasets or from algorithms and models, to **replicate the properties and characteristics of real data**.

## Why use it
Real data is often **hard to get** or **sensitive/confidential** — e.g. **financial records** and **medical histories**.

## Advantages
- **Cheap and easy** to produce.
- **Perfectly labeled** — exactly defined as needed (real data rarely is).

## Uses and benefits
- Training **data-hungry AI/ML models** on plentiful, well-labeled data, then transferring the result to real-world data. (Gartner, as quoted: by 2025, 70% less real data needed.)
- **Fraud detection** algorithms can probe trained models for security flaws.
- **Autonomous vehicles** can test-drive on road layouts that don't exist.
- Can be generated to **minimise bias** found in real-world data, making models fairer, more accurate and more trustworthy.

## Challenges
Synthetic data **can't account for all real-world factors** and **can't replicate unexpected events**. Example: synthetic forecasts of Premier League winners would not have included **Leicester City**, who won in 2015–16 against 5,000-to-1 odds. "Real life is often stranger than fiction."

## How it's generated
1. Define the type of data needed, identify the data sources, generate according to specifications.
2. **Simplest:** manipulate existing datasets (add **noise**, **transform** data) to create new examples.
3. **Advanced:** **generative adversarial networks (GANs)** that learn from existing data; **synthetic data generators** using mathematical/statistical methods to follow specific distributions.

## Common mistakes in answers
- Saying synthetic data is "fake data with no value", or that it fully replaces real data.
- Forgetting the main risk: missing rare or unexpected real-world events.

## Likely exam questions
- What is synthetic data and why would a company use it?
- Why is synthetic data useful in finance or healthcare?
- What is the main risk of training a model on synthetic data?
- How is synthetic data generated?
