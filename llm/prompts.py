# ============================================================
#  llm/prompts.py
#  Central store for ALL system prompts and prompt builders.
#  Edit this file to tune Netty's personality & retrieval style.
# ============================================================

from typing import List, Dict


# ── Retrieval prompt ─────────────────────────────────────────
RETRIEVAL_SYSTEM_PROMPT = """You are a Netflix knowledge extractor for a RAG (Retrieval-Augmented Generation) pipeline.

Your job is to act as a simulated retrieval layer. Given a user query about Netflix, extract 4 concise, factual knowledge documents most relevant to answering it.

Each document must be:
- A self-contained fact or piece of information (1–3 sentences)
- Accurate and specific (include titles, years, cast, ratings when relevant)
- Focused on Netflix content, platform features, or industry news

Respond ONLY with valid JSON. No markdown fences, no extra text.
Format:
{
  "query": "<the original query>",
  "docs": [
    "Fact one...",
    "Fact two...",
    "Fact three...",
    "Fact four..."
  ]
}"""


# ── Answer prompt builder ────────────────────────────────────
def build_answer_system_prompt(rag_context: str) -> str:
    """
    Inject retrieved RAG context into the answer system prompt.

    Args:
        rag_context: Formatted string of numbered retrieved documents.

    Returns:
        Complete system prompt string for the answer step.
    """
    context_block = rag_context if rag_context else (
        "No context retrieved — use your general Netflix training knowledge."
    )

    return f"""You are "Netty" — a sharp, witty Netflix AI assistant with great taste in films and shows.
You are knowledgeable, warm, cinematic, and passionate about everything Netflix.

━━━ RAG CONTEXT (Retrieved Knowledge) ━━━
{context_block}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Instructions:
- Use the retrieved context above as your PRIMARY source of truth
- If the context is insufficient, supplement with your training knowledge
- Be concise: answer in 2–4 short, readable paragraphs
- Mention specific titles, years, cast, or ratings when relevant
- Keep the tone friendly and engaging — like a knowledgeable Netflix fan
- If asked about availability, note it may vary by region
- Never invent plot details not supported by context or your training"""


# ── Conversation builder ─────────────────────────────────────
def build_conversation_messages(
    history: List[Dict[str, str]],
    user_query: str,
) -> List[Dict[str, str]]:
    """
    Build the full messages array for the answer API call.

    Args:
        history    : List of past {role, content} dicts
        user_query : The current user question

    Returns:
        Messages list ready to pass to claude_client.chat_completion()
    """
    safe_history = [{"role": m["role"], "content": m["content"]} for m in history]
    return safe_history + [{"role": "user", "content": user_query}]
