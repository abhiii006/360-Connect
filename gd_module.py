"""Built-in GD Preparation & AI Practice module for 360 Connect."""

from __future__ import annotations

import html
import json
import os
import random
import re
import time
import uuid
from datetime import datetime
from typing import Any, Callable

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
    },
    {
        "id": "Field Based",
        "title": "Field Based",
        "description": "Topic specialized for your specific engineering or business branch.",
        "badge": "Domain Specific",
        "accent": "#6366f1",
    },
    {
        "id": "Company Based",
        "title": "Company Based",
        "description": "Topics frequently tested in tier-1 corporate & MNC recruitment.",
        "badge": "Placement Focus",
        "accent": "#8b5cf6",
    },
    {
        "id": "Previously Asked",
        "title": "Previously Asked",
        "description": "Verified real GD topics from top IIMs, engineering, and tech interviews.",
        "badge": "Real Archives",
        "accent": "#10b981",
    },
    {
        "id": "Current Affairs",
        "title": "Current Affairs",
        "description": "National and global developments in economy, policy, and geopolitics.",
        "badge": "Global Trends",
        "accent": "#f59e0b",
    },
    {
        "id": "Abstract",
        "title": "Abstract",
        "description": "Lateral thinking, creative metaphors, and ambiguous leadership scenarios.",
        "badge": "Lateral Thinking",
        "accent": "#ec4899",
    },
    {
        "id": "Random",
        "title": "Random",
        "description": "Surprise realistic group discussion to test your spontaneous reflexes.",
        "badge": "Simulate Surprise",
        "accent": "#7c3aed",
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
    },
    "Rahul": {
        "name": "Rahul",
        "role": "The Practical Thinker",
        "badge": "Business & Strategy",
        "gradient": "linear-gradient(135deg, #2563eb, #4338ca)",
        "pitch": 1.0,
    },
    "Priya": {
        "name": "Priya",
        "role": "The Sharp Questioner",
        "badge": "Critical & Ethical",
        "gradient": "linear-gradient(135deg, #ec4899, #be123c)",
        "pitch": 1.15,
    },
    "Arjun": {
        "name": "Arjun",
        "role": "The Facts Guy",
        "badge": "Data & Systems",
        "gradient": "linear-gradient(135deg, #10b981, #0f766e)",
        "pitch": 0.92,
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
            "counterarguments": [
                "Every historical industrial shift created more downstream jobs than it destroyed."
            ],
            "real_world_impact": [
                "College curricula reform and industry reskilling demands."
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
            "counterarguments": [
                "Office presence does not automatically equate to productive output."
            ],
            "real_world_impact": [
                "Urban real estate shifts, talent mobility, and mental wellness."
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
            "counterarguments": [
                "Closed models often retain an edge due to proprietary data and massive clusters."
            ],
            "real_world_impact": [
                "National AI sovereignty and open scientific research."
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
            "counterarguments": [
                "Ad revenue and high-margin non-grocery items can turn quick commerce profitable."
            ],
            "real_world_impact": [
                "Urban logistics transformation and gig economy labor welfare."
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
            "counterarguments": [
                "Natural monopolies in digital tech often provide superior free consumer services."
            ],
            "real_world_impact": [
                "Capital allocation in venture capital and startup exits."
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
            "counterarguments": [
                "Companies that focus ruthlessly on profit create jobs and taxes that solve societal challenges."
            ],
            "real_world_impact": [
                "Corporate ethics, global carbon targets, and consumer trust."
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
            "counterarguments": [
                "Affordable baseload energy must precede decarbonization to lift populations out of poverty."
            ],
            "real_world_impact": [
                "Global climate resilience and energy security."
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
            "counterarguments": [
                "Digital literacy and cryptographic provenance (C2PA) are more effective than bans."
            ],
            "real_world_impact": [
                "Public trust in journalism and societal cohesion."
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
            "counterarguments": [
                "Every tool that reduced labor shifted creativity to higher, more complex domains."
            ],
            "real_world_impact": [
                "Cognitive development in youth and creative industries."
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
            "counterarguments": [
                "Authority compels compliance, but only authentic leadership inspires exceptional performance."
            ],
            "real_world_impact": [
                "Organizational agility, corporate governance, and team velocity."
            ],
        },
    },
]


def ensure_gd_schema(db_exec: Callable) -> None:
    """Create the gd_sessions table if it does not already exist."""
    db_exec(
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


def _get_gemini_config(sec_fn: Callable) -> tuple[str, str]:
    """Resolve GEMINI_API_KEY and GEMINI_MODEL from secrets, env, or local .env."""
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

    return (key or "").strip(), (model or "gemini-2.5-flash").strip()


def _call_gemini_json(prompt: str, api_key: str, model: str, timeout: int = 12) -> dict | None:
    """Call the Gemini REST API and parse JSON response cleanly."""
    if not api_key:
        return None
    models_to_try = [model] if model == "gemini-2.5-flash" else [model, "gemini-2.5-flash"]
    for m in models_to_try:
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
                return parsed
        except Exception:
            continue
    return None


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
Generate a fresh, provocative, open-ended Group Discussion (GD) topic for a candidate with this profile:
- Category: {category}
- Difficulty: {difficulty}
- Department/Branch: {profile.get('department') or 'Engineering / Management'}
- Target/Current Company: {profile.get('company') or 'Top MNC / Tech'}
- Topics already used (DO NOT REPEAT): {json.dumps(previous_titles[-10:])}

Return ONLY a valid JSON object matching this exact schema:
{{
  "title": "A provocative, open-ended question or statement for group discussion",
  "category": "{category}",
  "difficulty": "{difficulty}",
  "description": "1-2 sentence overview explaining why this topic is crucial for group evaluation",
  "background_context": "2-3 sentences of background facts/market context to set the stage",
  "think_about_it": {{
    "advantages": ["2 key points in favor or key opportunity"],
    "disadvantages": ["2 key risks, costs or downsides"],
    "examples": ["2 real-world industry or historical cases"],
    "counterarguments": ["1 sharp counter-perspective"],
    "real_world_impact": ["Broader socioeconomic or organizational impact"]
  }}
}}"""
        parsed = _call_gemini_json(prompt, api_key, model, timeout=10)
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
            directive = f"""SCENARIO: The human candidate ({student_name}) just spoke.
CANDIDATE'S STATEMENT: "{student_speech}"
YOUR INSTRUCTIONS:
1. Deconstruct what {student_name} said and identify their key assumption.
2. Directly address their point with topic-specific facts, real companies, or data.
3. Choose one candidate (Rahul, Priya, or Arjun) who has NOT spoken in the last turn."""
        else:
            directive = f"""SCENARIO: The human candidate ({student_name}) is currently listening.
The AI candidates are actively debating among themselves.
LAST PARTICIPANT: {last_turn['speaker']} said: "{last_turn['text']}"
YOUR INSTRUCTIONS:
1. Choose a DIFFERENT candidate from {last_turn['speaker']} (from Rahul, Priya, Arjun).
2. Directly respond to {last_turn['speaker']}'s point and introduce a fresh example or statistic on "{topic_title}"."""

        prompt = f"""You are controlling AI participants in a realistic campus placement Group Discussion.
TOPIC: "{topic_title}"

{directive}

RECENT DISCUSSION TRANSCRIPT:
{history_summary or 'The discussion has just initiated.'}

CORE RULES:
1. Stay 100% bound to "{topic_title}" with concrete real-world examples.
2. Keep it conversational and sharp: 35 to 50 words max.
3. No robotic openers like "That's a great point" or "As an AI".

Return ONLY valid JSON:
{{
  "speakerName": "Rahul" | "Priya" | "Arjun",
  "intent": "agree_expand" | "challenge" | "add_data" | "introduce_perspective" | "summarize_bridge",
  "responseTranscript": "Natural spoken turn (35-50 words)"
}}"""
        parsed = _call_gemini_json(prompt, api_key, model, timeout=8)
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
            "the core friction is switching cost and capital expenditure. Mid-sized firms can't absorb that risk without clear two-quarter ROI."
        )
    elif fallback_speaker == "Priya":
        text = (
            f"I'd push back slightly on {first_name}'s point about {snippet}. When we stress-test \"{topic_title}\" "
            "against real compliance rules and human incentives, the execution hurdles become far sharper than they look on paper."
        )
    else:
        text = (
            f"Adding data to {first_name}'s argument on {snippet} — industry benchmarks around \"{topic_title}\" "
            "show roughly 60% of pilot programs stall during scaling because teams underestimate integration and governance overhead."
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
Analyze this complete transcript and produce an objective evaluation.

GD DETAILS:
- Topic: "{session['topic_title']}"
- Category: {session['category']}
- Difficulty: {session['difficulty']}
- Candidate: {student_name}
- Department: {profile.get('department') or 'Engineering / Management'}
- Candidate Turns: {len(student_turns)}
- Candidate Word Count: {word_count}

TRANSCRIPT:
{transcript or 'No turns recorded.'}

SCORING RUBRIC:
- If Candidate Word Count is 0: overall_score MUST be 15-28; leadership/initiative 10-20.
- Under 30 words: 35-52.
- 30-80 words: 55-68.
- 80-160 words: 70-84.
- >160 words with strong arguments & examples: 85-95.

Return ONLY valid JSON:
{{
  "overall_score": 0,
  "content_score": 0,
  "communication_score": 0,
  "confidence_score": 0,
  "leadership_score": 0,
  "strengths": ["3 distinct strengths"],
  "weaknesses": ["3 distinct improvements"],
  "specific_feedback": [
    {{
      "student_quote": "Direct quote or note if silent",
      "problem": "Why it fell short",
      "better_approach": "Strategic recommendation",
      "spoken_example": "Natural better phrasing"
    }}
  ],
  "facts_could_have_used": [
    {{
      "fact": "Concrete fact or metric",
      "context": "Why it fits this topic",
      "how_to_introduce": "How to say it naturally"
    }}
  ],
  "better_arguments": [
    {{
      "topic_aspect": "Aspect",
      "point": "Clear stance",
      "reason": "Rationale",
      "example": "Case study",
      "natural_speech": "50-word spoken version"
    }}
  ],
  "behavior_summary": "2-3 sentences evaluating group dynamics",
  "improvement_plan": [
    {{"week": 1, "focus_area": "Focus", "goal": "Goal", "practice_tip": "Daily tip"}}
  ]
}}"""
        parsed = _call_gemini_json(prompt, api_key, model, timeout=12)
        if parsed and isinstance(parsed.get("overall_score"), (int, float)):
            overall = max(0, min(100, int(round(parsed["overall_score"]))))
            return {
                "overall_score": overall,
                "content_score": max(0, min(100, int(round(parsed.get("content_score", overall))))),
                "communication_score": max(0, min(100, int(round(parsed.get("communication_score", overall))))),
                "confidence_score": max(0, min(100, int(round(parsed.get("confidence_score", overall))))),
                "leadership_score": max(0, min(100, int(round(parsed.get("leadership_score", max(10, overall - 8)))))),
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
            "overall_score": 22,
            "content_score": 15,
            "communication_score": 20,
            "confidence_score": 15,
            "leadership_score": 10,
            "strengths": ["Joined the GD room and observed peer arguments"],
            "weaknesses": [
                "Did not submit any speaking turns during the discussion",
                "Remaining silent in campus GDs typically leads to elimination",
                "Aim to enter within the first 60 seconds with a structured point",
            ],
            "specific_feedback": [
                {
                    "student_quote": "No speaking turns recorded",
                    "problem": "You stayed silent throughout this GD round.",
                    "better_approach": "Open early by framing two practical dimensions of the topic.",
                    "spoken_example": f'To frame "{session["topic_title"]}", let us weigh immediate execution feasibility alongside long-term impact.',
                }
            ],
            "facts_could_have_used": [
                {
                    "fact": "Industry benchmarks give immediate credibility to opening arguments.",
                    "context": "Helps anchor your stance early.",
                    "how_to_introduce": "Looking at recent industry adoption data, over 60% of firms face execution bottlenecks here.",
                }
            ],
            "better_arguments": [],
            "behavior_summary": "Candidate did not speak during this round. Active participation is essential.",
            "improvement_plan": [
                {"week": 1, "focus_area": "Overcoming Hesitation", "goal": "Speak within 60 seconds", "practice_tip": "Practice 20-second opening hooks daily."}
            ],
            "word_count": 0,
            "turns_count": 0,
            "estimated_wpm": 0,
            "fillers_count": 0,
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
        "specific_feedback": [
            {
                "student_quote": student_turns[0].get("text", ""),
                "problem": "Could be strengthened with a concrete company example or statistic.",
                "better_approach": "Anchor your point with a measurable industry benchmark.",
                "spoken_example": f'Building on "{session["topic_title"]}", enterprise data shows structured execution matters more than hype.',
            }
        ],
        "facts_could_have_used": [
            {
                "fact": "World Economic Forum Future of Jobs reports highlight rapid role transformation over outright replacement.",
                "context": "Supports nuanced balanced arguments.",
                "how_to_introduce": "If we look at WEF Future of Jobs data, net transitions reward continuous reskilling.",
            }
        ],
        "better_arguments": [
            {
                "topic_aspect": "Balanced Execution",
                "point": "Sustainable outcomes require balancing innovation speed with governance.",
                "reason": "Unchecked rollouts create compliance and operational bottlenecks.",
                "example": "Leading tech firms pair pilot sprints with clear guardrails.",
                "natural_speech": "Innovation works best with guardrails. Leading firms run fast pilots while tracking measurable ROI and workforce readiness.",
            }
        ],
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


def _speak_browser_tts(text: str, pitch: float = 1.0) -> None:
    """Trigger browser Web Speech API synthesis silently via a 0px component."""
    safe_json = json.dumps(text)
    components.html(
        f"""<script>
        (function() {{
            try {{
                if (window.parent && window.parent.speechSynthesis) {{
                    window.parent.speechSynthesis.cancel();
                    const u = new window.parent.SpeechSynthesisUtterance({safe_json});
                    u.rate = 1.02;
                    u.pitch = {pitch};
                    window.parent.speechSynthesis.speak(u);
                }} else if (window.speechSynthesis) {{
                    window.speechSynthesis.cancel();
                    const u = new SpeechSynthesisUtterance({safe_json});
                    u.rate = 1.02;
                    u.pitch = {pitch};
                    window.speechSynthesis.speak(u);
                }}
            }} catch (e) {{}}
        }})();
        </script>""",
        height=0,
    )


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
            padding: 22px 26px;
            border-radius: 16px;
            color: #ffffff;
            margin-bottom: 18px;
            box-shadow: 0 10px 24px -6px rgba(30, 27, 75, 0.25);
        }
        .gd-card {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 16px;
            padding: 18px 20px;
            box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
            margin-bottom: 12px;
        }
        .gd-room-shell {
            background: #0f172a;
            border: 1px solid #1e293b;
            border-radius: 18px;
            padding: 18px 20px;
            color: #f8fafc;
            margin-bottom: 14px;
        }
        .gd-participant-card {
            background: #1e293b;
            border: 1px solid #334155;
            border-radius: 14px;
            padding: 12px 14px;
            color: #f8fafc;
        }
        .gd-participant-active {
            background: #1e293b;
            border: 1.5px solid #22d3ee;
            box-shadow: 0 0 14px rgba(34, 211, 238, 0.22);
            border-radius: 14px;
            padding: 12px 14px;
            color: #f8fafc;
        }
        </style>""",
        unsafe_allow_html=True,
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
        '<div style="font-size:14px;color:#c7d2fe;">Simulate realistic placement Group Discussions with AI peers (Rahul, Priya & Arjun) and get an instant evaluator report.</div>'
        "</div>",
        unsafe_allow_html=True,
    )

    tab_new, tab_history = st.tabs(["Start New GD Practice", "Past Sessions History"])

    with tab_new:
        col_left, col_right = st.columns([1.3, 1])

        with col_left:
            st.markdown("#### 1. Select Topic Category")
            cat_labels = [c["id"] for c in CATEGORIES]
            selected_cat = st.radio(
                "Category",
                cat_labels,
                index=0,
                horizontal=True,
                key="gd_cfg_cat",
                label_visibility="collapsed",
            )
            cat_meta = next(c for c in CATEGORIES if c["id"] == selected_cat)
            st.markdown(
                f'<div class="gd-card" style="border-left:4px solid {cat_meta["accent"]};">'
                f'<div style="display:flex;justify-content:space-between;align-items:center;">'
                f'<strong style="color:#0f172a;font-size:15px;">{html.escape(cat_meta["title"])}</strong>'
                f'<span style="font-size:11px;font-weight:700;padding:2px 8px;border-radius:999px;background:#eef2ff;color:#4338ca;">{html.escape(cat_meta["badge"])}</span>'
                f'</div><div style="font-size:13px;color:#475569;margin-top:4px;">{html.escape(cat_meta["description"])}</div>'
                f"</div>",
                unsafe_allow_html=True,
            )

        with col_right:
            st.markdown("#### 2. Difficulty & Duration")
            diff_options = [d["id"] for d in DIFFICULTIES]
            selected_diff = st.selectbox("Difficulty", diff_options, index=1, key="gd_cfg_diff")
            dur_options = {d["label"] + f' ({d["tag"]})': d["minutes"] for d in DURATIONS}
            selected_dur_label = st.selectbox("Round Duration", list(dur_options.keys()), index=1, key="gd_cfg_dur")
            selected_mins = dur_options[selected_dur_label]

        c_gen, c_go = st.columns(2)
        with c_gen:
            if st.button("Generate Topic Preview", key="gd_btn_preview", use_container_width=True):
                with st.spinner("Generating tailored GD topic..."):
                    prev_rows = db_fetchall(
                        "SELECT topic_title FROM gd_sessions WHERE username=:u ORDER BY created_at DESC LIMIT 10",
                        {"u": username},
                    )
                    prev_titles = [r[0] for r in prev_rows] if prev_rows else []
                    st.session_state.gd_preview_topic = _generate_gd_topic(
                        selected_cat, selected_diff, profile, prev_titles, api_key, model
                    )

        with c_go:
            if st.button("Start Preparation Room →", key="gd_btn_start", type="primary", use_container_width=True):
                topic = st.session_state.get("gd_preview_topic")
                if not topic or topic.get("category") != selected_cat or topic.get("difficulty") != selected_diff:
                    with st.spinner("Creating GD session..."):
                        prev_rows = db_fetchall(
                            "SELECT topic_title FROM gd_sessions WHERE username=:u ORDER BY created_at DESC LIMIT 10",
                            {"u": username},
                        )
                        prev_titles = [r[0] for r in prev_rows] if prev_rows else []
                        topic = _generate_gd_topic(
                            selected_cat, selected_diff, profile, prev_titles, api_key, model
                        )

                sid = f"gd_{uuid.uuid4().hex[:12]}"
                session_obj = {
                    "id": sid,
                    "username": username,
                    "topic_title": topic["title"],
                    "category": topic["category"],
                    "difficulty": topic["difficulty"],
                    "duration_seconds": selected_mins * 60,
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
                f'<div class="gd-card" style="border-left:4px solid #4f46e5;">'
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
                sid, title, cat, diff, dur, score, tjson, notes, turns_json, ev_json, created = r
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
                    btn_label = "View Report" if ev_json else "Resume"
                    if st.button(btn_label, key=f"gd_hist_{sid}", use_container_width=True):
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


def _render_prep_view(db_exec: Callable, student_name: str) -> None:
    session = st.session_state.gd_active_session
    topic = session.get("topic") or {}
    think = topic.get("think_about_it") or {}

    elapsed = int(time.time() - st.session_state.get("gd_prep_started_at", time.time()))
    prep_left = max(0, 120 - elapsed)
    mins, secs = divmod(prep_left, 60)

    top_l, top_r1, top_r2 = st.columns([2.5, 1, 1.3])
    with top_l:
        st.markdown(
            f'<div class="gd-card" style="padding:12px 16px;">'
            f'<div style="font-size:11px;font-weight:700;color:#64748b;text-transform:uppercase;">Preparation Time Remaining</div>'
            f'<div style="font-size:24px;font-weight:800;color:#0f172a;font-family:monospace;">{mins}:{secs:02d} <span style="font-size:12px;color:#94a3b8;">/ 2:00</span></div>'
            f"</div>",
            unsafe_allow_html=True,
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
                st.session_state.gd_last_spoken_id = "turn_0"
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
            f"</div>"
            f'<h2 style="font-size:22px;font-weight:800;color:#0f172a;margin:8px 0;">{html.escape(session["topic_title"])}</h2>'
            f'<p style="font-size:13px;color:#475569;line-height:1.5;">{html.escape(topic.get("description", ""))}</p>'
            f'<div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:12px;padding:12px 14px;margin:12px 0;">'
            f'<div style="font-size:11px;font-weight:800;color:#0f172a;text-transform:uppercase;">Background & Context</div>'
            f'<div style="font-size:13px;color:#475569;margin-top:4px;">{html.escape(topic.get("background_context", ""))}</div>'
            f"</div>"
            f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;">'
            f'<div style="background:#ecfdf5;border:1px solid #a7f3d0;border-radius:12px;padding:12px;">'
            f'<div style="font-size:12px;font-weight:800;color:#065f46;margin-bottom:6px;">Strengths / Opportunities</div>'
            f'<ul style="font-size:12px;color:#064e3b;margin:0;padding-left:16px;">{advs}</ul></div>'
            f'<div style="background:#fff1f2;border:1px solid #fecdd3;border-radius:12px;padding:12px;">'
            f'<div style="font-size:12px;font-weight:800;color:#9f1239;margin-bottom:6px;">Challenges & Risks</div>'
            f'<ul style="font-size:12px;color:#881337;margin:0;padding-left:16px;">{diss}</ul></div>'
            f"</div>{ex_block}</div>",
            unsafe_allow_html=True,
        )

    with right:
        st.markdown("#### My Discussion Scratchpad")
        notes_val = st.text_area(
            "Notes",
            value=session.get("notes", ""),
            height=210,
            placeholder="• Opening hook:\n• Point 1 (Data / Real company example):\n• Point 2 (Counter-perspective):\n• Conclusion:",
            key=f"gd_notes_{session['id']}",
            label_visibility="collapsed",
        )
        session["notes"] = notes_val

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


def _render_room_view(db_exec: Callable, profile: dict, student_name: str, api_key: str, model: str) -> None:
    session = st.session_state.gd_active_session
    turns = session.get("turns") or []

    elapsed = int(time.time() - st.session_state.get("gd_room_started_at", time.time()))
    time_left = max(0, int(session.get("duration_seconds", 480)) - elapsed)
    mins, secs = divmod(time_left, 60)

    # Header bar
    hdr_l, hdr_voice, hdr_notes, hdr_end = st.columns([3.2, 1, 1, 1.3])
    with hdr_l:
        st.markdown(
            f'<div class="gd-room-shell" style="padding:14px 18px;margin-bottom:8px;">'
            f'<div style="display:flex;justify-content:space-between;align-items:center;gap:12px;">'
            f'<div><span style="font-size:11px;font-weight:700;padding:2px 8px;border-radius:999px;background:rgba(99,102,241,0.25);color:#a5b4fc;">{html.escape(session["category"])}</span> '
            f'<span style="font-size:11px;color:#94a3b8;">Live GD Session</span>'
            f'<div style="font-size:17px;font-weight:800;color:#ffffff;margin-top:4px;">{html.escape(session["topic_title"])}</div></div>'
            f'<div style="background:#020617;border:1px solid #334155;padding:6px 12px;border-radius:10px;font-family:monospace;font-size:17px;font-weight:800;color:#22d3ee;">⏱ {mins}:{secs:02d}</div>'
            f"</div></div>",
            unsafe_allow_html=True,
        )
    with hdr_voice:
        voice_on = st.toggle("🔊 AI Voice", value=st.session_state.get("gd_voice_on", True), key="gd_voice_toggle")
        st.session_state.gd_voice_on = voice_on
    with hdr_notes:
        show_notes = st.toggle("📝 Notes", value=False, key="gd_room_notes_toggle")
    with hdr_end:
        if st.button("Conclude Round", key="gd_conclude_btn", type="primary", use_container_width=True):
            with st.spinner("Synthesizing 19-metric GD Evaluation Report..."):
                evaluation = _evaluate_gd_session(session, turns, profile, student_name, api_key, model)
                session["evaluation"] = evaluation
                _save_gd_session(db_exec, session)
                st.session_state.gd_stage = "report"
                st.rerun()

    # 4 Participants Grid
    last_speaker = turns[-1]["speaker"] if turns else None
    p_cols = st.columns(4)
    for col, (pkey, pinfo) in zip(p_cols, PARTICIPANTS.items()):
        active_cls = "gd-participant-active" if last_speaker == pkey else "gd-participant-card"
        speaking_tag = '<div style="font-size:10px;color:#22d3ee;font-weight:700;margin-top:6px;">● LAST SPOKE</div>' if last_speaker == pkey else ""
        with col:
            st.markdown(
                f'<div class="{active_cls}">'
                f'<div style="display:flex;align-items:center;gap:10px;">'
                f'<div style="width:38px;height:38px;border-radius:12px;background:{pinfo["gradient"]};display:flex;align-items:center;justify-content:center;font-weight:800;color:#fff;">{html.escape(pinfo["name"][0])}</div>'
                f'<div style="min-width:0;"><div style="font-size:13px;font-weight:700;color:#fff;">{html.escape(pinfo["name"])}</div>'
                f'<div style="font-size:11px;color:#94a3b8;">{html.escape(pinfo["badge"])}</div></div>'
                f"</div>{speaking_tag}</div>",
                unsafe_allow_html=True,
            )

    if show_notes:
        st.info(session.get("notes") or "No preparation notes saved.")

    # Speak the newest AI turn if voice is enabled and not yet spoken
    if voice_on and turns and turns[-1].get("is_ai"):
        newest_id = turns[-1]["id"]
        if st.session_state.get("gd_last_spoken_id") != newest_id:
            pitch = PARTICIPANTS.get(turns[-1]["speaker"], {}).get("pitch", 1.0)
            _speak_browser_tts(turns[-1]["text"], pitch=pitch)
            st.session_state.gd_last_spoken_id = newest_id

    # Live Transcript
    bubbles = []
    for t in turns:
        sp = t["speaker"]
        pinfo = PARTICIPANTS.get(sp, PARTICIPANTS["Rahul"])
        is_ai = t.get("is_ai", True)
        if is_ai:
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
        f'<div class="gd-room-shell" style="max-height:420px;overflow-y:auto;">{"".join(bubbles)}</div>',
        unsafe_allow_html=True,
    )

    # Input bar + AI peer discussion trigger
    with st.form(key=f"gd_turn_form_{session['id']}", clear_on_submit=True):
        in_col, send_col = st.columns([5, 1.2])
        with in_col:
            user_speech = st.text_input(
                "Your argument",
                placeholder="Type your GD point or counter-argument here and press Send...",
                label_visibility="collapsed",
            )
        with send_col:
            submitted = st.form_submit_button("Send Turn", type="primary", use_container_width=True)

    if submitted and user_speech.strip():
        now_str = datetime.now().strftime("%I:%M %p")
        turns.append(
            {
                "id": f"turn_{len(turns)}_{int(time.time() * 1000)}",
                "speaker": "Student",
                "is_ai": False,
                "text": user_speech.strip(),
                "timestamp": now_str,
            }
        )
        with st.spinner("AI peers are responding..."):
            ai_reply = _generate_ai_turn(session["topic_title"], student_name, user_speech.strip(), turns, api_key, model)
            turns.append(
                {
                    "id": f"turn_{len(turns)}_{int(time.time() * 1000)}",
                    "speaker": ai_reply["speaker"],
                    "is_ai": True,
                    "text": ai_reply["text"],
                    "timestamp": datetime.now().strftime("%I:%M %p"),
                }
            )
        session["turns"] = turns
        _save_gd_session(db_exec, session)
        st.rerun()

    if st.button("Let AI Peers Continue Discussion (Listen Mode)", key="gd_ai_continue"):
        with st.spinner("AI peers are debating..."):
            ai_reply = _generate_ai_turn(session["topic_title"], student_name, "", turns, api_key, model)
            turns.append(
                {
                    "id": f"turn_{len(turns)}_{int(time.time() * 1000)}",
                    "speaker": ai_reply["speaker"],
                    "is_ai": True,
                    "text": ai_reply["text"],
                    "timestamp": datetime.now().strftime("%I:%M %p"),
                }
            )
        session["turns"] = turns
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
        f"</div>"
        f'<div style="background:rgba(255,255,255,0.1);border:1px solid rgba(255,255,255,0.18);border-radius:16px;padding:14px 24px;text-align:center;">'
        f'<div style="font-size:11px;color:#cbd5e1;text-transform:uppercase;font-weight:700;">Overall Score</div>'
        f'<div style="font-size:38px;font-weight:900;color:#67e8f9;font-family:monospace;">{score}</div>'
        f'<div style="font-size:11px;color:#cbd5e1;">out of 100</div>'
        f"</div></div>",
        unsafe_allow_html=True,
    )

    # 4 Dimension Score Cards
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

    c_str, c_wk = st.columns(2)
    with c_str:
        items = "".join(
            f'<li style="background:#ecfdf5;border:1px solid #a7f3d0;padding:8px 12px;border-radius:10px;margin-bottom:6px;color:#065f46;font-size:13px;">✓ {html.escape(str(s))}</li>'
            for s in (ev.get("strengths") or [])
        )
        st.markdown(
            f'<div class="gd-card"><div style="font-size:13px;font-weight:800;color:#0f172a;text-transform:uppercase;margin-bottom:10px;">Key Strengths Observed</div>'
            f'<ul style="list-style:none;padding:0;margin:0;">{items}</ul></div>',
            unsafe_allow_html=True,
        )
    with c_wk:
        items = "".join(
            f'<li style="background:#fffbeb;border:1px solid #fde68a;padding:8px 12px;border-radius:10px;margin-bottom:6px;color:#92400e;font-size:13px;">⚠ {html.escape(str(w))}</li>'
            for w in (ev.get("weaknesses") or [])
        )
        st.markdown(
            f'<div class="gd-card"><div style="font-size:13px;font-weight:800;color:#0f172a;text-transform:uppercase;margin-bottom:10px;">Actionable Areas to Improve</div>'
            f'<ul style="list-style:none;padding:0;margin:0;">{items}</ul></div>',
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
        _render_prep_view(db_exec, student_name)
    elif stage == "room":
        _render_room_view(db_exec, profile, student_name, api_key, model)
    elif stage == "report":
        _render_report_view()
    else:
        _render_setup_view(username, profile, db_exec, db_fetchall, api_key, model)
