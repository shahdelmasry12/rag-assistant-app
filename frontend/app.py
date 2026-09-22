import requests
import streamlit as st
from api_client import ApiClient

st.set_page_config(
    page_title="Nexus — AI/ML Research Assistant",
    page_icon="🧠",
    layout="centered",
)

# ---------- Creative styling: soft pastel gradient theme ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'Space Grotesk', sans-serif;
}

.stApp {
    background: radial-gradient(circle at 15% 10%, #FDEBF3 0%, transparent 45%),
                radial-gradient(circle at 85% 15%, #E6F3FB 0%, transparent 50%),
                radial-gradient(circle at 50% 90%, #F3ECFB 0%, transparent 55%),
                linear-gradient(160deg, #FFF9FC 0%, #F7F5FD 50%, #F1F8FB 100%);
    color: #2E2A3D;
}

/* Hero header */
.hero {
    text-align: center;
    padding: 2rem 1rem 0.6rem 1rem;
}
.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: rgba(255,255,255,0.6);
    border: 1px solid rgba(180,150,220,0.35);
    padding: 0.3rem 0.9rem;
    border-radius: 999px;
    font-size: 0.75rem;
    color: #8A6FD1;
    font-weight: 600;
    letter-spacing: 0.03em;
    margin-bottom: 1rem;
    backdrop-filter: blur(6px);
}
.hero h1 {
    font-size: 2.5rem;
    font-weight: 700;
    color: #3A3450;
    margin-bottom: 0.3rem;
    line-height: 1.15;
}
.hero h1 .accent {
    background: linear-gradient(90deg, #F0A6D0 0%, #A78BE0 50%, #7EC8E3 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.hero p.tagline {
    color: #6E6785;
    font-size: 1rem;
    max-width: 480px;
    margin: 0 auto;
    line-height: 1.5;
}

/* Orb visual */
.orb-wrap {
    display: flex;
    justify-content: center;
    margin: 1.6rem 0 1.8rem 0;
}
.orb {
    width: 130px;
    height: 130px;
    border-radius: 50%;
    background: radial-gradient(circle at 32% 28%, #ffffff 0%, #F3B8DD 18%, #C6A6EE 42%, #8FC9E8 68%, #6FA8D8 100%);
    box-shadow:
        0 20px 50px rgba(150, 130, 220, 0.35),
        inset -10px -10px 30px rgba(120, 90, 180, 0.25),
        inset 8px 8px 20px rgba(255,255,255,0.6);
    position: relative;
    animation: float 5s ease-in-out infinite;
}
.orb::after {
    content: "";
    position: absolute;
    top: 18%;
    left: 22%;
    width: 30%;
    height: 20%;
    background: rgba(255,255,255,0.75);
    border-radius: 50%;
    filter: blur(4px);
}
@keyframes float {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-10px); }
}

/* Glass card */
.glass-card {
    background: rgba(255,255,255,0.55);
    border: 1px solid rgba(255,255,255,0.8);
    border-radius: 20px;
    padding: 1.4rem 1.6rem;
    backdrop-filter: blur(16px);
    margin-bottom: 1rem;
    box-shadow: 0 8px 32px rgba(160, 140, 210, 0.15);
}

.answer-box {
    background: linear-gradient(135deg, rgba(240,166,208,0.12), rgba(126,200,227,0.12));
    border-left: 3px solid #A78BE0;
    border-radius: 14px;
    padding: 1.2rem 1.4rem;
    font-size: 1rem;
    line-height: 1.65;
    color: #322D45;
}

.source-chip {
    display: inline-block;
    background: rgba(167,139,224,0.12);
    border: 1px solid rgba(167,139,224,0.35);
    color: #8A6FD1;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.76rem;
    padding: 0.28rem 0.7rem;
    border-radius: 999px;
    margin: 0.2rem 0.3rem 0.2rem 0;
}

.status-dot {
    display: inline-block;
    width: 8px; height: 8px;
    border-radius: 50%;
    margin-right: 6px;
}

.quick-chip {
    display: inline-block;
    background: rgba(255,255,255,0.6);
    border: 1px solid rgba(167,139,224,0.25);
    color: #6E6785;
    font-size: 0.8rem;
    padding: 0.35rem 0.9rem;
    border-radius: 999px;
    margin: 0.2rem 0.35rem 0.2rem 0;
}

/* Buttons */
div.stButton > button {
    background: linear-gradient(90deg, #F0A6D0, #A78BE0 55%, #7EC8E3);
    color: #FFFFFF;
    font-weight: 700;
    border: none;
    border-radius: 14px;
    padding: 0.6rem 1.8rem;
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}
div.stButton > button:hover {
    transform: translateY(-1px);
    box-shadow: 0 8px 24px rgba(167,139,224,0.45);
}

/* CRITICAL FIX: make typed text visible (dark on light background) */
.stTextArea textarea, .stTextInput input {
    background: rgba(255,255,255,0.75) !important;
    color: #2E2A3D !important;
    border: 1px solid rgba(167,139,224,0.3) !important;
    border-radius: 14px !important;
    caret-color: #8A6FD1 !important;
}
.stTextArea textarea::placeholder, .stTextInput input::placeholder {
    color: #A39CB8 !important;
    opacity: 1 !important;
}

footer, #MainMenu {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ---------- Header ----------
st.markdown("""
<div class="hero">
    <div style="text-align:center;"><span class="hero-badge">✨ RAG-Powered</span></div>
    <h1>Ask Your <span class="accent">Research</span><br>Papers Anything</h1>
    <p class="tagline">
        Nexus retrieves answers straight from a curated collection of AI/ML
        research papers — every answer is grounded in real text and cited
        by source, never guessed.
    </p>
</div>
<div class="orb-wrap"><div class="orb"></div></div>
""", unsafe_allow_html=True)

client = ApiClient()

# ---------- Backend status ----------
is_healthy = client.health()
status_color = "#4ADE80" if is_healthy else "#F87171"
status_text = "Backend connected" if is_healthy else "Backend unreachable"
st.markdown(
    f'<div style="text-align:center; margin-bottom:1rem; color:#6E6785; font-size:0.85rem;">'
    f'<span class="status-dot" style="background:{status_color};"></span>{status_text}</div>',
    unsafe_allow_html=True,
)

# ---------- Quick suggestion chips ----------
st.markdown(
    '<div style="text-align:center; margin-bottom:0.8rem;">'
    '<span class="quick-chip">🧠 Attention mechanism</span>'
    '<span class="quick-chip">📊 BERT pretraining</span>'
    '<span class="quick-chip">🖼️ Vision Transformer</span>'
    '<span class="quick-chip">⚙️ LoRA fine-tuning</span>'
    '</div>',
    unsafe_allow_html=True,
)

# ---------- Chat history ----------
if "history" not in st.session_state:
    st.session_state.history = []

# ---------- Input card ----------
st.markdown('<div class="glass-card">', unsafe_allow_html=True)
question = st.text_area(
    "Ask a question about the paper collection",
    placeholder="e.g. What is the attention mechanism in transformers?",
    height=90,
    label_visibility="collapsed",
)
ask_col, _ = st.columns([1, 3])
with ask_col:
    submitted = st.button("Ask Nexus →", use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

if submitted:
    if not question.strip():
        st.warning("Type a question first.")
    elif not is_healthy:
        st.error("The backend API is not reachable. Make sure it's running on the configured URL.")
    else:
        with st.spinner("Retrieving context and generating a grounded answer..."):
            try:
                result = client.ask(question.strip())
                st.session_state.history.insert(0, {
                    "question": question.strip(),
                    "answer": result["answer"],
                    "sources": result.get("sources", []),
                })
            except requests.exceptions.RequestException as e:
                st.error(f"Something went wrong reaching the backend: {e}")
            except Exception as e:
                st.error(f"Unexpected error: {e}")

# ---------- Results ----------
for turn in st.session_state.history:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown(f"**You asked:** {turn['question']}")
    st.markdown(f'<div class="answer-box">{turn["answer"]}</div>', unsafe_allow_html=True)
    if turn["sources"]:
        chips = "".join(f'<span class="source-chip">📄 {s}</span>' for s in turn["sources"])
        st.markdown(f'<div style="margin-top:0.8rem;">{chips}</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)