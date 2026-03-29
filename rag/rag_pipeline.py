# ============================================================
#  rag/rag_pipeline.py
#  Orchestrates the full 4-step RAG pipeline:
#    1. RETRIEVE  — extract knowledge docs for the query
#    2. STORE     — insert docs into in-memory RagStore
#    3. AUGMENT   — inject context into the system prompt
#    4. GENERATE  — call groq to produce the final answer
# ============================================================

from dataclasses import dataclass
from typing import List, Dict

from llm.groq_client import chat_completion, parse_json_response
from llm.prompts import (
    RETRIEVAL_SYSTEM_PROMPT,
    build_answer_system_prompt,
    build_conversation_messages,
)
from rag.rag_store import RagStore, RagDocument


@dataclass
class PipelineResult:
    """Result returned from a full RAG pipeline run."""
    answer:       str
    new_docs:     List[RagDocument]
    total_docs:   int
    memory_bytes: int


# Module-level singleton store (persists for the Streamlit session)
_store = RagStore()


def get_store() -> RagStore:
    """Return the shared RagStore instance."""
    return _store


# ── Step 1: RETRIEVE ─────────────────────────────────────────
def _retrieve_docs(query: str, api_key: str) -> List[str]:
    """
    Ask Claude to act as a retrieval layer and return structured
    knowledge facts about Netflix relevant to the query.
    """
    raw = chat_completion(
        messages=[{"role": "user", "content": f"Query: {query}"}],
        system=RETRIEVAL_SYSTEM_PROMPT,
        api_key=api_key,
        max_tokens=512,
    )

    try:
        parsed = parse_json_response(raw)
        docs = parsed.get("docs", [])
        if isinstance(docs, list) and docs:
            return [str(d) for d in docs]
    except Exception:
        pass

    # Fallback: treat raw response as a single document
    return [raw[:350]]


# ── Full pipeline ─────────────────────────────────────────────
def run_rag_pipeline(
    user_query: str,
    conversation_history: List[Dict[str, str]],
    api_key: str,
) -> PipelineResult:
    """
    Execute the full RAG pipeline for one user turn.

    Steps:
        1. RETRIEVE  — call groq to extract 4 Netflix knowledge docs
        2. STORE     — add docs to the in-memory sliding-window store
        3. AUGMENT   — format context and build system prompt
        4. GENERATE  — call groq to produce the grounded answer

    Args:
        user_query           : The user's current question
        conversation_history : [{role, content}] prior messages
        api_key              : groq API key

    Returns:
        PipelineResult with answer text and RAG metadata
    """

    # ── Step 1: RETRIEVE ──────────────────────────────────────
    doc_texts = _retrieve_docs(user_query, api_key)

    # ── Step 2: STORE ─────────────────────────────────────────
    new_docs = _store.add_docs(doc_texts, user_query)

    # ── Step 3: AUGMENT ───────────────────────────────────────
    context       = _store.format_context()
    system_prompt = build_answer_system_prompt(context)

    # ── Step 4: GENERATE ──────────────────────────────────────
    messages = build_conversation_messages(conversation_history, user_query)
    answer   = chat_completion(
        messages=messages,
        system=system_prompt,
        api_key=api_key,
        max_tokens=1024,
    )

    return PipelineResult(
        answer=answer,
        new_docs=new_docs,
        total_docs=_store.size,
        memory_bytes=_store.memory_bytes,
    )


def reset_pipeline():
    """Clear the RAG store and reset the pipeline state."""
    _store.clear()
