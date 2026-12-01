# AI Job Interview Simulator

Practice interviews for an entry-level business position involving AI, built in two versions:

1. **Project version** (this repository): a local interview simulator driven by `AGENTS.md` and a
   `SKILL.md`, using summaries and transcripts of the course videos as its knowledge base.
2. **Website version** (`streamlit_app/`): a simple Streamlit web app connected to Google Gemini
   through an API. (An alternative Cloudflare Worker version is in `website/`.)

## 1. Project version

Open this folder in an AI coding agent that reads `AGENTS.md` (e.g. Claude Code, Codex, Cursor),
start a new chat and type:

> start an interview

The agent then runs the skill in `.claude/skills/interview-simulator/SKILL.md`:

- about five minutes, **six questions, one at a time**, from basic definitions to business cases
  and trade-offs;
- no hints or feedback during the interview;
- at the end, feedback on **strengths, knowledge gaps and incorrect answers**, each correction
  citing the transcript it comes from, plus **what to review**;
- the full transcript is saved in `interviews/`.

| File | Purpose |
|------|---------|
| `AGENTS.md` | Interviewer role; says that "start an interview" launches the skill |
| `CLAUDE.md` | Imports `AGENTS.md` for Claude Code |
| `.claude/skills/interview-simulator/SKILL.md` | The interview procedure, question ladder, feedback format, transcript saving |
| `knowledge/INDEX.md` | Topic map: which summary covers which concept, and which question levels it supports |
| `knowledge/summaries/` | Structured summary of each course video: core idea, key concepts, business relevance, common mistakes, likely exam questions — the interview's answer key |
| `knowledge/transcripts/` | Full transcripts of Karpathy's "Deep Dive into LLMs" and the 24 IBM Technology videos, to check details |
| `knowledge/anthropic-academy/` | Anthropic Academy "AI Capabilities and Limitations" course |
| `interviews/` | Saved interview transcripts |
| `tools/fetch_transcripts.py` | Downloads the transcripts (`pip install youtube-transcript-api`) |
| `tools/build_topics.py` | Copies the summaries into the website (`website/src/topics.js`) |

## 2. Website version (Streamlit)

`streamlit_app/app.py` is a Streamlit app connected to the Google Gemini API. The flow is fixed by
the app, not by the model: question 1 (basic) → wait for the answer → question 2 (harder, different
topic) → wait for the answer → feedback (verdict per answer, strengths, knowledge gaps, incorrect
answers, what to review). Each question is generated from a randomly chosen course video, and the
summary of that video (from `knowledge/summaries/`) is sent to Gemini with the question and the
feedback request, so the feedback is grounded in the course material. "Download transcript" saves
the interview as Markdown.

If a Gemini model is overloaded (503), rate-limited (429) or not available (404), the app tries the
next model in its fallback list, with a 20-second limit per try.

### Run locally

```
pip install -r streamlit_app/requirements.txt
streamlit run streamlit_app/app.py
```

The app reads the key from the Streamlit secret `GEMINI_API_KEY` (locally:
`.streamlit/secrets.toml`, which is gitignored), the environment variable `GEMINI_API_KEY`, or
`website/.dev.vars`.

### Deploy on Streamlit Community Cloud

1. share.streamlit.io → sign in with GitHub → **Create app** → this repository, branch `main`,
   main file path `streamlit_app/app.py`.
2. **Advanced settings → Secrets:** `GEMINI_API_KEY = "<your key>"`.
3. Deploy. The key stays in Streamlit's secret store and never reaches the browser or this repository.

## Alternative website version (Cloudflare Worker)

`website/` contains the same simulator as a Cloudflare Worker that serves one page
(`public/index.html`) and one API route (`src/worker.js`), with the Gemini key as a Cloudflare secret.

### Run locally

```
cd website
npm install
# create website/.dev.vars with one line:  GEMINI_API_KEY=<your key>
npx wrangler dev
```

### Deploy

```
cd website
npx wrangler login
npx wrangler secret put GEMINI_API_KEY
npx wrangler deploy
```

After changing a file in `knowledge/summaries/`, run `python tools/build_topics.py` and deploy again.
