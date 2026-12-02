"""Built-in GD Preparation & AI Practice module for 360 Connect."""

from __future__ import annotations

import base64
import html
import json
import math
import os
import random
import re
import time
import uuid
from datetime import datetime
from typing import Callable

import requests
import streamlit as st
import streamlit.components.v1 as components

CATEGORIES = [
    {
        "id": "AI Generated",
        "title": "AI Generated",
        "description": "Fresh, tailored topic generated uniquely by Gemini for your profile.",
        "badge": "Smart & Fresh",
        "accent": "#06b6d4",
        "bg": "linear-gradient(135deg, rgba(99,102,241,0.10), rgba(6,182,212,0.10))",
    },
    {
        "id": "Field Based",
        "title": "Field Based",
        "description": "Topic specialized for your specific engineering or business branch.",
        "badge": "Domain Specific",
        "accent": "#4f46e5",
        "bg": "linear-gradient(135deg, rgba(59,130,246,0.10), rgba(99,102,241,0.10))",
    },
    {
        "id": "Company Based",
        "title": "Company Based",
        "description": "Topics frequently tested in tier-1 corporate & MNC recruitment.",
        "badge": "Placement Focus",
        "accent": "#8b5cf6",
        "bg": "linear-gradient(135deg, rgba(139,92,246,0.10), rgba(168,85,247,0.10))",
    },
    {
        "id": "Previously Asked",
        "title": "Previously Asked",
        "description": "Verified real GD topics from top IIMs, engineering, and tech interviews.",
        "badge": "Real Archives",
        "accent": "#10b981",
        "bg": "linear-gradient(135deg, rgba(16,185,129,0.10), rgba(20,184,166,0.10))",
    },
    {
        "id": "Current Affairs",
        "title": "Current Affairs",
        "description": "National and global developments in economy, policy, and geopolitics.",
        "badge": "Global Trends",
        "accent": "#f59e0b",
        "bg": "linear-gradient(135deg, rgba(245,158,11,0.10), rgba(249,115,22,0.10))",
    },
    {
        "id": "Abstract",
        "title": "Abstract",
        "description": "Lateral thinking, creative metaphors, and ambiguous leadership scenarios.",
        "badge": "Lateral Thinking",
        "accent": "#ec4899",
        "bg": "linear-gradient(135deg, rgba(236,72,153,0.10), rgba(244,63,94,0.10))",
    },
    {
        "id": "Random",
        "title": "Random",
        "description": "Surprise realistic group discussion to test your spontaneous reflexes.",
        "badge": "Simulate Surprise",
        "accent": "#7c3aed",
        "bg": "linear-gradient(135deg, rgba(168,85,247,0.10), rgba(99,102,241,0.10))",
    },
]

DIFFICULTIES = [
    {"id": "Easy", "label": "Easy", "desc": "Standard topics with familiar arguments"},
    {"id": "Medium", "label": "Medium", "desc": "Balanced debate with nuanced counterpoints"},
    {"id": "Hard", "label": "Hard", "desc": "Provocative topics with high analytical depth"},
]

DURATIONS = [
    {"minutes": 5, "label": "5 Mins", "tag": "Quick Sprint"},
    {"minutes": 8, "label": "8 Mins", "tag": "Standard GD"},
    {"minutes": 10, "label": "10 Mins", "tag": "In-Depth Round"},
    {"minutes": 15, "label": "15 Mins", "tag": "Executive Length"},
]

PARTICIPANTS = {
    "Student": {
        "name": "You (Candidate)",
        "role": "Placement Candidate",
        "badge": "Human",
        "gradient": "linear-gradient(135deg, #4f46e5, #0891b2)",
        "color_key": "student",
        "pitch": 1.0,
        "rate": 1.0,
    },
    "Rahul": {
        "name": "Rahul",
        "role": "The Practical Thinker",
        "badge": "Business & Strategy",
        "gradient": "linear-gradient(135deg, #2563eb, #4338ca)",
        "color_key": "rahul",
        "pitch": 1.0,
        "rate": 1.05,
    },
    "Priya": {
        "name": "Priya",
        "role": "The Sharp Questioner",
        "badge": "Critical & Ethical",
        "gradient": "linear-gradient(135deg, #ec4899, #be123c)",
        "color_key": "priya",
        "pitch": 1.15,
        "rate": 1.02,
    },
    "Arjun": {
        "name": "Arjun",
        "role": "The Facts Guy",
        "badge": "Data & Systems",
        "gradient": "linear-gradient(135deg, #10b981, #0f766e)",
        "color_key": "arjun",
        "pitch": 0.92,
        "rate": 0.98,
    },
}

TOPIC_POOL = [
    {
        "title": "Will Generative AI create more high-value jobs than the roles it automates?",
        "category": "Field Based",
        "description": "Discussing the net economic and workforce impacts of generative AI on engineering and white-collar careers.",
        "background_context": "With rapid adoption of AI coding assistants and automation, companies are rethinking staffing models and hiring bars.",
        "think_about_it": {
            "advantages": [
                "Boosts human developer productivity",
                "Birth of new engineering disciplines (AI safety, workflow architects)",
            ],
            "disadvantages": [
                "Entry-level role displacement",
                "Widening skill divide among junior professionals",
            ],
            "examples": [
                "GitHub Copilot productivity studies",
                "Tech sector hiring shifts in 2024-2026",
            ],
        },
    },
    {
        "title": "Should companies mandate Return to Office (RTO) or embrace permanent hybrid work?",
        "category": "Field Based",
        "description": "Evaluating corporate culture, team innovation, and employee retention in post-pandemic work models.",
        "background_context": "Major tech firms are divided between enforcing 5-day office mandates and maintaining flexible hybrid policies.",
        "think_about_it": {
            "advantages": [
                "Spontaneous collaboration and faster onboarding",
                "Clear work-life separation",
            ],
            "disadvantages": [
                "Loss of diverse global talent",
                "Commute fatigue and diminished employee morale",
            ],
            "examples": [
                "Amazon, Google, and TCS office attendance mandates",
                "Fully remote successes like GitLab",
            ],
        },
    },
    {
        "title": "Can open-source AI realistically challenge closed models controlled by Big Tech?",
        "category": "Field Based",
        "description": "Analyzing whether decentralized, community-driven models can match proprietary corporate AI infrastructure.",
        "background_context": "Open-weight models have disrupted the belief that only trillion-dollar companies can train top-tier models.",
        "think_about_it": {
            "advantages": [
                "Democratized research and sovereign AI",
                "Lower enterprise deployment costs and no vendor lock-in",
            ],
            "disadvantages": [
                "Massive compute and power capital required for frontier training",
                "Misuse and governance risks",
            ],
            "examples": [
                "Llama and DeepSeek efficiency breakthroughs",
                "OpenAI/Anthropic proprietary frontier models",
            ],
        },
    },
    {
        "title": "Is the 10-minute Quick Commerce model economically sustainable or an over-subsidized bubble?",
        "category": "Company Based",
        "description": "Debating profitability, rider safety, unit economics, and impact on traditional mom-and-pop retail.",
        "background_context": "Platforms like Blinkit, Zepto, and Instamart have seen exponential order growth while competing fiercely on dark stores.",
        "think_about_it": {
            "advantages": [
                "Unmatched consumer convenience",
                "Massive localized logistics employment",
            ],
            "disadvantages": [
                "High real estate and dark store operational overhead",
                "Pressure on delivery workers and margins",
            ],
            "examples": [
                "Zepto and Blinkit valuation surges",
                "Traditional Kirana store adaptation in India",
            ],
        },
    },
    {
        "title": "Should tech giants be broken up to foster healthy competition and prevent monopolistic lock-in?",
        "category": "Company Based",
        "description": "Assessing antitrust actions against Big Tech regarding search, app stores, and digital advertising ecosystems.",
        "background_context": "Global regulators (DOJ, EU DMA) are targeting major platforms for alleged monopolistic bundling.",
        "think_about_it": {
            "advantages": [
                "Levels the playing field for startups",
                "Fosters consumer privacy and pricing competition",
            ],
            "disadvantages": [
                "Destroys integrated ecosystem seamlessness",
                "May handicap domestic companies against foreign rivals",
            ],
            "examples": [
                "US DOJ antitrust trial against Google Search",
                "EU third-party app store mandates on Apple",
            ],
        },
    },
    {
        "title": "Should companies prioritize ESG and sustainability even if it reduces short-term shareholder returns?",
        "category": "Previously Asked",
        "description": "Evaluating the friction between fiduciary duties to shareholders and long-term societal stewardship.",
        "background_context": "Institutional investors face intense debate over whether Environmental, Social, and Governance mandates benefit firms.",
        "think_about_it": {
            "advantages": [
                "Builds durable brand loyalty and mitigates climate risk",
                "Attracts values-driven talent",
            ],
            "disadvantages": [
                "Short-term cost inflation",
                "Risk of greenwashing without measurable impact",
            ],
            "examples": [
                "Patagonia corporate model",
                "Energy sector disputes over green transition capital allocation",
            ],
        },
    },
    {
        "title": "Can developing economies achieve rapid industrial growth while meeting aggressive Net-Zero climate targets?",
        "category": "Current Affairs",
        "description": "Analyzing climate justice, green financing, and industrial energy dependencies in emerging nations.",
        "background_context": "Developing nations argue that high-income nations industrialized with cheap fossil fuels and must co-fund green transitions.",
        "think_about_it": {
            "advantages": [
                "Leapfrogging to renewables prevents stranded fossil infrastructure",
                "Clean tech brings green manufacturing jobs",
            ],
            "disadvantages": [
                "High capital cost of renewable grids and storage",
                "Intermittent power risks slowing manufacturing growth",
            ],
            "examples": [
                "India's 500GW non-fossil capacity goal",
                "COP climate finance negotiations",
            ],
        },
    },
    {
        "title": "Should sovereign governments ban or aggressively regulate deepfakes and generative content before elections?",
        "category": "Current Affairs",
        "description": "Debating freedom of political speech versus the risks of hyper-realistic disinformation.",
        "background_context": "AI voice clones, fabricated videos, and micro-targeted campaigns are reshaping electoral transparency.",
        "think_about_it": {
            "advantages": [
                "Protects democratic integrity and reduces polarization",
                "Holds platform algorithms accountable",
            ],
            "disadvantages": [
                "Risk of censorship of legitimate dissent and satire",
                "Enforcement lag against anonymous actors",
            ],
            "examples": [
                "Electoral deepfakes in global polls",
                "EU AI Act transparency and watermarking rules",
            ],
        },
    },
    {
        "title": "Does excessive comfort and technological convenience stifle human resilience and creativity?",
        "category": "Abstract",
        "description": "Examining whether instant gratification and algorithmic assistance reduce critical thinking and grit.",
        "background_context": "From GPS navigation to automated code generation, humans increasingly outsource cognitive effort to software.",
        "think_about_it": {
            "advantages": [
                "Frees human minds from mundane routine to focus on higher abstractions",
                "Democratizes creation tools",
            ],
            "disadvantages": [
                "Atrophy of deep attention spans and memory retention",
                "Lower tolerance for ambiguity and frustration",
            ],
            "examples": [
                "Declining deep-reading attention metrics",
                "Historical shifts in writing when the printing press arrived",
            ],
        },
    },
    {
        "title": "Can true leadership exist without authority, or is power essential for execution?",
        "category": "Abstract",
        "description": "Discussing servant leadership versus decisive command-and-control in crisis and corporate management.",
        "background_context": "Modern agile workplaces celebrate influence without authority, yet execution crises often demand top-down command.",
        "think_about_it": {
            "advantages": [
                "Influence-based leadership inspires genuine loyalty and ownership",
                "Decentralized decision-making speeds up daily work",
            ],
            "disadvantages": [
                "Consensus-seeking leads to paralysis in urgent crises",
                "Lack of accountability when authority is diffuse",
            ],
            "examples": [
                "Open-source community governance",
                "Startup founder vs enterprise matrix management",
            ],
        },
    },
]


