# What is Explainable AI?

Source: IBM Technology — https://www.youtube.com/watch?v=jFHPEQi55Ko · Transcript: `../transcripts/22-what-is-explainable-ai.md`

## Core idea
Many AI models are a **black box**: not even the engineers who built them can fully explain why a specific result came out. **Explainable AI (XAI)** lets humans understand how a model reaches its results, and so **build trust** in them. It also helps **troubleshoot and improve** models.

## Example
A fraud detection model (neural network with hidden layers) flags a $100 coffee-shop purchase as potentially fraudulent. Without explanation, nobody — not the customer, not the developer — can judge whether to trust that decision.

## Three main methods
| Method | Addresses | What it means |
|---|---|---|
| **Prediction accuracy** | Technology | Run simulations and compare XAI output to the training data. Popular technique: **LIME** (Local Interpretable Model-agnostic Explanations), which explains classifier predictions. |
| **Traceability** | Technology | Narrow the scope of rules and features so decisions can be traced. Technique: **DeepLIFT** (Deep Learning Important FeaTures), comparing each neuron's activation to a reference neuron. |
| **Decision understanding** | Human needs | Educate and inform teams to overcome **distrust**; e.g. a **dashboard** showing the main factors behind a fraud flag (amount, location…), how much each mattered, and the **minimum change** that would flip the decision. |

## Beyond trust: monitoring
XAI tracks deployment status, **fairness, quality and drift**. **Model drift** = performance degrading over time because **production data differs from training data**. XAI can raise alerts when models deviate (e.g. many **false-positive fraud alerts**).

## Use cases
- **Financial services:** fraud detection, transaction decisions.
- **Healthcare:** faster diagnostics and image processing, streamlined drug approval.
- **Criminal justice:** DNA analysis, prison population analysis, crime forecasting.

## Why it matters
Developers can check the system works as expected, organisations can **meet regulatory standards**, and a person affected by a decision can **challenge the outcome**.

## Link to other topics
Business rules are explainable by design — the rule that fired is the explanation (`06`); deep learning is hard to explain because of its many layers (`02`).

## Common mistakes in answers
- Saying explainability only matters for "trust" — it also supports regulation, the right to challenge decisions, and detecting drift.

## Likely exam questions
- What is explainable AI and why is it needed?
- What are the three main methods of XAI?
- What is model drift and how can XAI help detect it?
- Why does explainability matter when AI flags fraud or rejects a loan?
