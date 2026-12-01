"""Download the English transcripts of the course videos into knowledge/transcripts/.

Usage:  python tools/fetch_transcripts.py
Needs:  pip install youtube-transcript-api
"""
import pathlib
import re
import textwrap

from youtube_transcript_api import YouTubeTranscriptApi

VIDEOS = [
    ("00", "Karpathy - Deep Dive into LLMs like ChatGPT", "7xTGNNLPyMI"),
    ("01", "How Large Language Models Work", "5sLYAQS9sWQ"),
    ("02", "AI, Machine Learning, Deep Learning and Generative AI Explained", "qYNweeDHiyU"),
    ("03", "What are Transformers", "ZXiruGOCn9s"),
    ("04", "What is a Context Window", "-QVoIxEpFkM"),
    ("05", "Why Large Language Models Hallucinate", "cfqtFvWOfg0"),
    ("06", "AI Agents vs Business Rules - Probabilistic vs Deterministic", "i1ZmNUbRGD4"),
    ("07", "What are Word Embeddings", "wgfSDrqYMJ4"),
    ("08", "What is a Vector Database", "t9IDoenf-lo"),
    ("09", "What is Retrieval-Augmented Generation (RAG)", "T-D1OfcDW1M"),
    ("10", "Context Engineering vs Prompt Engineering", "vD0E3EUb8-8"),
    ("11", "What is Tool Calling", "h8gMhXYAv1k"),
    ("12", "MCP vs API", "7j1t3UZA1TY"),
    ("13", "What are AI Agents", "F8NKVhkZZWI"),
    ("14", "Building AI Agents for Real-World Problems and Workflows", "4Vg2aVtrX8k"),
    ("15", "What AI Agent Skills Are and How They Work", "Lg-meK5IU8Q"),
    ("16", "The Four Types of Memory Every AI Agent Needs", "BacJ6sEhqMo"),
    ("17", "What Are Large Reasoning Models", "enLbj0igyx4"),
    ("18", "What Is an AI Stack", "RRKwmeyIc24"),
    ("19", "What Is a Prompt Injection Attack", "jrHRe9lSqqA"),
    ("20", "What are Large Language Model Benchmarks", "kDY4TodQwbg"),
    ("21", "LLM as a Judge", "trfUBIDeI1Y"),
    ("22", "What is Explainable AI", "jFHPEQi55Ko"),
    ("23", "What is Synthetic Data", "HIusawrGBN4"),
    ("24", "Select the right AI use case for your business", "C1ecR-sIE1A"),
    # Anthropic Academy "AI Capabilities and Limitations" (YouTube playlist PLB69BOmBztIs0bGPJ7rCxv3a1zoNbaj-3)
    ("A1", "Anthropic - Intro to AI Capabilities and Limitations", "Mx9NLabVtg0"),
    ("A2", "Anthropic - What We Mean by AI", "hHloEgJCuzA"),
    ("A3", "Anthropic - How AI Gets Its Character", "3mIAM3ACpzg"),
    ("A4", "Anthropic - Next Token Prediction", "3m_Fd5WgMQI"),
    ("A5", "Anthropic - Knowledge", "IXTwysBoYDE"),
    ("A6", "Anthropic - Working Memory", "i5MB0wrXtSo"),
    ("A7", "Anthropic - Steerability", "xPrUjVOLv68"),
    ("A8", "Anthropic - When Properties Collide", "b_wzPh4FQa4"),
    ("A9", "Anthropic - Next Steps", "HCZCY7azCo4"),
]

OUT = pathlib.Path(__file__).resolve().parent.parent / "knowledge" / "transcripts"


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:60]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    api = YouTubeTranscriptApi()
    for num, title, vid in VIDEOS:
        path = OUT / f"{num}-{slug(title)}.md"
        if path.exists():
            print("skip", path.name)
            continue
        try:
            fetched = api.fetch(vid, languages=["en", "en-US", "en-GB"])
        except Exception as e:  # noqa: BLE001
            print("FAILED", num, title, type(e).__name__)
            continue
        text = " ".join(s.text.replace("\n", " ") for s in fetched)
        text = re.sub(r"\s+", " ", text).strip()
        body = textwrap.fill(text, width=100)
        path.write_text(
            f"# {title}\n\nSource: https://www.youtube.com/watch?v={vid}\n\n{body}\n",
            encoding="utf-8",
        )
        print("ok", path.name, len(text.split()), "words")


if __name__ == "__main__":
    main()