@st.cache_resource
def ensure_gd_schema(_db_exec: Callable) -> bool:
    """Create the gd_sessions table once per app lifecycle."""
    _db_exec(
        """
        CREATE TABLE IF NOT EXISTS gd_sessions (
            id VARCHAR(64) PRIMARY KEY,
            username VARCHAR(100) NOT NULL,
            topic_title VARCHAR(500) NOT NULL,
            category VARCHAR(100) NOT NULL,
            difficulty VARCHAR(30) NOT NULL,
            duration_seconds INT NOT NULL DEFAULT 480,
            topic_json LONGTEXT,
            notes TEXT,
            turns_json LONGTEXT,
            evaluation_json LONGTEXT,
            overall_score INT,
            created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
        """
    )
    return True


def _get_gemini_config(sec_fn: Callable) -> tuple[str, str]:
    """Resolve GEMINI_API_KEY and GEMINI_MODEL cleanly."""
    if "_gd_gemini_cfg" in st.session_state:
        return st.session_state._gd_gemini_cfg

    key = sec_fn("GEMINI_API_KEY", "") or os.getenv("GEMINI_API_KEY", "")
    model = sec_fn("GEMINI_MODEL", "") or os.getenv("GEMINI_MODEL", "")

    if not key or not model:
        env_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gd_preparation", ".env")
        if os.path.exists(env_path):
            try:
                with open(env_path, "r", encoding="utf-8") as fh:
                    for raw in fh:
                        line = raw.strip()
                        if not line or line.startswith("#") or "=" not in line:
                            continue
                        k, v = line.split("=", 1)
                        k = k.strip()
                        v = v.strip().strip('"').strip("'")
                        if k == "GEMINI_API_KEY" and not key:
                            key = v
                        elif k == "GEMINI_MODEL" and not model:
                            model = v
            except Exception:
                pass

    cfg = ((key or "").strip(), (model or "gemini-2.5-flash").strip())
    st.session_state._gd_gemini_cfg = cfg
    return cfg


def _call_gemini_json(prompt: str, api_key: str, model: str, timeout: int = 6) -> dict | None:
    """Call Gemini REST API with working-model caching so failed models aren't retried."""
    if not api_key:
        return None

    working = st.session_state.get("_gd_working_model")
    candidates = [working] if working else [model, "gemini-2.5-flash", "gemini-2.0-flash"]
    seen: list[str] = []
    for m in candidates:
        if m and m not in seen:
            seen.append(m)

    for m in seen:
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent?key={api_key}"
            payload = {
                "contents": [{"parts": [{"text": prompt}]}],
                "generationConfig": {"responseMimeType": "application/json"},
            }
            resp = requests.post(url, json=payload, timeout=timeout)
            if resp.status_code != 200:
                continue
            data = resp.json()
            text = (
                data.get("candidates", [{}])[0]
                .get("content", {})
                .get("parts", [{}])[0]
                .get("text", "")
                .strip()
            )
            if text.startswith("```"):
                text = re.sub(r"^```[a-zA-Z]*\n?", "", text)
                text = re.sub(r"```\s*$", "", text).strip()
            parsed = json.loads(text)
            if isinstance(parsed, dict):
                st.session_state._gd_working_model = m
                return parsed
        except Exception:
            continue
    return None


def _transcribe_audio_with_gemini(audio_bytes: bytes, api_key: str, model: str) -> str:
    """Transcribe recorded WAV audio into clean text using Gemini multimodal API."""
    if not api_key or not audio_bytes:
        return ""
    m = st.session_state.get("_gd_working_model") or "gemini-2.5-flash"
    for cand in ([m] if m == "gemini-2.5-flash" else [m, "gemini-2.5-flash"]):
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{cand}:generateContent?key={api_key}"
            payload = {
                "contents": [
                    {
                        "parts": [
                            {"text": "Transcribe the user's spoken English sentence accurately. Return ONLY the plain spoken transcript text with no extra commentary."},
                            {"inlineData": {"mimeType": "audio/wav", "data": base64.b64encode(audio_bytes).decode("ascii")}},
                        ]
                    }
                ]
            }
            resp = requests.post(url, json=payload, timeout=10)
            if resp.status_code != 200:
                continue
            data = resp.json()
            txt = (
                data.get("candidates", [{}])[0]
                .get("content", {})
                .get("parts", [{}])[0]
                .get("text", "")
                .strip()
            )
            if txt:
                st.session_state._gd_working_model = cand
                return txt
        except Exception:
            continue
    return ""


def _generate_gd_topic(
    category: str,
    difficulty: str,
    profile: dict,
    previous_titles: list[str],
    api_key: str,
    model: str,
) -> dict:
    """Generate a GD topic via Gemini with curated topic pool fallback."""
    if api_key:
        prompt = f"""You are a chief Group Discussion moderator and talent evaluator for tier-1 campus placements and MBA admissions.
Generate a fresh, provocative, open-ended Group Discussion (GD) topic for a candidate:
- Category: {category}
- Difficulty: {difficulty}
- Department/Branch: {profile.get('department') or 'Engineering / Management'}
- Target/Current Company: {profile.get('company') or 'Top MNC / Tech'}
- Topics already used (DO NOT REPEAT): {json.dumps(previous_titles[-8:])}

Return ONLY a valid JSON object:
{{
  "title": "A provocative, open-ended question or statement for group discussion",
  "category": "{category}",
  "difficulty": "{difficulty}",
  "description": "1-2 sentence overview explaining why this topic is crucial",
  "background_context": "2-3 sentences of background facts/market context",
  "think_about_it": {{
    "advantages": ["2 key points in favor"],
    "disadvantages": ["2 key risks or downsides"],
    "examples": ["2 real-world industry cases"]
  }}
}}"""
        parsed = _call_gemini_json(prompt, api_key, model, timeout=7)
        if parsed and parsed.get("title"):
            return {
                "title": parsed["title"],
                "category": category,
                "difficulty": difficulty,
                "description": parsed.get("description") or "A critical group discussion exploring multiple perspectives.",
                "background_context": parsed.get("background_context") or "Analyze both immediate and long-term implications.",
                "think_about_it": parsed.get("think_about_it") or TOPIC_POOL[0]["think_about_it"],
            }

    unused = [
        t for t in TOPIC_POOL
        if not any(t["title"][:20].lower() in prev.lower() for prev in previous_titles)
    ]
    cat_matches = [t for t in unused if t["category"].lower() == category.lower()]
    candidates = cat_matches or unused or TOPIC_POOL
    picked = random.choice(candidates)
    return {
        "title": picked["title"],
        "category": category or picked["category"],
        "difficulty": difficulty,
        "description": picked["description"],
        "background_context": picked["background_context"],
        "think_about_it": picked["think_about_it"],
    }


