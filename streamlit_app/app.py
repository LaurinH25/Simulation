"""AI Job Interview Simulator — website version (Streamlit + Google Gemini API).

Flow (fixed by the app, not by the model):
    Start -> question 1 (basic) -> wait for answer -> question 2 (harder, other topic)
          -> wait for answer -> feedback
Questions and feedback are grounded in the course video summaries in ../knowledge/summaries/.

Run locally:   streamlit run streamlit_app/app.py
API key:       Streamlit secret GEMINI_API_KEY (on Streamlit Cloud: App settings -> Secrets),
               or the environment variable GEMINI_API_KEY,
               or, for local testing only, the line GEMINI_API_KEY=... in website/.dev.vars.
"""
import json
import os
import pathlib
import random
import re
import time
from datetime import datetime

import requests
import streamlit as st

ROOT = pathlib.Path(__file__).resolve().parent.parent
SUMMARIES = ROOT / "knowledge" / "summaries"

MAIN_MODEL = "gemini-3.5-flash"
# Tried in order when a model is overloaded (503), rate-limited (429) or not available (404).
FALLBACK_MODELS = ["gemini-3.8-flash", "gemini-3.5-flash-lite", "gemini-3.8-flash-lite",
                   "gemini-flash-latest", "gemini-flash-lite-latest"]
TIMEOUT_S = 20
MAX_ANSWER_CHARS = 3000
KARPATHY_WEIGHT = 3  # the 3.5-hour Karpathy lecture counts as three videos when picking topics

ROLE = (
    "You are an interviewer at a company hiring for an entry-level business position involving AI. "
    "You test whether the candidate understands AI concepts from a course. You are friendly but rigorous. "
    "Base everything ONLY on the course source text you are given. Never invent facts that are not in it."
)


# ---------------------------------------------------------------- knowledge base

def _sections(md):
    parts = re.split(r"^## ", md, flags=re.M)
    out = {}
    for part in parts[1:]:
        heading, _, body = part.partition("\n")
        out[heading.strip()] = body.strip()
    return out


def load_topics():
    # Part of the cache key, so new or edited summaries show up without restarting the app.
    return _load_topics(tuple((p.name, p.stat().st_mtime_ns) for p in sorted(SUMMARIES.glob("*.md"))))


@st.cache_data(max_entries=1)
def _load_topics(version):
    """One topic per video summary; the Karpathy summary is split into one topic per section."""
    topics = []
    for path in sorted(SUMMARIES.glob("*.md")):
        md = path.read_text(encoding="utf-8")
        title = md.splitlines()[0].lstrip("# ").strip()
        url = re.search(r"https://www\.youtube\.com/watch\?v=[\w-]+", md).group(0)
        secs = _sections(md)
        questions = secs.get("Likely exam questions", "")
        if path.name.startswith("00-"):
            overview = secs.get("Overview", "")
            skip = ("Overview", "Likely exam questions", "Outlook")
            for i, (heading, body) in enumerate((h, b) for h, b in secs.items() if h not in skip):
                topics.append({"id": f"K{i + 1}", "title": f"Karpathy: Deep Dive into LLMs — {heading}",
                               "url": url, "ideas": questions,
                               "source": f"Overview: {overview}\n\n## {heading}\n{body}"})
        else:
            topics.append({"id": path.name[:2], "title": title, "url": url, "ideas": questions,
                           "source": md.split("\n", 3)[3].strip()})
    return topics


def pick_topic(exclude_ids):
    pool = [t for t in load_topics() if t["id"] not in exclude_ids]
    # Avoid two sections of the same Karpathy lecture in one interview.
    if any(i.startswith("K") for i in exclude_ids):
        pool = [t for t in pool if not t["id"].startswith("K")]
    karpathy = [t for t in pool if t["id"].startswith("K")]
    groups = [[t] for t in pool if not t["id"].startswith("K")]
    if karpathy:
        groups += [karpathy] * KARPATHY_WEIGHT
    return random.choice(random.choice(groups))


def topic_by_id(topic_id):
    return next(t for t in load_topics() if t["id"] == topic_id)


def source_block(t):
    return f'### Course source: "{t["title"]}" ({t["url"]})\nStructured summary of the video (the answer key):\n{t["source"]}'


# ---------------------------------------------------------------- Gemini

def api_key():
    try:
        if "GEMINI_API_KEY" in st.secrets:
            return st.secrets["GEMINI_API_KEY"]
    except Exception:  # no secrets file at all
        pass
    if os.environ.get("GEMINI_API_KEY"):
        return os.environ["GEMINI_API_KEY"]
    dev_vars = ROOT / "website" / ".dev.vars"  # local testing only; gitignored
    if dev_vars.exists():
        m = re.search(r"^GEMINI_API_KEY=(\S+)", dev_vars.read_text(encoding="utf-8"), flags=re.M)
        if m:
            return m.group(1)
    return None


