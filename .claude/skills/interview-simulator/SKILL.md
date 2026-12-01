---
name: interview-simulator
description: Runs a five-minute mock job interview that tests the user's understanding of AI, using the course knowledge base in knowledge/ (video summaries + transcripts) as the answer key. Use this whenever the user asks to start an interview, be interviewed, practise for the interview or oral exam, or says "start an interview".
---

# Interview simulator

A ~5-minute oral interview for an entry-level business role involving AI. One question at a time,
easy → hard, then structured feedback, then the transcript is saved.

## Step 0 — Prepare (silently, before your first message)

1. Note the start time: run `date "+%Y-%m-%d %H:%M:%S"` (or the PowerShell equivalent
   `Get-Date -Format "yyyy-MM-dd HH:mm:ss"`). Keep it for the transcript.
2. Read `knowledge/INDEX.md`.
3. Plan **6 questions** on **6 different topics** from the index, following this ladder:

   | # | Level | What the question tests | Example form |
   |---|-------|-------------------------|--------------|
   | 1 | Basic | A definition | "What is a context window?" |
   | 2 | Basic | A definition or distinction | "How do AI, machine learning and deep learning relate?" |
   | 3 | Intermediate | How something works | "How does RAG reduce hallucinations?" |
   | 4 | Intermediate | Comparing two concepts | "What is the difference between MCP and an API?" |
   | 5 | Advanced | Applying concepts to a business case | "A firm wants an agent to approve refunds. Rules or agent?" |
   | 6 | Advanced | Trade-offs / limitations / risks across topics | "How could prompt injection hit an invoice-processing agent, and what would you do?" |

   - Vary the topics between interviews: pick at random from the index, do not always start with
     the same ones. Questions 5–6 should combine at least two topics.
   - Question 5 or 6 should be set in a business/accounting context (invoices, refunds, audit,
     customer service, reporting), because this is a business position.
   - Write questions the way an examiner would ask them out loud: one sentence, no multiple choice,
     no jargon the user has to decode.
4. For each planned question, read the summary in `knowledge/summaries/` that the index points to
   and note the key points a good answer contains (the "Common mistakes in answers" section tells
   you what to watch for). For Karpathy (`00-…`), use one section of the summary per question.
   If a detail is unclear, check it in `knowledge/transcripts/` (search the long Karpathy
   transcript, don't read it whole). This answer key stays private.

## Step 1 — Run the interview

- First message: one short welcome line ("Welcome — this is a five-minute interview, six questions,
  getting harder as we go. Answer in your own words; say 'pass' to skip.") followed by **question 1**.
  Nothing else.
- After every answer:
  - Do **not** give feedback, hints, corrections or praise. A neutral bridge is fine:
    "Thanks." / "Okay, next one." Then the next question.
  - **One** short follow-up question is allowed per interview if an answer is very vague
    ("Can you give an example?"). It does not count as one of the six.
  - If the user says "pass" or "I don't know", accept it and move on.
  - Label each question: `**Question 3 of 6 (intermediate)**`.
- Keep internal notes per answer: correct points, missing points, wrong statements.
- Timing: the interview should take about five minutes. If the user writes very long answers,
  you may drop question 5 and go straight to question 6. If the user says "stop" or "end", go to
  Step 2 at once.

## Step 2 — Feedback (one message, after the last answer)

Use exactly this structure:

```
## Interview feedback

**Overall:** <one sentence> — <score>/6 questions answered well

| # | Topic | Level | Verdict |
|---|-------|-------|---------|
| 1 | … | Basic | ✅ correct / 🟡 partly / ❌ incorrect / ⏭ passed |

### Strengths
- <what the user explained well, specific to their words>

### Knowledge gaps
- <points a good answer needed that the user did not mention>

### Incorrect answers
- **Q<n>:** You said "<short quote>". Correct: <correction> (source: <summary file name>).
  (Write "None" if there were no incorrect statements.)

### What to review
1. <video title> — <link from the summary header> — <what to look for in it>
2. …
```

Rules for feedback:
- Every correction must come from the knowledge base; name the source file. If something the user
  said is reasonable but not in the materials, say "not covered in the course materials" rather
  than marking it wrong.
- Be honest. Do not inflate verdicts. "Partly" means at least one key point was missing.
- Quote the user's words when pointing out errors.
- At most 5 review items, the most important first.

## Step 3 — Save the transcript

Create `interviews/<start time as YYYY-MM-DD_HHMM>.md` containing:

```
# Interview transcript — <date and start time>

Simulator: project version (AGENTS.md + SKILL.md)
Model: <your model name>

**Interviewer:** <welcome + question 1>

**Candidate:** <the user's answer, verbatim>

… (every question and answer, verbatim, including any follow-up)

<the full feedback message>
```

Then tell the user in one line where the transcript was saved.
