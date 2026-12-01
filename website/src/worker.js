// AI Job Interview Simulator — website version (Cloudflare Worker + Google Gemini API).
//
// The Worker serves the page in ../public and one API route, POST /api/interview.
// The browser keeps the conversation and sends it back each time (no database, no accounts).
// The flow is fixed by the server:
//   0 answers -> ask question 1 (basic)
//   1 answer  -> ask question 2 (harder, different topic)
//   2 answers -> give feedback
// Questions and feedback are grounded in the course video summaries bundled in topics.js.
//
// Secrets / settings:
//   GEMINI_API_KEY  secret  (npx wrangler secret put GEMINI_API_KEY)
//   GEMINI_MODEL    var in wrangler.toml

import { TOPICS } from "./topics.js";

const MAX_ANSWER_CHARS = 3000;
const RATE_LIMIT_PER_MIN = 12;
const hits = new Map(); // ip -> [timestamps]; per isolate, good enough for a practice site

const json = (data, status = 200) =>
  new Response(JSON.stringify(data), { status, headers: { "Content-Type": "application/json" } });

function rateLimited(ip) {
  const now = Date.now();
  const list = (hits.get(ip) || []).filter((t) => now - t < 60_000);
  list.push(now);
  hits.set(ip, list);
  return list.length > RATE_LIMIT_PER_MIN;
}

// Pick a video first, then a topic within it, so the 13 Karpathy sections don't crowd out the
// IBM videos. Karpathy (a 3.5-hour lecture) counts as three videos.
const KARPATHY_WEIGHT = 3;
const pick = (arr) => arr[Math.floor(Math.random() * arr.length)];

function pickTopic(excludeIds) {
  const pool = TOPICS.filter((t) => !excludeIds.includes(t.id));
  const karpathy = pool.filter((t) => t.id.startsWith("K"));
  const videos = pool.filter((t) => !t.id.startsWith("K"));
  const groups = [...videos.map((t) => [t]), ...(karpathy.length ? Array(KARPATHY_WEIGHT).fill(karpathy) : [])];
  return pick(pick(groups));
}

const ROLE = `You are an interviewer at a company hiring for an entry-level business position involving AI.
You test whether the candidate understands AI concepts from a course. You are friendly but rigorous.
Base everything ONLY on the course source text you are given. Never invent facts that are not in it.`;

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function gemini(env, prompt, schema) {
  // Main model first, then fallbacks. Google returns 500/503 when a model is overloaded (temporary),
  // and 404 for a model name the key can't use; in both cases we move on to the next model.
  const models = [env.GEMINI_MODEL || "gemini-3.5-flash", ...String(env.GEMINI_FALLBACK_MODELS || "").split(",")]
    .map((m) => m.trim())
    .filter(Boolean);
  const body = JSON.stringify({
    systemInstruction: { parts: [{ text: ROLE }] },
    contents: [{ role: "user", parts: [{ text: prompt }] }],
    generationConfig: { temperature: 0.7, responseMimeType: "application/json", responseSchema: schema },
  });
  let res;
  let busy = false;
  let quota = false;
  outer: for (const model of models) {
    const url = `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`;
    for (const wait of [0, 1000]) {
      if (wait) await sleep(wait);
      const t0 = Date.now();
      try {
        res = await fetch(url, {
          method: "POST",
          headers: { "Content-Type": "application/json", "x-goog-api-key": env.GEMINI_API_KEY },
          body,
          signal: AbortSignal.timeout(20000), // an overloaded model can hang; give up and try the next
        });
      } catch {
        console.log(`Gemini ${model}: no answer within 20 s`);
        res = new Response(null, { status: 503 });
        busy = true;
        break; // next model
      }
      console.log(`Gemini ${model}: ${res.status} in ${Date.now() - t0} ms`);
      if (res.ok) break outer;
      if (res.status === 404) break; // model not available for this key: try the next one
      if (res.status === 429) { quota = true; break; } // free-tier quotas are per model: try the next one
      if (res.status !== 500 && res.status !== 503) break outer; // real error: stop
      busy = true;
    }
  }
  if (!res.ok && quota && !busy) throw new Error("QUOTA");
  if (!res.ok && (busy || quota || res.status === 404)) throw new Error("BUSY");
  if (!res.ok) throw new Error(`Gemini ${res.status}: ${(await res.text()).slice(0, 300)}`);
  const data = await res.json();
  const text = data?.candidates?.[0]?.content?.parts?.map((p) => p.text).join("") || "";
  return JSON.parse(text);
}

const QUESTION_SCHEMA = {
  type: "object",
  properties: { question: { type: "string" } },
  required: ["question"],
};

const FEEDBACK_SCHEMA = {
  type: "object",
  properties: {
    overall: { type: "string" },
    answers: {
      type: "array",
      items: {
        type: "object",
        properties: {
          verdict: { type: "string", enum: ["correct", "partly correct", "incorrect", "not answered"] },
          comment: { type: "string" },
        },
        required: ["verdict", "comment"],
      },
    },
    strengths: { type: "array", items: { type: "string" } },
    gaps: { type: "array", items: { type: "string" } },
    incorrect: { type: "array", items: { type: "string" } },
    review: { type: "array", items: { type: "string" } },
  },
  required: ["overall", "answers", "strengths", "gaps", "incorrect", "review"],
};

