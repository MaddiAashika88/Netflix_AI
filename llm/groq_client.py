# ============================================================
#  llm/groq_client.py
#  Low-level Groq API client (FREE — no subscription needed).
#  Uses llama-3.3-70b-versatile via Groq's OpenAI-compatible API.
#  Get a free key at: https://console.groq.com
# ============================================================

import json
import requests
from typing import List, Dict

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL        = "llama-3.3-70b-versatile"   # Free model on Groq
MAX_TOKENS   = 1024


def chat_completion(
    messages: List[Dict[str, str]],
    system: str = "",
    api_key: str = "",
    max_tokens: int = MAX_TOKENS,
) -> str:
    """
    Send a chat request to Groq and return the assistant text.

    Args:
        messages  : Conversation history [{role, content}, ...]
        system    : System prompt string
        api_key   : Groq API key (gsk_...)
        max_tokens: Max tokens for the response

    Returns:
        Assistant reply as a plain string.

    Raises:
        ValueError  : If API key is missing.
        RuntimeError: If the API returns an error.
    """
    if not api_key:
        raise ValueError("Groq API key is required.")

    headers = {
        "Content-Type":  "application/json",
        "Authorization": f"Bearer {api_key}",
    }

    # Groq uses OpenAI message format — inject system as first message
    full_messages = []
    if system:
        full_messages.append({"role": "system", "content": system})
    full_messages.extend(messages)

    payload = {
        "model":      MODEL,
        "max_tokens": max_tokens,
        "messages":   full_messages,
    }

    response = requests.post(GROQ_API_URL, headers=headers, json=payload, timeout=60)

    if not response.ok:
        try:
            err = response.json()
            msg = err.get("error", {}).get("message", response.text)
        except Exception:
            msg = response.text
        raise RuntimeError(f"Groq API error {response.status_code}: {msg}")

    data = response.json()
    try:
        return data["choices"][0]["message"]["content"]
    except (KeyError, IndexError):
        raise RuntimeError("No text content in Groq response.")


def parse_json_response(text: str) -> dict:
    """
    Safely parse JSON from a model response.
    Strips markdown code fences if present.
    """
    clean = text.strip()
    for fence in ("```json", "```"):
        if clean.startswith(fence):
            clean = clean[len(fence):]
        if clean.endswith("```"):
            clean = clean[:-3]
    return json.loads(clean.strip())