def _generate_ai_turn(
    topic_title: str,
    student_name: str,
    student_speech: str,
    turns: list[dict],
    api_key: str,
    model: str,
) -> dict:
    """Generate the next AI peer turn (Rahul, Priya, or Arjun)."""
    candidates = ["Rahul", "Priya", "Arjun"]
    last_ai = next((t["speaker"] for t in reversed(turns) if t.get("is_ai")), None)
    valid = [c for c in candidates if c != last_ai]
    fallback_speaker = random.choice(valid or candidates)

    if api_key:
        history_summary = "\n".join(f'{t["speaker"]}: "{t["text"]}"' for t in turns[-8:])
        has_student_speech = bool(student_speech and len(student_speech.strip()) > 3)
        last_turn = turns[-1] if turns else {"speaker": "Rahul", "text": ""}

        if has_student_speech:
            directive = f"""SCENARIO: The human candidate ({student_name}) just spoke: "{student_speech}"
1. Address {student_name}'s exact point directly with topic-specific facts, real companies, or data.
2. Pick one candidate (Rahul, Priya, or Arjun) different from {last_ai or 'Rahul'}."""
        else:
            directive = f"""SCENARIO: The AI peers are actively debating while {student_name} listens.
LAST SPEAKER: {last_turn['speaker']} said: "{last_turn['text']}"
1. Pick a DIFFERENT candidate from {last_turn['speaker']} (Rahul, Priya, or Arjun).
2. Directly respond to {last_turn['speaker']}'s point by name and add a fresh example or statistic."""

        prompt = f"""You are controlling AI participants in a realistic campus placement Group Discussion.
TOPIC: "{topic_title}"
{directive}

RECENT TRANSCRIPT:
{history_summary or 'Discussion started.'}

RULES:
- 35 to 50 words max, natural spoken Indian placement English.
- No robotic openers like "That's a great point" or "As an AI".

Return ONLY valid JSON:
{{
  "speakerName": "Rahul" | "Priya" | "Arjun",
  "intent": "agree_expand" | "challenge" | "add_data" | "introduce_perspective",
  "responseTranscript": "Natural spoken turn (35-50 words)"
}}"""
        parsed = _call_gemini_json(prompt, api_key, model, timeout=6)
        if parsed and parsed.get("responseTranscript"):
            sp = parsed.get("speakerName")
            if sp not in candidates:
                sp = fallback_speaker
            return {
                "speaker": sp,
                "text": parsed["responseTranscript"],
                "intent": parsed.get("intent", "agree_expand"),
            }

    first_name = (student_name or "the candidate").split()[0]
    words = re.sub(r"[^\w\s]", "", student_speech or "").split()
    snippet = f'"{" ".join(words[:6])}..."' if len(words) > 3 else "that point"

    if fallback_speaker == "Rahul":
        text = (
            f"While {first_name} raised {snippet}, from a practical business angle on \"{topic_title}\", "
            "the core friction is switching cost and capital expenditure. Mid-sized firms won't scale without clear two-quarter ROI."
        )
    elif fallback_speaker == "Priya":
        text = (
            f"I'd challenge {first_name}'s premise on {snippet}. When we stress-test \"{topic_title}\" "
            "against compliance rules and human incentives, the execution risks look much sharper in practice."
        )
    else:
        text = (
            f"Adding data to {first_name}'s point on {snippet} — industry benchmarks around \"{topic_title}\" "
            "show roughly 60% of pilot programs stall during scaling due to integration and governance overhead."
        )
    return {"speaker": fallback_speaker, "text": text, "intent": "introduce_perspective"}


def _evaluate_gd_session(
    session: dict,
    turns: list[dict],
    profile: dict,
    student_name: str,
    api_key: str,
    model: str,
) -> dict:
    """Evaluate the candidate's GD performance via Gemini or deterministic fallback."""
    student_turns = [t for t in turns if not t.get("is_ai")]
    all_student_text = " ".join(t.get("text", "") for t in student_turns)
    word_count = len(all_student_text.split())
    duration_sec = max(0, len(student_turns) * 22)
    est_wpm = round((word_count / duration_sec) * 60) if duration_sec > 0 else 0
    fillers = [
        m.lower()
        for m in re.findall(
            r"\b(um|uh|like|you know|basically|actually|sort of|kind of|i mean|so yeah)\b",
            all_student_text,
            flags=re.IGNORECASE,
        )
    ]

    if api_key:
        transcript = "\n".join(
            f"[Turn {idx + 1}] {t['speaker']} ({'AI' if t.get('is_ai') else 'Candidate'}): \"{t['text']}\""
            for idx, t in enumerate(turns)
        )
        prompt = f"""You are the lead panellist evaluating a campus placement Group Discussion.
GD DETAILS:
- Topic: "{session['topic_title']}"
- Category: {session['category']} | Difficulty: {session['difficulty']}
- Candidate: {student_name} ({profile.get('department') or 'Engineering / Management'})
- Candidate Turns: {len(student_turns)} | Word Count: {word_count}

TRANSCRIPT:
{transcript or 'No turns recorded.'}

SCORING RUBRIC:
- Word Count == 0: overall_score 15-28; leadership/content 10-20.
- < 30 words: 35-52; 30-80 words: 55-68; 80-160 words: 70-84; >160 words with examples: 85-95.

Return ONLY valid JSON:
{{
  "overall_score": 0, "content_score": 0, "communication_score": 0,
  "confidence_score": 0, "leadership_score": 0, "structure_score": 0,
  "relevance_score": 0, "facts_examples_score": 0, "reasoning_score": 0,
  "strengths": ["3 distinct strengths"],
  "weaknesses": ["3 distinct improvements"],
  "specific_feedback": [
    {{"student_quote": "Quote", "problem": "Assessment", "better_approach": "Advice", "spoken_example": "Better phrasing"}}
  ],
  "facts_could_have_used": [
    {{"fact": "Concrete metric", "context": "Relevance", "how_to_introduce": "Natural sentence"}}
  ],
  "better_arguments": [
    {{"topic_aspect": "Aspect", "point": "Stance", "reason": "Why", "example": "Case", "natural_speech": "50-word speech"}}
  ],
  "behavior_summary": "2-3 sentences evaluating group dynamics",
  "improvement_plan": [
    {{"week": 1, "focus_area": "Focus", "goal": "Goal", "practice_tip": "Daily exercise"}}
  ]
}}"""
        parsed = _call_gemini_json(prompt, api_key, model, timeout=9)
        if parsed and isinstance(parsed.get("overall_score"), (int, float)):
            ov = max(0, min(100, int(round(parsed["overall_score"]))))
            clamp = lambda k, d: max(0, min(100, int(round(parsed.get(k, d)))))
            return {
                "overall_score": ov,
                "content_score": clamp("content_score", ov),
                "communication_score": clamp("communication_score", ov),
                "confidence_score": clamp("confidence_score", ov),
                "leadership_score": clamp("leadership_score", max(10, ov - 8)),
                "structure_score": clamp("structure_score", max(15, ov - 4)),
                "relevance_score": clamp("relevance_score", min(100, ov + 5)),
                "facts_examples_score": clamp("facts_examples_score", max(10, ov - 10)),
                "reasoning_score": clamp("reasoning_score", ov),
                "strengths": parsed.get("strengths") or ["Participated in the discussion"],
                "weaknesses": parsed.get("weaknesses") or ["Add concrete metrics and examples"],
                "specific_feedback": parsed.get("specific_feedback") or [],
                "facts_could_have_used": parsed.get("facts_could_have_used") or [],
                "better_arguments": parsed.get("better_arguments") or [],
                "behavior_summary": parsed.get("behavior_summary") or "Evaluated across turn flow and clarity.",
                "improvement_plan": parsed.get("improvement_plan") or [],
                "word_count": word_count,
                "turns_count": len(student_turns),
                "estimated_wpm": est_wpm,
                "fillers_count": len(fillers),
            }

    if not student_turns or word_count == 0:
        return {
            "overall_score": 22, "content_score": 15, "communication_score": 20,
            "confidence_score": 15, "leadership_score": 10, "structure_score": 15,
            "relevance_score": 15, "facts_examples_score": 10, "reasoning_score": 15,
            "strengths": ["Joined the GD room and observed peer arguments"],
            "weaknesses": [
                "Did not submit any speaking turns during the discussion",
                "Remaining silent in campus GDs typically leads to elimination",
                "Aim to enter within the first 60 seconds with a structured point",
            ],
            "specific_feedback": [{
                "student_quote": "No speaking turns recorded",
                "problem": "You stayed silent throughout this GD round.",
                "better_approach": "Open early by framing two practical dimensions of the topic.",
                "spoken_example": f'To frame "{session["topic_title"]}", let us weigh immediate execution feasibility alongside long-term impact.',
            }],
            "facts_could_have_used": [{
                "fact": "Industry benchmarks give immediate credibility to opening arguments.",
                "context": "Helps anchor your stance early.",
                "how_to_introduce": "Looking at recent industry adoption data, over 60% of firms face execution bottlenecks here.",
            }],
            "better_arguments": [],
            "behavior_summary": "Candidate did not speak during this round. Active participation is essential.",
            "improvement_plan": [
                {"week": 1, "focus_area": "Overcoming Hesitation", "goal": "Speak within 60 seconds", "practice_tip": "Practice 20-second opening hooks daily."}
            ],
            "word_count": 0, "turns_count": 0, "estimated_wpm": 0, "fillers_count": 0,
        }

    if word_count < 25:
        base = 44
    elif word_count < 60:
        base = 59
    elif word_count < 120:
        base = 69 + min(8, len(student_turns) * 2)
    else:
        base = min(93, 76 + min(12, len(student_turns) * 3) - min(6, len(fillers) * 2))

    return {
        "overall_score": base,
        "content_score": max(0, base - 2),
        "communication_score": min(100, base + 4),
        "confidence_score": min(100, base + 1),
        "leadership_score": max(0, base - 5),
        "structure_score": max(0, base - 3),
        "relevance_score": min(100, base + 8),
        "facts_examples_score": max(0, base - 7),
        "reasoning_score": base,
        "strengths": [
            "Articulated points clearly with respectful conversational tone",
            "Responded constructively to peer arguments in the discussion",
            "Stayed focused on the core prompt without going off-topic",
        ],
        "weaknesses": [
            "Cite specific numbers, reports, or company case studies",
            "Take initiative to bridge conflicting points into group consensus",
            "Structure interventions tightly using Point-Reason-Example",
        ],
        "specific_feedback": [{
            "student_quote": student_turns[0].get("text", ""),
            "problem": "Could be strengthened with a concrete company example or statistic.",
            "better_approach": "Anchor your point with a measurable industry benchmark.",
            "spoken_example": f'Building on "{session["topic_title"]}", enterprise data shows structured execution matters more than hype.',
        }],
        "facts_could_have_used": [{
            "fact": "World Economic Forum Future of Jobs reports highlight rapid role transformation over outright replacement.",
            "context": "Supports nuanced balanced arguments.",
            "how_to_introduce": "If we look at WEF Future of Jobs data, net transitions reward continuous reskilling.",
        }],
        "better_arguments": [{
            "topic_aspect": "Balanced Execution",
            "point": "Sustainable outcomes require balancing innovation speed with governance.",
            "reason": "Unchecked rollouts create compliance and operational bottlenecks.",
            "example": "Leading tech firms pair pilot sprints with clear guardrails.",
            "natural_speech": "Innovation works best with guardrails. Leading firms run fast pilots while tracking measurable ROI and workforce readiness.",
        }],
        "behavior_summary": "Maintained constructive group manners and engaged meaningfully with AI peers.",
        "improvement_plan": [
            {"week": 1, "focus_area": "Point-Reason-Example Structure", "goal": "Deliver crisp 35-second turns", "practice_tip": "Summarize your main point in the first sentence."},
            {"week": 2, "focus_area": "Facts & Case Studies", "goal": "Include 1 real example per turn", "practice_tip": "Keep 5 versatile business metrics ready."},
        ],
        "word_count": word_count,
        "turns_count": len(student_turns),
        "estimated_wpm": est_wpm,
        "fillers_count": len(fillers),
    }