class AIError(Exception):
    pass


def gemini(prompt, schema):
    key = api_key()
    if not key:
        raise AIError("No Gemini API key is configured for this app.")
    body = {
        "systemInstruction": {"parts": [{"text": ROLE}]},
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0.7, "responseMimeType": "application/json",
                             "responseSchema": schema},
    }
    busy = quota = False
    for model in [MAIN_MODEL] + FALLBACK_MODELS:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
        for wait in (0, 1):
            time.sleep(wait)
            try:
                res = requests.post(url, json=body, timeout=TIMEOUT_S,
                                    headers={"x-goog-api-key": key})
            except requests.RequestException:
                busy = True
                break  # timed out or connection problem: next model
            if res.ok:
                data = res.json()
                text = "".join(p.get("text", "") for p in data["candidates"][0]["content"]["parts"])
                return json.loads(text)
            if res.status_code == 404:
                break  # model not available for this key
            if res.status_code == 429:
                quota = True
                break  # free-tier quotas are per model
            if res.status_code in (500, 503):
                busy = True
                continue
            raise AIError(f"The AI service returned an error ({res.status_code}).")
    if quota and not busy:
        raise AIError("The free AI quota is used up for now. Please try again later.")
    raise AIError("Google's AI models are overloaded right now. Please wait a moment and try again.")


QUESTION_SCHEMA = {"type": "object", "properties": {"question": {"type": "string"}}, "required": ["question"]}

