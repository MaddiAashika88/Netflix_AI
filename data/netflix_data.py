# ============================================================
#  data/netflix_data.py
#  Static Netflix reference data used throughout the app.
#  Suggestion chips, categories, UI copy, tech metadata.
#  Edit this file to add/remove suggestion questions.
# ============================================================

from dataclasses import dataclass
from typing import List


# ── App metadata ─────────────────────────────────────────────
APP_NAME    = "Netty"
APP_TAGLINE = "Netflix Intelligence Assistant"
APP_DESC    = "Your AI-powered Netflix guide — grounded by RAG knowledge retrieval."
APP_VERSION = "2.0.0"
APP_ICON    = "🎬"


# ── Suggestion chips ─────────────────────────────────────────
@dataclass
class SuggestionChip:
    label:    str
    query:    str
    category: str
    emoji:    str


SUGGESTION_CHIPS: List[SuggestionChip] = [
    SuggestionChip("New this month",      "What new shows and movies are on Netflix in 2025?",           "trending",  "🔥"),
    SuggestionChip("Best originals",      "What are the best Netflix original series of all time?",      "originals", "⭐"),
    SuggestionChip("Squid Game updates",  "What is happening with Squid Game Season 3 on Netflix?",      "trending",  "🦑"),
    SuggestionChip("Like Breaking Bad",   "What Netflix shows are similar to Breaking Bad?",             "recommend", "🎯"),
    SuggestionChip("Best documentaries",  "What are the most acclaimed Netflix documentaries to watch?", "docs",      "🎥"),
    SuggestionChip("Family picks",        "Best family-friendly shows and movies on Netflix right now?", "family",    "👨‍👩‍👧"),
    SuggestionChip("Top action movies",   "Top action movies available on Netflix in 2025?",             "movies",    "💥"),
    SuggestionChip("Hidden gems",         "What are underrated hidden gem shows on Netflix?",            "recommend", "💎"),
]


# ── How-it-works steps ────────────────────────────────────────
@dataclass
class PipelineStep:
    step:  int
    title: str
    desc:  str
    icon:  str


HOW_IT_WORKS: List[PipelineStep] = [
    PipelineStep(1, "RETRIEVE",
        "Your question triggers a knowledge extraction call. Claude surfaces 4 relevant Netflix facts.",
        "🔍"),
    PipelineStep(2, "STORE",
        "Retrieved facts go into an in-memory sliding window (max 20 docs, ~14KB). Oldest docs evicted automatically — zero disk usage.",
        "🗄️"),
    PipelineStep(3, "AUGMENT",
        "All stored docs are formatted and injected into Claude's system prompt as grounded context.",
        "🧩"),
    PipelineStep(4, "GENERATE",
        "Claude synthesizes a final answer using the RAG context + your full conversation history.",
        "✨"),
]


# ── Tech stack pills ──────────────────────────────────────────
TECH_STACK = [
    ("Groq · Free API",          "⚡"),
    ("RAG Pipeline",           "🔍"),
    ("In-Memory · Zero Disk",  "💾"),
    ("Streamlit UI",           "🎨"),
]