def _save_gd_session(db_exec: Callable, session: dict) -> None:
    """Persist or update a GD session in the database."""
    try:
        db_exec(
            """
            INSERT INTO gd_sessions
                (id, username, topic_title, category, difficulty, duration_seconds,
                 topic_json, notes, turns_json, evaluation_json, overall_score)
            VALUES
                (:id, :u, :title, :cat, :diff, :dur, :tjson, :notes, :turns, :ev, :score)
            ON DUPLICATE KEY UPDATE
                notes = VALUES(notes),
                turns_json = VALUES(turns_json),
                evaluation_json = VALUES(evaluation_json),
                overall_score = VALUES(overall_score)
            """,
            {
                "id": session["id"],
                "u": session["username"],
                "title": session["topic_title"][:500],
                "cat": session["category"][:100],
                "diff": session["difficulty"][:30],
                "dur": int(session["duration_seconds"]),
                "tjson": json.dumps(session.get("topic", {})),
                "notes": session.get("notes", ""),
                "turns": json.dumps(session.get("turns", [])),
                "ev": json.dumps(session.get("evaluation")) if session.get("evaluation") else None,
                "score": session.get("evaluation", {}).get("overall_score") if session.get("evaluation") else None,
            },
        )
    except Exception:
        pass


def _render_gd_css() -> None:
    st.markdown(
        """<style>
        .gd-hero {
            background: linear-gradient(135deg, #1e1b4b 0%, #312e81 100%);
            padding: 20px 24px;
            border-radius: 16px;
            color: #ffffff;
            margin-bottom: 16px;
            box-shadow: 0 10px 24px -6px rgba(30, 27, 75, 0.25);
        }
        .gd-card {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 16px;
            padding: 16px 18px;
            box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
            margin-bottom: 10px;
        }
        .gd-room-shell {
            background: #0f172a;
            border: 1px solid #1e293b;
            border-radius: 18px;
            padding: 16px 18px;
            color: #f8fafc;
            margin-bottom: 12px;
        }
        </style>""",
        unsafe_allow_html=True,
    )


def _render_live_stage_component(
    last_ai_turn: dict | None,
    voice_on: bool,
    should_autoplay: bool,
    duration_seconds: int,
    room_started_at: float,
) -> None:
    """Render live participant cards + AudioVisualizer + ticking countdown + Web Speech TTS."""
    speaker_key = last_ai_turn["speaker"] if last_ai_turn else ""
    speaker_text = last_ai_turn["text"] if last_ai_turn else ""
    p_meta = PARTICIPANTS.get(speaker_key, PARTICIPANTS["Rahul"])
    pitch = p_meta.get("pitch", 1.0)
    rate = p_meta.get("rate", 1.0)
    remaining_init = max(0, int(duration_seconds - (time.time() - room_started_at)))

    cards_html = []
    for pkey, pinfo in PARTICIPANTS.items():
        cards_html.append(
            f'<div id="card-{pkey}" class="p-card">'
            f'  <div class="p-top">'
            f'    <div class="p-avatar" style="background:{pinfo["gradient"]};">'
            f'      {html.escape(pinfo["name"][0])}'
            f'      <span id="dot-{pkey}" class="pulse-dot" style="display:none;"></span>'
            f'    </div>'
            f'    <div class="p-meta">'
            f'      <div class="p-name">{html.escape(pinfo["name"])}</div>'
            f'      <div class="p-badge">{html.escape(pinfo["badge"])}</div>'
            f'    </div>'
            f'  </div>'
            f'  <div id="status-{pkey}" class="p-status">Listening</div>'
            f'</div>'
        )

    safe_text_js = json.dumps(speaker_text)
    safe_speaker_js = json.dumps(speaker_key)
    autoplay_js = "true" if (voice_on and should_autoplay and speaker_text) else "false"
    voice_js = "true" if voice_on else "false"

    components.html(
        f"""<!DOCTYPE html>
<html>
<head>
<style>
  * {{ box-sizing: border-box; font-family: Inter, system-ui, -apple-system, sans-serif; }}
  body {{ margin: 0; padding: 0; background: transparent; color: #f8fafc; }}
  .stage-wrap {{
    background: #0f172a;
    border: 1px solid #1e293b;
    border-radius: 18px;
    padding: 14px 16px;
  }}
  .top-bar {{
    display: flex; align-items: center; justify-content: space-between;
    gap: 12px; margin-bottom: 12px; flex-wrap: wrap;
  }}
  .timer-pill {{
    background: #020617; border: 1px solid #334155;
    padding: 6px 14px; border-radius: 10px;
    font-family: ui-monospace, monospace; font-size: 16px; font-weight: 800; color: #22d3ee;
  }}
  .viz-box {{
    display: flex; align-items: center; gap: 10px;
    background: #020617; border: 1px solid #1e293b;
    padding: 6px 12px; border-radius: 12px; flex: 1; min-width: 220px; max-width: 440px;
  }}
  .viz-label {{ font-size: 11px; font-weight: 700; color: #94a3b8; white-space: nowrap; }}
  .replay-btn {{
    background: #1e293b; border: 1px solid #334155; color: #e2e8f0;
    border-radius: 10px; padding: 6px 12px; font-size: 11px; font-weight: 700;
    cursor: pointer;
  }}
  .replay-btn:hover {{ background: #334155; }}
  .grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; }}
  @media (max-width: 720px) {{ .grid {{ grid-template-columns: repeat(2, 1fr); }} }}
  .p-card {{
    background: rgba(30, 41, 59, 0.72);
    border: 1px solid #334155;
    border-radius: 14px;
    padding: 12px;
    transition: all 0.25s ease;
  }}
  .p-card.speaking {{
    background: #1e293b;
    border-color: #22d3ee;
    box-shadow: 0 0 18px rgba(34, 211, 238, 0.28);
    transform: translateY(-2px);
  }}
  .p-top {{ display: flex; align-items: center; gap: 10px; }}
  .p-avatar {{
    width: 38px; height: 38px; border-radius: 11px; position: relative;
    display: flex; align-items: center; justify-content: center;
    font-weight: 800; font-size: 14px; color: #fff; flex-shrink: 0;
  }}
  .pulse-dot {{
    position: absolute; top: -3px; right: -3px; width: 11px; height: 11px;
    border-radius: 50%; background: #22d3ee; box-shadow: 0 0 8px #22d3ee;
    animation: ping 1s infinite;
  }}
  @keyframes ping {{ 0%,100% {{ transform: scale(1); opacity: 1; }} 50% {{ transform: scale(1.35); opacity: 0.6; }} }}
  .p-meta {{ min-width: 0; }}
  .p-name {{ font-size: 12px; font-weight: 700; color: #fff; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
  .p-badge {{ font-size: 10px; color: #94a3b8; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
  .p-status {{ margin-top: 8px; font-size: 10px; font-weight: 700; color: #64748b; text-transform: uppercase; letter-spacing: 0.4px; }}
  .p-card.speaking .p-status {{ color: #22d3ee; }}
</style>
</head>
<body>
<div class="stage-wrap">
  <div class="top-bar">
    <div id="gd-timer" class="timer-pill">⏱ 0:00</div>
    <div class="viz-box">
      <span id="viz-label" class="viz-label">Room Ready</span>
      <canvas id="viz-canvas" width="240" height="30"></canvas>
    </div>
    <button class="replay-btn" onclick="replayLast()">🔊 Replay Voice</button>
  </div>
  <div class="grid">{''.join(cards_html)}</div>
</div>

<script>
  let secondsLeft = {remaining_init};
  const timerEl = document.getElementById('gd-timer');
  function updateTimer() {{
    const m = Math.floor(secondsLeft / 60);
    const s = secondsLeft % 60;
    timerEl.textContent = '⏱ ' + m + ':' + (s < 10 ? '0' : '') + s;
    if (secondsLeft > 0) secondsLeft -= 1;
  }}
  updateTimer();
  setInterval(updateTimer, 1000);

  let activeSpeaker = '';
  let isSpeaking = false;
  let phase = 0;

  const COLORS = {{
    Rahul: ['#3b82f6', '#60a5fa'],
    Priya: ['#ec4899', '#f43f5e'],
    Arjun: ['#10b981', '#34d399'],
    Student: ['#8b5cf6', '#06b6d4']
  }};

  function setSpeaking(sp, state) {{
    isSpeaking = state;
    activeSpeaker = state ? sp : '';
    ['Student','Rahul','Priya','Arjun'].forEach(k => {{
      const card = document.getElementById('card-' + k);
      const dot = document.getElementById('dot-' + k);
      const st = document.getElementById('status-' + k);
      if (!card) return;
      if (state && k === sp) {{
        card.classList.add('speaking');
        dot.style.display = 'block';
        st.textContent = '● Speaking now...';
      }} else {{
        card.classList.remove('speaking');
        dot.style.display = 'none';
        st.textContent = 'Listening';
      }}
    }});
    document.getElementById('viz-label').textContent = state ? (sp + ' speaking') : 'Room Ready';
  }}

  const canvas = document.getElementById('viz-canvas');
  const ctx = canvas.getContext('2d');
  function drawViz() {{
    const w = canvas.width, h = canvas.height;
    ctx.clearRect(0, 0, w, h);
    const bars = 28;
    const bw = Math.max(3, (w / bars) - 3);
    const pair = COLORS[activeSpeaker] || ['#6366f1', '#22d3ee'];
    const grad = ctx.createLinearGradient(0, 0, w, h);
    grad.addColorStop(0, pair[0]);
    grad.addColorStop(1, pair[1]);
    ctx.fillStyle = grad;
    phase += 0.12;
    for (let i = 0; i < bars; i++) {{
      const bh = isSpeaking
        ? Math.max(5, (Math.sin(phase * 0.9) * 0.4 + 0.6) * Math.abs(Math.sin(phase + i * 0.42)) * (h * 0.85) + 4)
        : 3 + Math.sin(phase * 0.4 + i * 0.3) * 1.5;
      const x = i * (bw + 3) + 2;
      const y = (h - bh) / 2;
      ctx.fillRect(x, y, bw, bh);
    }}
    requestAnimationFrame(drawViz);
  }}
  drawViz();

  const lastText = {safe_text_js};
  const lastSp = {safe_speaker_js};
  const voiceEnabled = {voice_js};

  function speakText(txt, sp) {{
    if (!txt) return;
    const synth = (window.parent && window.parent.speechSynthesis) || window.speechSynthesis;
    if (!synth) return;
    try {{
      synth.cancel();
      const u = new ((window.parent && window.parent.SpeechSynthesisUtterance) || SpeechSynthesisUtterance)(txt);
      u.pitch = {pitch};
      u.rate = {rate};
      const voices = synth.getVoices ? synth.getVoices() : [];
      if (voices.length) {{
        const enVoices = voices.filter(v => (v.lang || '').startsWith('en'));
        if (enVoices.length) {{
          const idx = sp === 'Priya' ? 1 : (sp === 'Arjun' ? 2 : 0);
          u.voice = enVoices[idx % enVoices.length];
        }}
      }}
      u.onstart = () => setSpeaking(sp, true);
      u.onend = () => setSpeaking(sp, false);
      u.onerror = () => setSpeaking(sp, false);
      setSpeaking(sp, true);
      synth.speak(u);
      setTimeout(() => {{ if (isSpeaking) setSpeaking(sp, false); }}, Math.max(4000, txt.length * 65));
    }} catch (e) {{
      setSpeaking(sp, false);
    }}
  }}

  function replayLast() {{
    if (lastText && lastSp) speakText(lastText, lastSp);
  }}

  if ({autoplay_js} && voiceEnabled) {{
    setTimeout(() => speakText(lastText, lastSp), 120);
  }} else if (!voiceEnabled) {{
    try {{
      const synth = (window.parent && window.parent.speechSynthesis) || window.speechSynthesis;
      if (synth) synth.cancel();
    }} catch (e) {{}}
  }}
</script>
</body>
</html>""",
        height=185,
    )


