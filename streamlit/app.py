import streamlit as st
import requests
import time

st.set_page_config(
    page_title="ManufactureIQ",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Global Styles ──────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600&family=Fraunces:wght@500;700&display=swap');

html, body, .stApp, [data-testid="stAppViewContainer"] {
    background-color: #f7faf7 !important;
    font-family: 'DM Sans', sans-serif !important;
    color: #1a2e1a !important;
}
[data-testid="stHeader"] { background-color: #ffffff !important; border-bottom: 1px solid #d5e8d5 !important; }
[data-testid="stSidebar"] { background-color: #ffffff !important; border-right: 2px solid #d5e8d5 !important; }
[data-testid="stSidebar"] * { color: #1a2e1a !important; }
[data-testid="stSidebar"] .stTextInput > div > div > input,
[data-testid="stSidebar"] .stSelectbox > div > div {
    background-color: #f0f7f0 !important; border: 1.5px solid #b8d8b8 !important;
    color: #1a2e1a !important; border-radius: 8px !important;
}

/* Tab styling */
[data-testid="stTabs"] [data-baseweb="tab-list"] {
    background-color: #f0f7f0 !important; border-radius: 12px !important;
    padding: 4px !important; gap: 4px !important;
}
[data-testid="stTabs"] [data-baseweb="tab"] {
    background-color: transparent !important; border-radius: 8px !important;
    color: #6b8f6b !important; font-weight: 500 !important;
    font-size: 14px !important; padding: 8px 20px !important;
}
[data-testid="stTabs"] [data-baseweb="tab"][aria-selected="true"] {
    background-color: #2d7a2d !important; color: #ffffff !important;
}

.stButton > button {
    background: linear-gradient(135deg, #2d7a2d, #4aad4a) !important;
    color: #ffffff !important; border: none !important;
    border-radius: 10px !important; font-weight: 600 !important;
    font-size: 14px !important; padding: 10px 24px !important;
    box-shadow: 0 2px 8px rgba(45,122,45,0.25) !important;
    transition: all 0.2s !important;
}
.stButton > button:hover { transform: translateY(-1px) !important; }

[data-testid="stChatMessage"] {
    background-color: #ffffff !important; border: 1px solid #d5e8d5 !important;
    border-radius: 14px !important; padding: 14px !important; margin-bottom: 12px !important;
}
[data-testid="stChatMessage"] * { color: #1a2e1a !important; font-family: 'DM Sans', sans-serif !important; }
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
    background: linear-gradient(135deg, #eaf6ea, #f0faf0) !important;
}
[data-testid="stChatInput"] > div {
    background-color: #ffffff !important; border: 2px solid #b8d8b8 !important; border-radius: 14px !important;
}
[data-testid="stChatInput"] textarea { background-color: #ffffff !important; color: #1a2e1a !important; }
[data-testid="stChatInput"] button { background-color: #2d7a2d !important; border-radius: 8px !important; }

h1, h2, h3, h4, p, span, div, label { color: #1a2e1a !important; }
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-thumb { background: #b8d8b8; border-radius: 10px; }
#MainMenu, footer, .stDeployButton { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

# ── Sidebar ────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="display:flex;align-items:center;gap:10px;padding:8px 0 20px 0;
                border-bottom:1.5px solid #d5e8d5;margin-bottom:20px;">
        <div style="width:38px;height:38px;background:linear-gradient(135deg,#2d7a2d,#4aad4a);
                    border-radius:10px;display:flex;align-items:center;justify-content:center;
                    font-size:20px;box-shadow:0 2px 8px rgba(45,122,45,0.25);">⚙️</div>
        <div>
            <div style="font-family:'Fraunces',serif;font-size:18px;font-weight:700;color:#1a2e1a;line-height:1.1;">
                Manufacture<span style="color:#2d7a2d;">IQ</span>
            </div>
            <div style="font-size:10px;color:#6b8f6b;letter-spacing:0.5px;">GenAI + Agentic AI Platform</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<p style="font-size:11px;font-weight:600;letter-spacing:1.2px;color:#6b8f6b;text-transform:uppercase;margin-bottom:10px;">🔑 API Keys</p>', unsafe_allow_html=True)
    groq_key = st.text_input("Groq API Key", type="password", placeholder="gsk_...")
    stability_key = st.text_input("Stability AI Key", type="password", placeholder="sk-...")
    openrouter_key = st.text_input("OpenRouter Key (Agents)", type="password", placeholder="sk-or-...")

    st.markdown('<p style="font-size:11px;font-weight:600;letter-spacing:1.2px;color:#6b8f6b;text-transform:uppercase;margin:20px 0 10px 0;">⚙️ Agent Config</p>', unsafe_allow_html=True)
    industry = st.selectbox("Industry", ["Aluminum", "Steel", "Electronics", "Plastics", "Textile"])
    location = st.text_input("Location", "India")

# ── Session State ──────────────────────────────────────────
if "agent_messages" not in st.session_state:
    st.session_state.agent_messages = []

# ── Helpers ───────────────────────────────────────────────
def generate_description(user_prompt, api_key):
    url = "https://api.groq.com/openai/v1/chat/completions"
    response = requests.post(
        url,
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        json={
            "model": "llama-3.1-8b-instant",
            "messages": [
                {"role": "system", "content": (
                    "You are a manufacturing expert. Write a professional product description "
                    "(120-180 words) covering features, benefits, and industry use."
                )},
                {"role": "user", "content": user_prompt}
            ],
            "temperature": 0.7
        },
        timeout=30
    )
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]


def generate_image(user_prompt, api_key):
    url = "https://api.stability.ai/v2beta/stable-image/generate/core"
    headers = {"authorization": f"Bearer {api_key}", "accept": "image/*"}
    files = {
        "prompt": (None, f"{user_prompt}, industrial manufacturing, photorealistic, ultra detailed, 4k"),
        "output_format": (None, "png")
    }
    response = requests.post(url, headers=headers, files=files)
    response.raise_for_status()
    return response.content


def run_agents(query, industry, location, openrouter_key):
    import os, sys, importlib

    # Set key BEFORE any import
    os.environ["OPENROUTER_API_KEY"] = openrouter_key.strip()

    # Ensure streamlit/ folder is on path so config.py is found
    here = os.path.dirname(os.path.abspath(__file__))
    if here not in sys.path:
        sys.path.insert(0, here)

    # Validate key first — fast fail before running full agents
    import requests as _r
    try:
        resp = _r.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {openrouter_key.strip()}",
                "Content-Type": "application/json",
                "HTTP-Referer": "http://localhost:8501",
                "X-Title": "ManufactureIQ",
            },
            json={"model": "openai/gpt-3.5-turbo",
                  "messages": [{"role": "user", "content": "hi"}],
                  "max_tokens": 5},
            timeout=15,
        )
        if resp.status_code == 401:
            raise ValueError("Invalid OpenRouter API key. Get one free at https://openrouter.ai")
        if resp.status_code == 402:
            raise ValueError("No credits on OpenRouter. Add at https://openrouter.ai/credits")
        if not resp.ok:
            raise ValueError(f"OpenRouter error {resp.status_code}: {resp.text[:200]}")
    except _r.exceptions.Timeout:
        raise ValueError("OpenRouter timed out. Check internet connection.")

    # Reload so new env key is used (Streamlit caches modules between reruns)
    for mod in ["config", "main"]:
        if mod in sys.modules:
            importlib.reload(sys.modules[mod])

    import main as _main
    return _main.run(query=query, industry=industry, location=location)


# ══════════════════════════════════════════════════════════
# PAGE HEADER
# ══════════════════════════════════════════════════════════
st.markdown("""
<div style="padding:24px 4px 16px 4px;">
    <h1 style="font-family:'Fraunces',serif;font-size:28px;font-weight:700;color:#1a2e1a;margin-bottom:4px;">
        🌿 ManufactureIQ
    </h1>
    <p style="font-size:14px;color:#5a7a5a;margin-bottom:0;">
        Multimodal GenAI · Groq + Stability AI &nbsp;|&nbsp;
        <span style="color:#2d7a2d;font-weight:600;">NEW</span> &nbsp;Multi-Agent Supplier System
    </p>
    <hr style="border:none;border-top:1.5px solid #d5e8d5;margin:14px 0 20px 0;">
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════
# TABS
# ══════════════════════════════════════════════════════════
tab1, tab2 = st.tabs(["⚡  Multimodal Creator", "🤖  Agentic AI — Supplier System"])

# ──────────────────────────────────────────────────────────
# TAB 1: Original Multimodal Creator (unchanged)
# ──────────────────────────────────────────────────────────
with tab1:
    st.markdown("""
    <div style="background:#fff;border:1.5px solid #d5e8d5;border-radius:14px;padding:20px 24px;margin-bottom:20px;">
        <h3 style="font-family:'Fraunces',serif;font-size:18px;margin-bottom:6px;">⚡ Multimodal Product Generator</h3>
        <p style="font-size:13px;color:#5a7a5a;margin:0;">
            Describe a manufacturing concept → get a professional description + product image instantly.
        </p>
    </div>
    """, unsafe_allow_html=True)

    prompt = st.text_area(
        "Describe your manufacturing concept",
        placeholder="e.g. AI robotic arm welding car parts in factory...",
        height=120
    )

    if st.button("⚡ Generate Description + Image", use_container_width=True):
        if not prompt.strip():
            st.warning("Please enter a manufacturing concept.")
        elif not groq_key:
            st.error("Enter your Groq API key in the sidebar.")
        elif not stability_key:
            st.error("Enter your Stability AI API key in the sidebar.")
        else:
            col1, col2 = st.columns(2)
            with col1:
                with st.spinner("Generating description..."):
                    try:
                        desc = generate_description(prompt, groq_key)
                        st.markdown('<div style="background:#fff;border:1.5px solid #d5e8d5;border-radius:14px;padding:20px;">', unsafe_allow_html=True)
                        st.subheader("📄 Product Description")
                        st.write(desc)
                        st.markdown('</div>', unsafe_allow_html=True)
                    except Exception as e:
                        st.error(f"Groq Error: {e}")

            with col2:
                with st.spinner("Generating image… (~10s)"):
                    try:
                        img = generate_image(prompt, stability_key)
                        st.markdown('<div style="background:#fff;border:1.5px solid #d5e8d5;border-radius:14px;padding:20px;">', unsafe_allow_html=True)
                        st.subheader("🖼 Product Image")
                        st.image(img, use_container_width=True)
                        st.markdown('</div>', unsafe_allow_html=True)
                    except requests.HTTPError as e:
                        code = e.response.status_code
                        st.error("Invalid Stability API key." if code == 401 else f"Image Error {code}")
                    except Exception as e:
                        st.error(f"Image Error: {e}")

# ──────────────────────────────────────────────────────────
# TAB 2: Agentic AI Multi-Agent Supplier System
# ──────────────────────────────────────────────────────────
with tab2:
    # System overview banner
    st.markdown("""
    <div style="background:#fff;border:1.5px solid #d5e8d5;border-radius:14px;padding:20px 24px;margin-bottom:20px;">
        <h3 style="font-family:'Fraunces',serif;font-size:18px;margin-bottom:10px;">
            🤖 Multi-Agent Manufacturing System
        </h3>
        <p style="font-size:13px;color:#5a7a5a;margin:0 0 14px 0;">
            Two specialised CrewAI agents collaborate to source supplier data and produce structured reports.
        </p>
        <div style="display:flex;gap:10px;flex-wrap:wrap;">
            <div style="background:#eaf6ea;border:1px solid #b8d8b8;border-radius:10px;
                        padding:10px 16px;flex:1;min-width:150px;">
                <div style="font-size:12px;font-weight:600;color:#2d7a2d;margin-bottom:3px;">🔍 Researcher Agent</div>
                <div style="font-size:11px;color:#5a7a5a;">Finds & validates supplier data in structured JSON</div>
            </div>
            <div style="background:#eaf6ea;border:1px solid #b8d8b8;border-radius:10px;
                        padding:10px 16px;flex:1;min-width:150px;">
                <div style="font-size:12px;font-weight:600;color:#2d7a2d;margin-bottom:3px;">✍️ Writer Agent</div>
                <div style="font-size:11px;color:#5a7a5a;">Synthesises data into formatted reports with recommendations</div>
            </div>
            <div style="background:#eaf6ea;border:1px solid #b8d8b8;border-radius:10px;
                        padding:10px 16px;flex:1;min-width:150px;">
                <div style="font-size:12px;font-weight:600;color:#2d7a2d;margin-bottom:3px;">🧠 ChromaDB Memory</div>
                <div style="font-size:11px;color:#5a7a5a;">Persists past queries for semantic retrieval</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Memory stats row
    try:
        from memory.vector_store import get_all_history, get_stats, search_similar, clear_memory
        stats = get_stats()
        history = get_all_history(limit=1)

        m1, m2, m3 = st.columns(3)
        with m1:
            st.markdown(f"""
            <div style="background:#f0f7f0;border:1px solid #c5dfc5;border-radius:10px;
                        padding:14px;text-align:center;margin-bottom:14px;">
                <div style="font-size:26px;font-weight:700;color:#2d7a2d;">{stats['total_entries']}</div>
                <div style="font-size:12px;color:#6b8f6b;">Queries Stored</div>
            </div>
            """, unsafe_allow_html=True)
        with m2:
            last = history[0]["query"][:35] + "…" if history else "None yet"
            st.markdown(f"""
            <div style="background:#f0f7f0;border:1px solid #c5dfc5;border-radius:10px;
                        padding:14px;text-align:center;margin-bottom:14px;">
                <div style="font-size:12px;font-weight:600;color:#2d7a2d;margin-bottom:4px;">Last Query</div>
                <div style="font-size:11px;color:#6b8f6b;">{last}</div>
            </div>
            """, unsafe_allow_html=True)
        with m3:
            if st.button("🗑 Clear Memory", use_container_width=True):
                if clear_memory():
                    st.success("Memory cleared!")
                    time.sleep(1)
                    st.rerun()
    except Exception:
        pass

    # Suggestion chips (shown only when no conversation yet)
    if not st.session_state.agent_messages:
        st.markdown('<p style="font-size:12px;color:#8aac8a;margin:4px 0 8px 0;">💡 Try a suggestion:</p>', unsafe_allow_html=True)
        sc1, sc2 = st.columns(2)
        suggestions = [
            f"🔍 Find top 3 {industry} suppliers in {location}",
            f"📊 Compare {industry} supplier pricing",
            f"📋 Generate {industry} procurement report",
            "⏱ Best lead time suppliers in India",
        ]
        for i, s in enumerate(suggestions):
            col = sc1 if i % 2 == 0 else sc2
            with col:
                st.markdown(f"""
                <div style="background:#fff;border:1.5px solid #d5e8d5;border-radius:10px;
                            padding:11px 16px;margin-bottom:8px;">
                    <span style="font-size:13px;font-weight:500;color:#2d4a2d;">{s}</span>
                </div>
                """, unsafe_allow_html=True)

    # Chat history display
    for msg in st.session_state.agent_messages:
        with st.chat_message(msg["role"], avatar="🧑" if msg["role"] == "user" else "🤖"):
            if msg["role"] == "assistant" and msg.get("from_memory"):
                st.markdown("""
                <div style="display:inline-flex;align-items:center;gap:5px;background:#edf7ed;
                            border:1px solid #c5dfc5;border-radius:20px;padding:3px 10px;
                            font-size:11px;color:#2d7a2d;font-weight:500;margin-bottom:8px;">
                    🧠 Related to a past query in memory
                </div>
                """, unsafe_allow_html=True)
            st.markdown(msg["content"])
            st.caption(msg.get("time", ""))

    # Chat input
    user_input = st.chat_input(f"Ask about {industry} suppliers, pricing, or generate a report…")

    if user_input:
        if not openrouter_key:
            st.error("Enter your OpenRouter API key in the sidebar to use the Agentic AI system.")
        else:
            ts = time.strftime("%I:%M %p")

            from_memory = False
            try:
                from memory.vector_store import search_similar
                similar = search_similar(user_input, n_results=2)
                from_memory = bool(similar and similar[0]["similarity"] > 0.75)
            except Exception:
                pass

            st.session_state.agent_messages.append({"role": "user", "content": user_input, "time": ts})

            with st.chat_message("assistant", avatar="🤖"):
                with st.spinner("🤖 Researcher → Writer agents collaborating…"):
                    try:
                        response = run_agents(user_input, industry, location, openrouter_key)
                    except Exception as e:
                        response = (
                            f"⚠️ **Agent Error:** {e}\n\n"
                            "**Checklist:**\n"
                            "- Make sure `crewai`, `langchain`, `chromadb` are installed\n"
                            "- Verify your OpenRouter API key is valid\n"
                            "- Ensure `OPENROUTER_API_KEY` is set correctly"
                        )

            resp_ts = time.strftime("%I:%M %p")
            st.session_state.agent_messages.append({
                "role": "assistant", "content": response,
                "time": resp_ts, "from_memory": from_memory
            })
            st.rerun()