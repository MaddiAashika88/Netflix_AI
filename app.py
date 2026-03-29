# ============================================================
#  app.py — Netty AI  |  run: python -m streamlit run app.py
#
#  ▼▼▼  PASTE YOUR GROQ API KEY BELOW  ▼▼▼
# ============================================================
import os
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
# ============================================================
#  ▲▲▲  PASTE YOUR GROQ API KEY ABOVE  ▲▲▲
# ============================================================

import streamlit as st
from rag.rag_pipeline import run_rag_pipeline, reset_pipeline
from ui.components import inject_css, render_rag_tag

st.set_page_config(
    page_title="Netty AI — Netflix Assistant",
    page_icon="🎬",
    layout="centered",
    initial_sidebar_state="collapsed",
)
inject_css()

for k, v in {"messages": [], "total_docs": 0, "memory_bytes": 0}.items():
    if k not in st.session_state:
        st.session_state[k] = v

API_KEY = GROQ_API_KEY.strip()

# ── Header ────────────────────────────────────────────────────
st.markdown("""
<div style="display:flex; align-items:center; gap:14px;
            padding:20px 0 14px; border-bottom:1px solid rgba(255,255,255,0.06);
            margin-bottom:22px;">
    <div style="
        width:48px; height:48px; border-radius:14px;
        background: linear-gradient(135deg, #7C3AED 0%, #4F1DAE 100%);
        display:flex; align-items:center; justify-content:center;
        font-family:'Outfit',sans-serif; font-size:1.5rem; font-weight:800;
        color:white; box-shadow:0 0 28px rgba(124,58,237,0.5);
        flex-shrink:0;
    ">N</div>
    <div>
        <div style="font-family:'Outfit',sans-serif; font-size:1.6rem; font-weight:800;
                    color:#fff; letter-spacing:-0.01em; line-height:1;">
            NETTY <span style="color:#F5A623;">AI</span>
        </div>
        <div style="font-size:0.62rem; color:rgba(255,255,255,0.28);
                    letter-spacing:0.14em; text-transform:uppercase; margin-top:2px;">
            Netflix Intelligence Assistant
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Key check ─────────────────────────────────────────────────
if API_KEY == "paste_your_key_here" or not API_KEY:
    st.markdown("""
    <div style="text-align:center; padding:60px 0;">
        <div style="font-size:3rem; margin-bottom:16px;">🔑</div>
        <div style="font-family:'Outfit',sans-serif; font-size:1.6rem; font-weight:700;
                    color:#fff; margin-bottom:10px;">API Key Required</div>
        <div style="color:rgba(255,255,255,0.45); font-size:0.9rem; max-width:380px; margin:0 auto 20px;">
            Open <code style="color:#F5A623; background:rgba(245,166,35,0.1);
            padding:2px 7px; border-radius:5px;">app.py</code> and replace
            <code style="color:#A78BFA; background:rgba(124,58,237,0.1);
            padding:2px 7px; border-radius:5px;">paste_your_key_here</code>
            with your Groq API key
        </div>
        <a href="https://console.groq.com" target="_blank" style="
            display:inline-block; background:rgba(245,166,35,0.12);
            border:1px solid rgba(245,166,35,0.35); color:#F5A623;
            padding:10px 22px; border-radius:10px; text-decoration:none;
            font-size:0.88rem; font-weight:500;
        ">Get a free key at console.groq.com →</a>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

# ── Hero (empty state) ────────────────────────────────────────
if not st.session_state.messages:
    st.markdown("""
    <div style="text-align:center; padding:36px 0 24px;">
        <div style="
            width:80px; height:80px; border-radius:24px; margin:0 auto 20px;
            background: linear-gradient(135deg, #7C3AED 0%, #4F1DAE 100%);
            display:flex; align-items:center; justify-content:center;
            font-family:'Outfit',sans-serif; font-size:2.2rem; font-weight:800; color:white;
            box-shadow:0 0 60px rgba(124,58,237,0.45), 0 0 120px rgba(124,58,237,0.15);
        ">N</div>
        <h1 style="font-family:'Outfit',sans-serif; font-size:2.8rem; font-weight:800;
                   color:#fff; letter-spacing:-0.02em; margin:0 0 10px;">
            Ask <span style="color:#F5A623;">Netty</span> anything
        </h1>
        <p style="color:rgba(255,255,255,0.38); font-size:0.92rem; font-family:'Space Grotesk',sans-serif;
                  font-weight:400; margin:0 auto 28px; max-width:380px; line-height:1.6;">
            Your AI-powered Netflix guide.<br>Powered by Groq · LLaMA 3.3 70B · Completely free.
        </p>
        <div style="display:flex; gap:10px; justify-content:center; flex-wrap:wrap;">
            <span style="font-size:0.68rem; font-weight:600; letter-spacing:0.08em;
                text-transform:uppercase; padding:5px 13px; border-radius:20px;
                color:#A78BFA; background:rgba(124,58,237,0.12);
                border:1px solid rgba(124,58,237,0.25);">⚡ Groq Free API</span>
            <span style="font-size:0.68rem; font-weight:600; letter-spacing:0.08em;
                text-transform:uppercase; padding:5px 13px; border-radius:20px;
                color:#F5A623; background:rgba(245,166,35,0.10);
                border:1px solid rgba(245,166,35,0.25);">🔍 RAG Pipeline</span>
            <span style="font-size:0.68rem; font-weight:600; letter-spacing:0.08em;
                text-transform:uppercase; padding:5px 13px; border-radius:20px;
                color:#34d399; background:rgba(52,211,153,0.10);
                border:1px solid rgba(52,211,153,0.25);">💾 Zero Disk</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Suggestion chips
    st.markdown("""
    <p style="text-align:center; color:rgba(255,255,255,0.2); font-size:0.68rem;
              letter-spacing:0.12em; text-transform:uppercase; margin:4px 0 12px;">
        ✦ Try asking
    </p>""", unsafe_allow_html=True)

    CHIPS = [
        ("🔥 New this month",      "What's new on Netflix this month?"),
        ("⭐ Best originals",      "What are the best Netflix original series?"),
        ("🦑 Squid Game",          "Tell me about Squid Game season 2"),
        ("💔 Like Breaking Bad",   "What should I watch if I liked Breaking Bad?"),
        ("📽️ Documentaries",      "What are the best Netflix documentaries?"),
        ("👨‍👩‍👧 Family picks",        "Best family-friendly shows on Netflix"),
        ("💥 Action movies",       "Best action movies on Netflix right now"),
        ("💎 Hidden gems",         "What are some hidden gem shows on Netflix?"),
    ]
    cols = st.columns(4)
    for i, (label, query) in enumerate(CHIPS):
        with cols[i % 4]:
            if st.button(label, key=f"chip_{i}", use_container_width=True):
                st.session_state["_pending_query"] = query
                st.rerun()

# ── Conversation history ──────────────────────────────────────
for msg in st.session_state.messages:
    avatar = "🎬" if msg["role"] == "assistant" else "👤"
    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"])
        if msg["role"] == "assistant" and msg.get("rag_meta"):
            m = msg["rag_meta"]
            render_rag_tag(m["total_docs"], m["new_docs"], m["memory_bytes"])

# ── Clear button ──────────────────────────────────────────────
if st.session_state.messages:
    if st.button("🗑️ Clear chat"):
        st.session_state.messages     = []
        st.session_state.total_docs   = 0
        st.session_state.memory_bytes = 0
        reset_pipeline()
        st.rerun()

# ── Chat input ────────────────────────────────────────────────
pending    = st.session_state.pop("_pending_query", None)
user_input = st.chat_input("Ask about shows, movies, cast, ratings…")
query      = pending or user_input

if query:
    st.session_state.messages.append({"role": "user", "content": query})
    with st.chat_message("user", avatar="👤"):
        st.markdown(query)

    with st.chat_message("assistant", avatar="🎬"):
        with st.spinner("✨ Thinking…"):
            try:
                result = run_rag_pipeline(
                    user_query=query,
                    conversation_history=st.session_state.messages[:-1],
                    api_key=API_KEY,
                )
                st.markdown(result.answer)
                render_rag_tag(result.total_docs, len(result.new_docs), result.memory_bytes)
                st.session_state.total_docs   = result.total_docs
                st.session_state.memory_bytes = result.memory_bytes
                st.session_state.messages.append({
                    "role": "assistant", "content": result.answer,
                    "rag_meta": {
                        "total_docs": result.total_docs,
                        "new_docs": len(result.new_docs),
                        "memory_bytes": result.memory_bytes,
                    },
                })
            except Exception as e:
                st.error(f"❌ Error: {e}")