def _render_radar_svg(ev: dict) -> str:
    """Build the 8-axis SVG Radar Skill Chart matching RadarSkillChart.tsx."""
    skills = [
        ("Communication", int(ev.get("communication_score", 70))),
        ("Content", int(ev.get("content_score", 70))),
        ("Confidence", int(ev.get("confidence_score", 70))),
        ("Leadership", int(ev.get("leadership_score", 65))),
        ("Structure", int(ev.get("structure_score", 70))),
        ("Relevance", int(ev.get("relevance_score", 80))),
        ("Facts & Data", int(ev.get("facts_examples_score", 60))),
        ("Reasoning", int(ev.get("reasoning_score", 72))),
    ]
    size = 330
    center = size / 2
    radius = (size / 2) - 52
    total = len(skills)

    def coords(idx: int, ratio: float) -> tuple[float, float]:
        ang = (2 * math.pi / total) * idx - (math.pi / 2)
        r = radius * ratio
        return center + r * math.cos(ang), center + r * math.sin(ang)

    webs = []
    for lvl in (0.2, 0.4, 0.6, 0.8, 1.0):
        pts = " ".join(f"{coords(i, lvl)[0]:.1f},{coords(i, lvl)[1]:.1f}" for i in range(total))
        webs.append(f'<polygon points="{pts}" fill="none" stroke="rgba(15,23,42,0.12)" stroke-width="1"/>')

    spokes = []
    labels = []
    for i, (name, val) in enumerate(skills):
        ex, ey = coords(i, 1.0)
        spokes.append(
            f'<line x1="{center}" y1="{center}" x2="{ex:.1f}" y2="{ey:.1f}" '
            f'stroke="rgba(15,23,42,0.15)" stroke-width="1" stroke-dasharray="2,2"/>'
        )
        lx, ly = coords(i, 1.24)
        labels.append(
            f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="middle" dominant-baseline="middle" '
            f'font-size="11" font-weight="700" fill="#334155">{html.escape(name)} ({val})</text>'
        )

    poly_pts = " ".join(
        f"{coords(i, max(0.1, min(1.0, val / 100.0)))[0]:.1f},{coords(i, max(0.1, min(1.0, val / 100.0)))[1]:.1f}"
        for i, (_, val) in enumerate(skills)
    )
    dots = "".join(
        f'<circle cx="{coords(i, max(0.1, min(1.0, val / 100.0)))[0]:.1f}" '
        f'cy="{coords(i, max(0.1, min(1.0, val / 100.0)))[1]:.1f}" r="4" fill="#4f46e5" stroke="#ffffff" stroke-width="1.5"/>'
        for i, (_, val) in enumerate(skills)
    )

    return (
        f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" style="overflow:visible;display:block;margin:0 auto;">'
        f'<defs><radialGradient id="gdRadarGrad" cx="50%" cy="50%" r="50%">'
        f'<stop offset="0%" stop-color="rgba(99,102,241,0.55)"/><stop offset="100%" stop-color="rgba(6,182,212,0.18)"/>'
        f'</radialGradient></defs>'
        f'{"".join(webs)}{"".join(spokes)}'
        f'<polygon points="{poly_pts}" fill="url(#gdRadarGrad)" stroke="#4f46e5" stroke-width="2.5"/>'
        f'{dots}{"".join(labels)}</svg>'
    )