FEEDBACK_SCHEMA = {
    "type": "object",
    "properties": {
        "overall": {"type": "string"},
        "answers": {"type": "array", "items": {
            "type": "object",
            "properties": {
                "verdict": {"type": "string", "enum": ["correct", "partly correct", "incorrect", "not answered"]},
                "comment": {"type": "string"},
            },
            "required": ["verdict", "comment"]}},
        "strengths": {"type": "array", "items": {"type": "string"}},
        "gaps": {"type": "array", "items": {"type": "string"}},
        "incorrect": {"type": "array", "items": {"type": "string"}},
        "review": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["overall", "answers", "strengths", "gaps", "incorrect", "review"],
}


def ask_question(number, topic, previous=None):
    level = ("BASIC: ask for a definition or a simple explanation of one core concept." if number == 1 else
             "HARDER: ask the candidate to explain how something works, compare two concepts, or apply the "
             "concept to a short business situation (e.g. accounting, invoices, customer service).")
    prompt = f"""{source_block(topic)}

Write interview question {number} of 2 about this course source.
Difficulty: {level}
Question ideas from the teacher (optional inspiration): {topic["ideas"]}
{f'The first question was: "{previous}". Do not repeat it.' if previous else ""}
Rules: one question, one or two sentences, spoken style, no multiple choice, answerable from the source text.
Return JSON {{"question": "..."}}."""
    return gemini(prompt, QUESTION_SCHEMA)["question"]


def give_feedback(turns, topics):
    qa = "\n\n".join(f"Question {i + 1}: {turns[i * 2]['text']}\nCandidate's answer {i + 1}: {turns[i * 2 + 1]['text']}"
                     for i in range(2))
    prompt = f"""{chr(10).join(source_block(t) for t in topics)}

The interview is over. Here are the questions and the candidate's answers:

{qa}

Give feedback grounded ONLY in the course sources above.
- "overall": one or two sentences.
- "answers": one entry per question, in order: a verdict and a short comment saying what was right and what was missing.
- "strengths": what the candidate explained well (refer to their words). Empty list if nothing.
- "gaps": important points from the sources that a good answer needed but the candidate did not mention.
- "incorrect": each wrong statement, quoting the candidate, then the correction from the source. Empty list if none. Do not mark something wrong just because it is not in the source; then say it is not covered by the course.
- "review": 1-3 concrete things to review, each naming the video title and what to look for.
Be honest and specific; do not inflate. Answers like "I don't know" are "not answered"."""
    return gemini(prompt, FEEDBACK_SCHEMA)


# ---------------------------------------------------------------- transcript

def transcript_markdown(s):
    f = s["feedback"]
    lines = [f"# Interview transcript — {s['started_at']}", "",
             "Simulator: website version (Streamlit + Google Gemini via API)", ""]
    for t in s["turns"]:
        lines += [f"**{'Interviewer' if t['role'] == 'interviewer' else 'Candidate'}:** {t['text']}", ""]
    lines += ["## Feedback", "", f["overall"], "", "### Your answers"]
    lines += [f"- Question {i + 1}: **{a['verdict']}** — {a['comment']}" for i, a in enumerate(f["answers"])]
    lines.append("")
    for title, items in (("Strengths", f["strengths"]), ("Knowledge gaps", f["gaps"]),
                         ("Incorrect answers", f["incorrect"]), ("What to review", f["review"])):
        lines.append(f"### {title}")
        lines += [f"- {x}" for x in (items or ["None."])]
        lines.append("")
    lines.append("### Course sources used")
    lines += [f"- {topic_by_id(i)['title']} ({topic_by_id(i)['url']})" for i in s["topic_ids"]]
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------- UI

st.set_page_config(page_title="AI Interview Simulator", page_icon="🎙️", layout="centered")
st.title("AI Job Interview Simulator")
st.caption("Practice interview for an entry-level business role involving AI. "
           "Two questions, the second one harder, then feedback based on the course videos.")

s = st.session_state
s.setdefault("turns", [])        # [{"role": "interviewer"|"candidate", "text": ...}]
s.setdefault("topic_ids", [])
s.setdefault("feedback", None)
s.setdefault("started_at", None)
s.setdefault("error", None)


def reset():
    s.turns, s.topic_ids, s.feedback, s.started_at, s.error = [], [], None, None, None


def next_question():
    number = len(s.turns) // 2 + 1
    topic = pick_topic(s.topic_ids)
    question = ask_question(number, topic, s.turns[0]["text"] if s.turns else None)
    s.turns.append({"role": "interviewer", "text": question, "label": f"Question {number} of 2"})
    s.topic_ids.append(topic["id"])


# Chat history
for t in s.turns:
    with st.chat_message("assistant" if t["role"] == "interviewer" else "user"):
        if t["role"] == "interviewer":
            st.markdown(f"**{t['label']}**")
        st.write(t["text"])

if s.error:
    st.error(s.error)

if not s.turns:
    st.write("The interviewer asks one question and waits for your answer, then asks a second question "
             "and waits again. Feedback comes only at the end.")
    if st.button("Start interview", type="primary"):
        reset()
        s.started_at = datetime.now().strftime("%Y-%m-%d %H:%M")
        with st.spinner("The interviewer is thinking…"):
            try:
                next_question()
            except AIError as e:
                s.error = str(e)
        st.rerun()

elif s.feedback is None and s.turns[-1]["role"] == "interviewer":
    answer = st.chat_input("Type your answer and press Enter", max_chars=MAX_ANSWER_CHARS)
    if answer and answer.strip():
        s.error = None
        s.turns.append({"role": "candidate", "text": answer.strip()})
        with st.chat_message("user"):
            st.write(answer.strip())
        spinner = ("Preparing your feedback… (this can take up to a minute)" if len(s.turns) == 4
                   else "The interviewer is thinking…")
        with st.spinner(spinner):
            try:
                if len(s.turns) < 4:
                    next_question()
                else:
                    s.feedback = give_feedback(s.turns, [topic_by_id(i) for i in s.topic_ids])
            except AIError as e:
                s.turns.pop()  # let the candidate send the answer again
                s.error = f"{e} Your answer was not lost — please send it again:\n\n{answer.strip()}"
        st.rerun()

elif s.feedback is None and len(s.turns) == 4:
    # The feedback request failed earlier; offer a retry.
    if st.button("Get feedback", type="primary"):
        with st.spinner("Preparing your feedback…"):
            try:
                s.feedback = give_feedback(s.turns, [topic_by_id(i) for i in s.topic_ids])
                s.error = None
            except AIError as e:
                s.error = str(e)
        st.rerun()

if s.feedback:
    f = s.feedback
    with st.chat_message("assistant"):
        st.markdown("### Feedback")
        st.write(f["overall"])
        icon = {"correct": "✅", "partly correct": "🟡", "incorrect": "❌", "not answered": "⏭"}
        st.markdown("**Your answers**")
        for i, a in enumerate(f["answers"]):
            st.markdown(f"- {icon.get(a['verdict'], '')} **Question {i + 1}: {a['verdict']}** — {a['comment']}")
        for title, items in (("Strengths", f["strengths"]), ("Knowledge gaps", f["gaps"]),
                             ("Incorrect answers", f["incorrect"]), ("What to review", f["review"])):
            st.markdown(f"**{title}**")
            st.markdown("\n".join(f"- {x}" for x in items) if items else "None.")
        st.markdown("**Course sources used**")
        st.markdown("\n".join(f"- [{topic_by_id(i)['title']}]({topic_by_id(i)['url']})" for i in s.topic_ids))

    c1, c2 = st.columns(2)
    c1.download_button("Download transcript", transcript_markdown(s), type="primary",
                       file_name=f"interview-transcript-{s.started_at.replace(' ', '_').replace(':', '')}.md",
                       mime="text/markdown")
    if c2.button("New interview"):
        reset()
        st.rerun()

st.divider()
st.caption("Questions and feedback are generated by Google Gemini from summaries of the course videos "
           "(Karpathy, IBM Technology, Anthropic Academy). Your answers are sent to Google's Gemini API; "
           "don't enter personal data. AI feedback can be wrong — check it against the videos.")