function sourceBlock(t) {
  return `### Course source: "${t.title}" (${t.url})\nStructured summary of the video (the answer key):\n${t.source}`;
}

async function askQuestion(env, number, topic, previous) {
  const level =
    number === 1
      ? "BASIC: ask for a definition or a simple explanation of one core concept."
      : "HARDER: ask the candidate to explain how something works, compare two concepts, or apply the concept to a short business situation (e.g. accounting, invoices, customer service).";
  const prompt = `${sourceBlock(topic)}

Write interview question ${number} of 2 about this course source.
Difficulty: ${level}
Question ideas from the teacher (optional inspiration): ${topic.questionIdeas}
${previous ? `The first question was: "${previous}". Do not repeat it.` : ""}
Rules: one question, one or two sentences, spoken style, no multiple choice, answerable from the source text.
Return JSON {"question": "..."}.`;
  return (await gemini(env, prompt, QUESTION_SCHEMA)).question;
}

async function giveFeedback(env, turns, topics) {
  const qa = [0, 1]
    .map((i) => `Question ${i + 1}: ${turns[i * 2].text}\nCandidate's answer ${i + 1}: ${turns[i * 2 + 1].text}`)
    .join("\n\n");
  const prompt = `${topics.map(sourceBlock).join("\n\n")}

The interview is over. Here are the questions and the candidate's answers:

${qa}

Give feedback grounded ONLY in the course sources above.
- "overall": one or two sentences.
- "answers": one entry per question, in order: a verdict and a short comment saying what was right and what was missing.
- "strengths": what the candidate explained well (refer to their words). Empty list if nothing.
- "gaps": important points from the sources that a good answer needed but the candidate did not mention.
- "incorrect": each wrong statement, quoting the candidate, then the correction from the source. Empty list if none. Do not mark something wrong just because it is not in the source; then say it is not covered by the course.
- "review": 1-3 concrete things to review, each naming the video title and what to look for.
Be honest and specific; do not inflate. Answers like "I don't know" are "not answered".`;
  return gemini(env, prompt, FEEDBACK_SCHEMA);
}

async function handleInterview(request, env) {
  if (!env.GEMINI_API_KEY) return json({ error: "The server has no API key configured." }, 500);
  const ip = request.headers.get("CF-Connecting-IP") || "local";
  if (rateLimited(ip)) return json({ error: "Too many requests. Please wait a minute." }, 429);

  let body;
  try {
    body = await request.json();
  } catch {
    return json({ error: "Invalid request." }, 400);
  }
  const turns = Array.isArray(body.turns) ? body.turns : [];
  const topicIds = Array.isArray(body.topicIds) ? body.topicIds.map(String) : [];

  // Validate the conversation shape: interviewer, candidate, interviewer, candidate.
  if (turns.length > 4 || turns.length % 2 !== 0) return json({ error: "Invalid conversation." }, 400);
  for (let i = 0; i < turns.length; i++) {
    const t = turns[i];
    const expected = i % 2 === 0 ? "interviewer" : "candidate";
    if (!t || t.role !== expected || typeof t.text !== "string") return json({ error: "Invalid conversation." }, 400);
    if (t.text.length > MAX_ANSWER_CHARS) return json({ error: "Answer is too long (max 3,000 characters)." }, 400);
    if (expected === "candidate" && !t.text.trim()) t.text = "(no answer)";
  }
  const topics = topicIds.map((id) => TOPICS.find((t) => t.id === id));
  if (topics.length !== turns.length / 2 || topics.some((t) => !t)) return json({ error: "Invalid topics." }, 400);

  try {
    if (turns.length < 4) {
      const number = turns.length / 2 + 1;
      // Avoid two topics from the same (long) Karpathy video in one interview.
      const exclude = [...topicIds, ...(topicIds.some((id) => id.startsWith("K")) ? TOPICS.filter((t) => t.id.startsWith("K")).map((t) => t.id) : [])];
      const topic = pickTopic(exclude);
      const question = await askQuestion(env, number, topic, turns[0]?.text);
      return json({ type: "question", number, question, topicId: topic.id });
    }
    const feedback = await giveFeedback(env, turns, topics);
    return json({
      type: "feedback",
      feedback,
      sources: topics.map((t) => ({ title: t.title, url: t.url })),
    });
  } catch (e) {
    if (e.message === "QUOTA") return json({ error: "The free AI quota is used up for now. Please try again later." }, 503);
    if (e.message === "BUSY") return json({ error: "Google's AI model is overloaded right now. Please wait a moment and try again." }, 503);
    console.error(e);
    return json({ error: "The AI service did not respond correctly. Please try again." }, 502);
  }
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/api/interview") {
      if (request.method !== "POST") return json({ error: "Use POST." }, 405);
      return handleInterview(request, env);
    }
    return env.ASSETS.fetch(request);
  },
};