def _render_setup_view(
    username: str,
    profile: dict,
    db_exec: Callable,
    db_fetchall: Callable,
    api_key: str,
    model: str,
) -> None:
    st.markdown(
        '<div class="gd-hero">'
        '<h1 style="font-size:26px;font-weight:800;color:#ffffff;margin:0 0 6px 0;">🎯 GD Preparation & AI Practice</h1>'
        '<div style="font-size:14px;color:#c7d2fe;">Choose your category, difficulty, and duration — then enter the live AI group discussion with Rahul, Priya & Arjun.</div>'
        "</div>",
        unsafe_allow_html=True,
    )

    if "gd_cfg_cat" not in st.session_state:
        st.session_state.gd_cfg_cat = "AI Generated"
    if "gd_cfg_diff" not in st.session_state:
        st.session_state.gd_cfg_diff = "Medium"
    if "gd_cfg_mins" not in st.session_state:
        st.session_state.gd_cfg_mins = 8

    tab_new, tab_history = st.tabs(["Start New GD Practice", "Past Sessions History"])

    with tab_new:
        st.markdown("#### 1. Select Topic Category")
        row1 = st.columns(4)
        row2 = st.columns(4)
        for idx, cat in enumerate(CATEGORIES):
            col = row1[idx] if idx < 4 else row2[idx - 4]
            is_sel = st.session_state.gd_cfg_cat == cat["id"]
            border = f"2px solid {cat['accent']}" if is_sel else "1px solid #e2e8f0"
            bg = cat["bg"] if is_sel else "#ffffff"
            with col:
                st.markdown(
                    f'<div style="background:{bg};border:{border};border-radius:14px;padding:12px 14px;min-height:112px;margin-bottom:6px;">'
                    f'<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;">'
                    f'<span style="font-size:13px;font-weight:800;color:#0f172a;">{html.escape(cat["title"])}</span>'
                    f'<span style="font-size:10px;font-weight:700;padding:2px 7px;border-radius:999px;background:#eef2ff;color:#4338ca;">{html.escape(cat["badge"])}</span>'
                    f'</div><div style="font-size:11.5px;color:#475569;line-height:1.4;">{html.escape(cat["description"])}</div>'
                    f"</div>",
                    unsafe_allow_html=True,
                )
                if st.button(
                    "Selected ✓" if is_sel else f"Choose {cat['title']}",
                    key=f"gd_pick_cat_{cat['id']}",
                    type="primary" if is_sel else "secondary",
                    use_container_width=True,
                ):
                    st.session_state.gd_cfg_cat = cat["id"]
                    st.rerun()

        st.markdown("<div style='height:8px;'></div>", unsafe_allow_html=True)
        d_col, dur_col = st.columns(2)
        with d_col:
            st.markdown("#### 2. Difficulty Level")
            dc = st.columns(3)
            for idx, d in enumerate(DIFFICULTIES):
                sel = st.session_state.gd_cfg_diff == d["id"]
                with dc[idx]:
                    if st.button(d["label"], key=f"gd_pick_diff_{d['id']}", type="primary" if sel else "secondary", use_container_width=True):
                        st.session_state.gd_cfg_diff = d["id"]
                        st.rerun()
        with dur_col:
            st.markdown("#### 3. Round Duration")
            tc = st.columns(4)
            for idx, dur in enumerate(DURATIONS):
                sel = st.session_state.gd_cfg_mins == dur["minutes"]
                with tc[idx]:
                    if st.button(dur["label"], key=f"gd_pick_dur_{dur['minutes']}", type="primary" if sel else "secondary", use_container_width=True):
                        st.session_state.gd_cfg_mins = dur["minutes"]
                        st.rerun()

        st.markdown("<div style='height:10px;'></div>", unsafe_allow_html=True)
        c_gen, c_go = st.columns(2)
        with c_gen:
            if st.button("Generate Topic Preview", key="gd_btn_preview", use_container_width=True):
                with st.spinner("Generating tailored GD topic..."):
                    prev_rows = db_fetchall(
                        "SELECT topic_title FROM gd_sessions WHERE username=:u ORDER BY created_at DESC LIMIT 8",
                        {"u": username},
                    )
                    prev_titles = [r[0] for r in prev_rows] if prev_rows else []
                    st.session_state.gd_preview_topic = _generate_gd_topic(
                        st.session_state.gd_cfg_cat, st.session_state.gd_cfg_diff, profile, prev_titles, api_key, model
                    )

        with c_go:
            if st.button("Start Preparation Room →", key="gd_btn_start", type="primary", use_container_width=True):
                cat = st.session_state.gd_cfg_cat
                diff = st.session_state.gd_cfg_diff
                mins = st.session_state.gd_cfg_mins
                topic = st.session_state.get("gd_preview_topic")
                if not topic or topic.get("category") != cat or topic.get("difficulty") != diff:
                    with st.spinner("Preparing GD session..."):
                        prev_rows = db_fetchall(
                            "SELECT topic_title FROM gd_sessions WHERE username=:u ORDER BY created_at DESC LIMIT 8",
                            {"u": username},
                        )
                        prev_titles = [r[0] for r in prev_rows] if prev_rows else []
                        topic = _generate_gd_topic(cat, diff, profile, prev_titles, api_key, model)

                sid = f"gd_{uuid.uuid4().hex[:12]}"
                session_obj = {
                    "id": sid,
                    "username": username,
                    "topic_title": topic["title"],
                    "category": topic["category"],
                    "difficulty": topic["difficulty"],
                    "duration_seconds": mins * 60,
                    "topic": topic,
                    "notes": "",
                    "turns": [],
                    "evaluation": None,
                }
                _save_gd_session(db_exec, session_obj)
                st.session_state.gd_active_session = session_obj
                st.session_state.gd_stage = "prep"
                st.session_state.gd_prep_started_at = time.time()
                st.session_state.pop("gd_preview_topic", None)
                st.rerun()

        preview = st.session_state.get("gd_preview_topic")
        if preview:
            st.markdown(
                f'<div class="gd-card" style="border-left:4px solid #4f46e5;margin-top:10px;">'
                f'<div style="font-size:11px;font-weight:700;color:#4f46e5;text-transform:uppercase;">Topic Preview • {html.escape(preview["category"])} • {html.escape(preview["difficulty"])}</div>'
                f'<div style="font-size:18px;font-weight:800;color:#0f172a;margin:6px 0;">{html.escape(preview["title"])}</div>'
                f'<div style="font-size:13px;color:#475569;">{html.escape(preview["description"])}</div>'
                f"</div>",
                unsafe_allow_html=True,
            )

    with tab_history:
        rows = db_fetchall(
            """
            SELECT id, topic_title, category, difficulty, duration_seconds, overall_score,
                   topic_json, notes, turns_json, evaluation_json, created_at
            FROM gd_sessions
            WHERE username = :u
            ORDER BY created_at DESC
            LIMIT 25
            """,
            {"u": username},
        )
        if not rows:
            st.info("No GD sessions recorded yet. Start your first mock GD above!")
        else:
            for r in rows:
                sid, title, cat, diff, dur, score, tjson, notes, turns_json, ev_json, _ = r
                score_badge = f"Score: {score}/100" if score is not None else "In Progress"
                col_info, col_act = st.columns([4, 1.3])
                with col_info:
                    st.markdown(
                        f'<div class="gd-card">'
                        f'<div style="font-size:15px;font-weight:800;color:#0f172a;">{html.escape(title)}</div>'
                        f'<div style="font-size:12px;color:#64748b;margin-top:4px;">{html.escape(cat)} • {html.escape(diff)} • {int(dur // 60)} mins • <strong>{score_badge}</strong></div>'
                        f"</div>",
                        unsafe_allow_html=True,
                    )
                with col_act:
                    if st.button("View Report" if ev_json else "Resume", key=f"gd_hist_{sid}", use_container_width=True):
                        st.session_state.gd_active_session = {
                            "id": sid,
                            "username": username,
                            "topic_title": title,
                            "category": cat,
                            "difficulty": diff,
                            "duration_seconds": dur,
                            "topic": json.loads(tjson) if tjson else {},
                            "notes": notes or "",
                            "turns": json.loads(turns_json) if turns_json else [],
                            "evaluation": json.loads(ev_json) if ev_json else None,
                        }
                        st.session_state.gd_stage = "report" if ev_json else "room"
                        st.session_state.gd_room_started_at = time.time()
                        st.rerun()


