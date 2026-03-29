# ============================================================
#  ui/components.py
#  Reusable UI helper functions for the Streamlit frontend.
#  All st.markdown / HTML rendering lives here.
# ============================================================

import streamlit as st
from pathlib import Path
from data.netflix_data import (
    APP_NAME, APP_TAGLINE, SUGGESTION_CHIPS,
    HOW_IT_WORKS, TECH_STACK,
)


# ── Load and inject CSS ───────────────────────────────────────
def inject_css():
    """Load styles.css and inject it into the Streamlit page."""
    css_path = Path(__file__).parent / "styles.css"
    if css_path.exists():
        css = css_path.read_text()
        st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


# ── Page header ───────────────────────────────────────────────
def render_header():
    """Render the Netflix-branded top header."""
    st.markdown("""
    <div style="
        display:flex; align-items:center; gap:14px;
        padding:18px 0 10px; border-bottom:1px solid rgba(255,255,255,0.07);
        margin-bottom:18px;
    ">
        <div style="
            width:46px; height:46px; background:#E50914; border-radius:12px;
            display:flex; align-items:center; justify-content:center;
            font-size:1.4rem; font-weight:900; color:white;
            box-shadow:0 0 40px rgba(229,9,20,0.45);
            font-family:'Bebas Neue',sans-serif; letter-spacing:0.02em;
        ">N</div>
        <div>
            <div style="
                font-family:'Bebas Neue',sans-serif; font-size:1.9rem;
                color:#fff; letter-spacing:0.05em; line-height:1;
            ">NETTY <span style='color:#E50914;'>AI</span></div>
            <div style="
                font-size:0.65rem; color:rgba(255,255,255,0.32);
                letter-spacing:0.14em; text-transform:uppercase;
                font-weight:300; margin-top:2px;
            ">Netflix Intelligence Assistant</div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ── Hero / empty state ────────────────────────────────────────
def render_hero():
    """Render the hero section shown before any conversation."""
    # Tech pills
    pills_html = "".join([
        f'<span style="'
        f'font-size:0.63rem; font-weight:600; letter-spacing:0.09em; '
        f'text-transform:uppercase; padding:4px 11px; border-radius:20px; '
        f'color:#E50914; background:rgba(229,9,20,0.08); '
        f'border:1px solid rgba(229,9,20,0.3); margin:3px;">'
        f'{icon} {label}</span>'
        for label, icon in TECH_STACK
    ])

    st.markdown(f"""
    <div style="text-align:center; padding:30px 0 20px;">
        <div style="
            width:72px; height:72px; background:#E50914; border-radius:20px;
            display:flex; align-items:center; justify-content:center;
            font-family:'Bebas Neue',sans-serif; font-size:2rem; color:white;
            box-shadow:0 0 60px rgba(229,9,20,0.5), 0 0 120px rgba(229,9,20,0.15);
            margin:0 auto 16px;
        ">N</div>
        <h1 style="
            font-family:'Bebas Neue',sans-serif; font-size:3rem;
            color:#fff; letter-spacing:0.04em; margin:0;
        ">ASK <span style='color:#E50914;'>NETTY</span> ANYTHING</h1>
        <p style="color:rgba(255,255,255,0.4); font-size:0.93rem;
                  font-weight:300; margin:8px auto 16px; max-width:400px;">
            Your AI-powered Netflix guide — grounded by real-time RAG knowledge retrieval.
        </p>
        <div style="display:flex; flex-wrap:wrap; gap:6px; justify-content:center; margin-bottom:20px;">
            {pills_html}
        </div>
        <div style="
            background:rgba(229,9,20,0.08); border:1px solid rgba(229,9,20,0.35);
            border-radius:14px; padding:18px 24px; max-width:420px; margin:0 auto;
            text-align:left;
        ">
            <div style="color:#E50914; font-size:0.75rem; font-weight:700;
                        letter-spacing:0.1em; text-transform:uppercase; margin-bottom:10px;">
                🔑 Enter your API key to start
            </div>
            <div style="color:rgba(255,255,255,0.75); font-size:0.88rem; line-height:1.9;">
                1. Open the <b style="color:white;">sidebar on the left ←</b><br>
                2. Paste your <b style="color:white;">Groq API key</b> in the input field<br>
                3. Free key at <a href="https://console.groq.com" target="_blank"
                   style="color:#E50914; text-decoration:underline;">console.groq.com</a> — no credit card needed
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ── Suggestion chips ──────────────────────────────────────────
def render_suggestions() -> str | None:
    """
    Render clickable suggestion chip buttons.
    Returns the query string if a chip was clicked, else None.
    """
    st.markdown(
        "<p style='text-align:center; color:rgba(255,255,255,0.25); "
        "font-size:0.7rem; letter-spacing:0.1em; text-transform:uppercase;"
        "margin-bottom:10px;'>✦ Try asking</p>",
        unsafe_allow_html=True,
    )

    cols = st.columns(4)
    for i, chip in enumerate(SUGGESTION_CHIPS):
        with cols[i % 4]:
            if st.button(f"{chip.emoji} {chip.label}", key=f"chip_{i}", use_container_width=True):
                return chip.query
    return None


# ── RAG status badge ─────────────────────────────────────────
def render_rag_status(total_docs: int, memory_bytes: int):
    """Render live RAG metrics in the sidebar."""
    mem_kb = memory_bytes / 1024
    color  = "#4ade80" if total_docs > 0 else "rgba(255,255,255,0.3)"
    dot    = "●" if total_docs > 0 else "○"

    st.markdown(f"""
    <div style="
        background:rgba(255,255,255,0.03); border:1px solid rgba(255,255,255,0.07);
        border-radius:10px; padding:12px 14px; margin-bottom:12px;
    ">
        <div style="font-size:0.65rem; color:rgba(255,255,255,0.3);
                    letter-spacing:0.1em; text-transform:uppercase; margin-bottom:8px;">
            RAG Store Status
        </div>
        <div style="color:{color}; font-size:0.9rem; font-weight:500;">
            {dot} {total_docs} documents
        </div>
        <div style="color:rgba(255,255,255,0.35); font-size:0.75rem; margin-top:3px;">
            ~{mem_kb:.1f} KB in memory · 0 bytes on disk
        </div>
    </div>
    """, unsafe_allow_html=True)


# ── How it works expander ─────────────────────────────────────
def render_how_it_works():
    """Render the RAG pipeline explanation in the sidebar."""
    STEP_COLORS = ["#E50914", "#fbbf24", "#60a5fa", "#4ade80"]

    with st.expander("⚙️ How Netty Works"):
        for step in HOW_IT_WORKS:
            color = STEP_COLORS[step.step - 1]
            st.markdown(f"""
            <div style="
                display:flex; gap:10px; align-items:flex-start;
                padding:10px; margin-bottom:8px;
                background:rgba(255,255,255,0.03);
                border:1px solid rgba(255,255,255,0.06);
                border-radius:10px;
            ">
                <div style="
                    width:26px; height:26px; border-radius:7px; flex-shrink:0;
                    background:{color}22; color:{color};
                    display:flex; align-items:center; justify-content:center;
                    font-size:0.8rem; font-weight:700;
                    border:1px solid {color}44;
                ">{step.step}</div>
                <div>
                    <div style="color:{color}; font-size:0.68rem; font-weight:700;
                                letter-spacing:0.1em; text-transform:uppercase;">
                        {step.icon} {step.title}
                    </div>
                    <div style="color:rgba(255,255,255,0.5); font-size:0.8rem;
                                line-height:1.5; margin-top:3px;">
                        {step.desc}
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)


# ── Chat message renderer ─────────────────────────────────────
def render_rag_tag(total_docs: int, new_docs: int, memory_bytes: int):
    """Render a small RAG attribution tag below an AI message."""
    mem_kb = memory_bytes / 1024
    st.markdown(f"""
    <div style="
        font-size:0.62rem; color:rgba(74,222,128,0.65);
        margin-top:6px; display:flex; align-items:center; gap:5px;
    ">
        🗄️ Retrieved {new_docs} new docs · {total_docs} total in store · {mem_kb:.1f} KB RAM
    </div>
    """, unsafe_allow_html=True)