def _render_prep_view(db_exec: Callable) -> None:
    session = st.session_state.gd_active_session
    topic = session.get("topic") or {}
    think = topic.get("think_about_it") or {}

    elapsed = int(time.time() - st.session_state.get("gd_prep_started_at", time.time()))
    prep_left = max(0, 120 - elapsed)

    top_l, top_r1, top_r2 = st.columns([2.6, 0.9, 1.3])
    with top_l:
        components.html(
            f"""<div style="font-family:Inter,system-ui,sans-serif;background:#fff;border:1px solid #e2e8f0;border-radius:14px;padding:10px 16px;">
              <div style="display:flex;justify-content:space-between;align-items:center;">
                <div>
                  <div style="font-size:11px;font-weight:700;color:#64748b;text-transform:uppercase;">Preparation Time Remaining</div>
                  <div id="p-clk" style="font-size:24px;font-weight:900;color:#0f172a;font-family:monospace;">2:00</div>
                </div>
                <button id="p-btn" onclick="toggle()" style="padding:6px 12px;border-radius:8px;border:1px solid #cbd5e1;background:#f8fafc;font-size:12px;font-weight:700;cursor:pointer;">Pause</button>
              </div>
              <div style="width:100%;height:6px;background:#f1f5f9;border-radius:999px;overflow:hidden;margin-top:8px;">
                <div id="p-bar" style="height:100%;width:0%;background:#4f46e5;transition:width 1s linear;"></div>
              </div>
            </div>
            <script>
              let left = {prep_left}, running = true;
              function draw() {{
                const m = Math.floor(left / 60), s = left % 60;
                document.getElementById('p-clk').textContent = m + ':' + (s < 10 ? '0' : '') + s;
                document.getElementById('p-clk').style.color = left < 30 ? '#e11d48' : '#0f172a';
                document.getElementById('p-bar').style.width = Math.min(100, ((120 - left) / 120) * 100) + '%';
              }}
              function toggle() {{
                running = !running;
                document.getElementById('p-btn').textContent = running ? 'Pause' : 'Resume';
              }}
              draw();
              setInterval(() => {{ if (running && left > 0) {{ left -= 1; draw(); }} }}, 1000);
            </script>""",
            height=96,
        )
    with top_r1:
        if st.button("← Back", key="gd_prep_back", use_container_width=True):
            st.session_state.gd_stage = "setup"
            st.rerun()
    with top_r2:
        if st.button("Enter Discussion Room →", key="gd_enter_room", type="primary", use_container_width=True):
            session["notes"] = st.session_state.get(f"gd_notes_{session['id']}", session.get("notes", ""))
            if not session.get("turns"):
                now_str = datetime.now().strftime("%I:%M %p")
                session["turns"] = [
                    {
                        "id": "turn_0",
                        "speaker": "Rahul",
                        "is_ai": True,
                        "text": f'Hello everyone. We have gathered to discuss "{session["topic_title"]}". To set the stage, I propose we look at the practical implications on industry and workforce before evaluating long-term policy. Who would like to start?',
                        "timestamp": now_str,
                    }
                ]
                st.session_state.gd_autoplay_turn_id = "turn_0"
            _save_gd_session(db_exec, session)
            st.session_state.gd_stage = "room"
            st.session_state.gd_room_started_at = time.time()
            st.rerun()

    left, right = st.columns([1.35, 1])
    with left:
        advs = "".join(f"<li>{html.escape(str(x))}</li>" for x in (think.get("advantages") or ["Economic expansion & efficiency", "Strategic innovation"]))
        diss = "".join(f"<li>{html.escape(str(x))}</li>" for x in (think.get("disadvantages") or ["Implementation costs", "Regulatory friction"]))
        exs = "".join(
            f'<span style="font-size:12px;background:#ffffff;color:#312e81;padding:4px 10px;border-radius:10px;border:1px solid #c7d2fe;margin-right:6px;display:inline-block;margin-bottom:4px;">{html.escape(str(x))}</span>'
            for x in (think.get("examples") or [])
        )
        ex_block = (
            f'<div style="background:#eef2ff;border:1px solid #c7d2fe;border-radius:14px;padding:12px 14px;margin-top:10px;">'
            f'<div style="font-size:12px;font-weight:800;color:#312e81;margin-bottom:6px;">Cases & Real-World Examples</div>{exs}</div>'
            if exs else ""
        )
        st.markdown(
            f'<div class="gd-card">'
            f'<div style="margin-bottom:10px;">'
            f'<span style="font-size:11px;font-weight:700;padding:3px 10px;border-radius:999px;background:#eef2ff;color:#4338ca;margin-right:6px;">{html.escape(session["category"])}</span>'
            f'<span style="font-size:11px;font-weight:700;padding:3px 10px;border-radius:999px;background:#f1f5f9;color:#334155;margin-right:6px;">Difficulty: {html.escape(session["difficulty"])}</span>'
            f'<span style="font-size:11px;font-weight:700;padding:3px 10px;border-radius:999px;background:#ecfdf5;color:#047857;">3 AI Participants Ready</span>'
            f'</div><h2 style="font-size:22px;font-weight:800;color:#0f172a;margin:8px 0;">{html.escape(session["topic_title"])}</h2>'
            f'<p style="font-size:13px;color:#475569;line-height:1.5;">{html.escape(topic.get("description", ""))}</p>'
            f'<div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:12px;padding:12px 14px;margin:12px 0;">'
            f'<div style="font-size:11px;font-weight:800;color:#0f172a;text-transform:uppercase;">Background & Context</div>'
            f'<div style="font-size:13px;color:#475569;margin-top:4px;">{html.escape(topic.get("background_context", ""))}</div>'
            f'</div><div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;">'
            f'<div style="background:#ecfdf5;border:1px solid #a7f3d0;border-radius:12px;padding:12px;">'
            f'<div style="font-size:12px;font-weight:800;color:#065f46;margin-bottom:6px;">Strengths / Opportunities</div>'
            f'<ul style="font-size:12px;color:#064e3b;margin:0;padding-left:16px;">{advs}</ul></div>'
            f'<div style="background:#fff1f2;border:1px solid #fecdd3;border-radius:12px;padding:12px;">'
            f'<div style="font-size:12px;font-weight:800;color:#9f1239;margin-bottom:6px;">Challenges & Risks</div>'
            f'<ul style="font-size:12px;color:#881337;margin:0;padding-left:16px;">{diss}</ul></div>'
            f'</div>{ex_block}</div>',
            unsafe_allow_html=True,
        )

    with right:
        st.markdown("#### My Discussion Scratchpad")
        session["notes"] = st.text_area(
            "Notes",
            value=session.get("notes", ""),
            height=210,
            placeholder="• Opening hook:\n• Point 1 (Data / Real company example):\n• Point 2 (Counter-perspective):\n• Conclusion:",
            key=f"gd_notes_{session['id']}",
            label_visibility="collapsed",
        )
        st.markdown(
            '<div class="gd-hero" style="margin-top:10px;">'
            '<div style="font-size:11px;font-weight:800;color:#818cf8;text-transform:uppercase;">Top Evaluator Advice</div>'
            '<div style="font-size:16px;font-weight:800;margin:4px 0 8px 0;">How to Score High in This Round</div>'
            '<ul style="font-size:12px;color:#cbd5e1;padding-left:16px;margin:0;line-height:1.6;">'
            "<li><strong>Initiate or Bridge:</strong> Enter early or build directly on what a peer said.</li>"
            "<li><strong>Back with Examples:</strong> Cite a real company case or metric in every turn.</li>"
            "<li><strong>Disagree Respectfully:</strong> Acknowledge the speaker before pivoting.</li>"
            "</ul></div>",
            unsafe_allow_html=True,
        )


def _submit_student_and_ai_turn(
    session: dict,
    student_text: str,
    student_name: str,
    db_exec: Callable,
    api_key: str,
    model: str,
) -> None:
    """Append the student turn + AI peer response and trigger autoplay TTS."""
    turns = session.get("turns") or []
    turns.append(
        {
            "id": f"turn_{len(turns)}_{int(time.time() * 1000)}",
            "speaker": "Student",
            "is_ai": False,
            "text": student_text.strip(),
            "timestamp": datetime.now().strftime("%I:%M %p"),
        }
    )
    ai_reply = _generate_ai_turn(session["topic_title"], student_name, student_text.strip(), turns, api_key, model)
    ai_id = f"turn_{len(turns)}_{int(time.time() * 1000)}"
    turns.append(
        {
            "id": ai_id,
            "speaker": ai_reply["speaker"],
            "is_ai": True,
            "text": ai_reply["text"],
            "timestamp": datetime.now().strftime("%I:%M %p"),
        }
    )
    session["turns"] = turns
    st.session_state.gd_autoplay_turn_id = ai_id
    _save_gd_session(db_exec, session)


@st.fragment
def _render_room_view(db_exec: Callable, profile: dict, student_name: str, api_key: str, model: str) -> None:
    session = st.session_state.gd_active_session
    turns = session.get("turns") or []

    hdr_l, hdr_voice, hdr_notes, hdr_end = st.columns([3.2, 1, 1, 1.3])
    with hdr_l:
        st.markdown(
            f'<div class="gd-room-shell" style="padding:12px 16px;margin-bottom:6px;">'
            f'<span style="font-size:11px;font-weight:700;padding:2px 8px;border-radius:999px;background:rgba(99,102,241,0.25);color:#a5b4fc;">{html.escape(session["category"])}</span> '
            f'<span style="font-size:11px;color:#94a3b8;">Live GD Session</span>'
            f'<div style="font-size:17px;font-weight:800;color:#ffffff;margin-top:4px;">{html.escape(session["topic_title"])}</div>'
            f"</div>",
            unsafe_allow_html=True,
        )
    with hdr_voice:
        voice_on = st.toggle("🔊 AI Voice", value=st.session_state.get("gd_voice_on", True), key="gd_voice_toggle")
        st.session_state.gd_voice_on = voice_on
    with hdr_notes:
        show_notes = st.toggle("📝 Notes", value=False, key="gd_room_notes_toggle")
    with hdr_end:
        if st.button("Conclude Round", key="gd_conclude_btn", type="primary", use_container_width=True):
            with st.spinner("Synthesizing Evaluation Report..."):
                session["evaluation"] = _evaluate_gd_session(session, turns, profile, student_name, api_key, model)
                _save_gd_session(db_exec, session)
                st.session_state.gd_stage = "report"
                st.rerun(scope="app")

    last_ai_turn = next((t for t in reversed(turns) if t.get("is_ai")), None)
    should_autoplay = bool(
        last_ai_turn and st.session_state.get("gd_autoplay_turn_id") == last_ai_turn["id"]
    )
    if should_autoplay:
        st.session_state.gd_autoplay_turn_id = None

    _render_live_stage_component(
        last_ai_turn,
        voice_on,
        should_autoplay,
        int(session.get("duration_seconds", 480)),
        st.session_state.get("gd_room_started_at", time.time()),
    )

    if show_notes:
        st.info(session.get("notes") or "No preparation notes saved.")

    # Live Transcript
    bubbles = []
    for t in turns:
        sp = t["speaker"]
        pinfo = PARTICIPANTS.get(sp, PARTICIPANTS["Rahul"])
        if t.get("is_ai", True):
            bubbles.append(
                f'<div style="display:flex;gap:10px;margin-bottom:12px;align-items:flex-start;">'
                f'<div style="width:32px;height:32px;border-radius:10px;background:{pinfo["gradient"]};color:#fff;font-weight:800;font-size:12px;display:flex;align-items:center;justify-content:center;flex-shrink:0;">{html.escape(sp[0])}</div>'
                f'<div style="background:#1e293b;border:1px solid #334155;border-radius:14px;padding:10px 14px;max-width:82%;">'
                f'<div style="font-size:11px;color:#94a3b8;margin-bottom:3px;"><strong>{html.escape(sp)}</strong> • {html.escape(t.get("timestamp", ""))}</div>'
                f'<div style="font-size:13px;color:#e2e8f0;line-height:1.5;">{html.escape(t["text"])}</div>'
                f"</div></div>"
            )
        else:
            bubbles.append(
                f'<div style="display:flex;gap:10px;margin-bottom:12px;justify-content:flex-end;align-items:flex-start;">'
                f'<div style="background:#4f46e5;border-radius:14px;padding:10px 14px;max-width:82%;">'
                f'<div style="font-size:11px;color:#c7d2fe;margin-bottom:3px;"><strong>You</strong> • {html.escape(t.get("timestamp", ""))}</div>'
                f'<div style="font-size:13px;color:#ffffff;line-height:1.5;">{html.escape(t["text"])}</div>'
                f"</div></div>"
            )

    st.markdown(
        f'<div class="gd-room-shell" style="max-height:380px;overflow-y:auto;">{"".join(bubbles)}</div>',
        unsafe_allow_html=True,
    )

    # Fast Text Turn + Optional Mic Input + AI Peer Debate
    with st.form(key=f"gd_turn_form_{session['id']}", clear_on_submit=True):
        in_col, send_col = st.columns([5, 1.3])
        with in_col:
            user_speech = st.text_input(
                "Your argument",
                placeholder="Type your point or counter-argument and press Enter...",
                label_visibility="collapsed",
            )
        with send_col:
            submitted = st.form_submit_button("Send Turn", type="primary", use_container_width=True)

    if submitted and user_speech.strip():
        with st.spinner("AI peers are responding..."):
            _submit_student_and_ai_turn(session, user_speech, student_name, db_exec, api_key, model)
        st.rerun()

    c_mic, c_ai = st.columns([1.6, 1.2])
    with c_mic:
        if api_key and hasattr(st, "audio_input"):
            audio_val = st.audio_input("🎤 Or speak your turn (Mic)", key=f"gd_mic_{session['id']}_{len(turns)}")
            if audio_val is not None:
                with st.spinner("Transcribing your speech & generating AI response..."):
                    spoken = _transcribe_audio_with_gemini(audio_val.getvalue(), api_key, model)
                if spoken:
                    _submit_student_and_ai_turn(session, spoken, student_name, db_exec, api_key, model)
                    st.rerun()
                else:
                    st.warning("Could not hear speech clearly — please try speaking again or type your point above.")
    with c_ai:
        if st.button("Let AI Peers Continue Discussion", key="gd_ai_continue", use_container_width=True):
            with st.spinner("AI peers are debating..."):
                ai_reply = _generate_ai_turn(session["topic_title"], student_name, "", turns, api_key, model)
                ai_id = f"turn_{len(turns)}_{int(time.time() * 1000)}"
                turns.append(
                    {
                        "id": ai_id,
                        "speaker": ai_reply["speaker"],
                        "is_ai": True,
                        "text": ai_reply["text"],
                        "timestamp": datetime.now().strftime("%I:%M %p"),
                    }
                )
                session["turns"] = turns
                st.session_state.gd_autoplay_turn_id = ai_id
                _save_gd_session(db_exec, session)
            st.rerun()


def _render_report_view() -> None:
    session = st.session_state.gd_active_session
    ev = session.get("evaluation") or {}
    score = int(ev.get("overall_score", 20))
    badge = (
        "Top 5% Placement Ready"
        if score >= 85
        else "Strong Candidate"
        if score >= 70
        else "Developing"
        if score >= 50
        else "Needs Significant Practice"
    )

    st.markdown(
        f'<div class="gd-hero" style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:16px;">'
        f'<div>'
        f'<span style="font-size:11px;font-weight:800;padding:4px 10px;border-radius:999px;background:rgba(6,182,212,0.2);color:#67e8f9;">🏆 {badge}</span>'
        f'<h2 style="font-size:24px;font-weight:800;color:#ffffff;margin:8px 0 4px 0;">Group Discussion Performance Report</h2>'
        f'<div style="font-size:13px;color:#cbd5e1;">Topic: "{html.escape(session["topic_title"])}"</div>'
        f'</div>'
        f'<div style="background:rgba(255,255,255,0.1);border:1px solid rgba(255,255,255,0.18);border-radius:16px;padding:14px 24px;text-align:center;">'
        f'<div style="font-size:11px;color:#cbd5e1;text-transform:uppercase;font-weight:700;">Overall Score</div>'
        f'<div style="font-size:38px;font-weight:900;color:#67e8f9;font-family:monospace;">{score}</div>'
        f'<div style="font-size:11px;color:#cbd5e1;">out of 100</div>'
        f'</div></div>',
        unsafe_allow_html=True,
    )

    dims = [
        ("Communication", ev.get("communication_score", score), "#4f46e5"),
        ("Content & Logic", ev.get("content_score", score), "#06b6d4"),
        ("Confidence", ev.get("confidence_score", score), "#10b981"),
        ("Leadership", ev.get("leadership_score", score), "#f59e0b"),
    ]
    d_cols = st.columns(4)
    for col, (label, val, color) in zip(d_cols, dims):
        with col:
            st.markdown(
                f'<div class="gd-card">'
                f'<div style="font-size:11px;font-weight:700;color:#64748b;text-transform:uppercase;">{label}</div>'
                f'<div style="font-size:24px;font-weight:900;color:#0f172a;font-family:monospace;margin:4px 0;">{int(val)}%</div>'
                f'<div style="width:100%;height:6px;background:#f1f5f9;border-radius:999px;overflow:hidden;">'
                f'<div style="width:{min(100, max(0, int(val)))}%;height:100%;background:{color};"></div>'
                f"</div></div>",
                unsafe_allow_html=True,
            )

    r_col, sw_col = st.columns([1.05, 1.35])
    with r_col:
        st.markdown(
            f'<div class="gd-card" style="text-align:center;">'
            f'<div style="font-size:13px;font-weight:800;color:#0f172a;text-transform:uppercase;margin-bottom:8px;">8-Dimension Skill Radar</div>'
            f'{_render_radar_svg(ev)}</div>',
            unsafe_allow_html=True,
        )
    with sw_col:
        s_items = "".join(
            f'<li style="background:#ecfdf5;border:1px solid #a7f3d0;padding:8px 12px;border-radius:10px;margin-bottom:6px;color:#065f46;font-size:13px;">✓ {html.escape(str(s))}</li>'
            for s in (ev.get("strengths") or [])
        )
        w_items = "".join(
            f'<li style="background:#fffbeb;border:1px solid #fde68a;padding:8px 12px;border-radius:10px;margin-bottom:6px;color:#92400e;font-size:13px;">⚠ {html.escape(str(w))}</li>'
            for w in (ev.get("weaknesses") or [])
        )
        st.markdown(
            f'<div class="gd-card"><div style="font-size:13px;font-weight:800;color:#0f172a;text-transform:uppercase;margin-bottom:8px;">Key Strengths Observed</div>'
            f'<ul style="list-style:none;padding:0;margin:0;">{s_items}</ul></div>'
            f'<div class="gd-card"><div style="font-size:13px;font-weight:800;color:#0f172a;text-transform:uppercase;margin-bottom:8px;">Actionable Areas to Improve</div>'
            f'<ul style="list-style:none;padding:0;margin:0;">{w_items}</ul></div>',
            unsafe_allow_html=True,
        )

    if ev.get("specific_feedback"):
        st.markdown("#### Speech Breakdown & Personalized Analysis")
        for fb in ev["specific_feedback"]:
            st.markdown(
                f'<div class="gd-card">'
                f'<div style="font-size:11px;font-weight:700;color:#64748b;text-transform:uppercase;">What You Said</div>'
                f'<div style="font-style:italic;color:#0f172a;border-left:3px solid #6366f1;padding-left:10px;margin:6px 0 10px 0;">"{html.escape(str(fb.get("student_quote", "")))}"</div>'
                f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;">'
                f'<div style="background:#fff1f2;padding:10px;border-radius:10px;font-size:12px;color:#881337;"><strong>Evaluator Assessment:</strong><br>{html.escape(str(fb.get("problem", "")))}</div>'
                f'<div style="background:#eef2ff;padding:10px;border-radius:10px;font-size:12px;color:#312e81;"><strong>Better Way to Say It:</strong><br>{html.escape(str(fb.get("spoken_example") or fb.get("better_approach", "")))}</div>'
                f"</div></div>",
                unsafe_allow_html=True,
            )

    with st.expander("Facts You Could Have Used, Sample Arguments & Improvement Plan"):
        if ev.get("behavior_summary"):
            st.write(f"**Group Dynamics:** {ev['behavior_summary']}")
        for fact in ev.get("facts_could_have_used") or []:
            st.markdown(f"- **Fact:** {fact.get('fact', '')} — *How to say it:* \"{fact.get('how_to_introduce', '')}\"")
        for arg in ev.get("better_arguments") or []:
            st.markdown(f"- **{arg.get('topic_aspect', 'Argument')}:** {arg.get('natural_speech', arg.get('point', ''))}")
        for wk in ev.get("improvement_plan") or []:
            st.markdown(f"- **Week {wk.get('week', '')} ({wk.get('focus_area', '')}):** {wk.get('goal', '')} — *{wk.get('practice_tip', '')}*")

    b1, b2 = st.columns(2)
    with b1:
        if st.button("← Back to GD Hub & History", key="gd_rep_hub", use_container_width=True):
            st.session_state.gd_stage = "setup"
            st.rerun()
    with b2:
        if st.button("Start New GD Practice", key="gd_rep_new", type="primary", use_container_width=True):
            st.session_state.gd_stage = "setup"
            st.session_state.pop("gd_active_session", None)
            st.rerun()


def render_gd_preparation(
    username: str,
    profile: dict,
    db_exec: Callable,
    db_fetchall: Callable,
    sec_fn: Callable,
) -> None:
    """Render the complete native GD Preparation & AI Practice flow inside Streamlit."""
    ensure_gd_schema(db_exec)
    _render_gd_css()

    api_key, model = _get_gemini_config(sec_fn)
    student_name = profile.get("name") or username

    if "gd_stage" not in st.session_state or not st.session_state.get("gd_active_session"):
        st.session_state.gd_stage = "setup"

    stage = st.session_state.gd_stage
    if stage == "prep":
        _render_prep_view(db_exec)
    elif stage == "room":
        _render_room_view(db_exec, profile, student_name, api_key, model)
    elif stage == "report":
        _render_report_view()
    else:
        _render_setup_view(username, profile, db_exec, db_fetchall, api_key, model)
