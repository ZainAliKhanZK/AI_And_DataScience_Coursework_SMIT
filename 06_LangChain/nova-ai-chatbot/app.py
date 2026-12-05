
import streamlit as st
from langchain_helper import get_models, create_chain, ask

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Nova AI | Intelligent Chat",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# SESSION STATE
# ==========================================

DEFAULTS = {
    "messages": [],
    "chain": None,
    "model": None,
    "active_key": None,
    "conversations": {},
    "current_chat": "chat_1",
    "chat_counter": 1,
    "available_models": [],
    "models_key": None,
    "api_key": ""
}

for key, value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

.stApp {
    background:
        radial-gradient(ellipse at 10% 10%, #172554 0%, transparent 40%),
        radial-gradient(ellipse at 90% 90%, #312e81 0%, transparent 35%),
        #080b16;
    color: #f8fafc;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

#MainMenu, footer {
    visibility: hidden;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 6rem;
}

/* Sidebar */

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #10172a, #090e1c);
    border-right: 1px solid rgba(255,255,255,0.08);
}

section[data-testid="stSidebar"] * {
    color: #e2e8f0;
}

/* Inputs */

.stTextInput input,
.stSelectbox div[data-baseweb="select"] {
    background: rgba(255,255,255,0.06) !important;
    border: 1px solid rgba(148,163,184,0.2) !important;
    border-radius: 12px !important;
    color: white !important;
}

/* Buttons */

.stButton button {
    border-radius: 12px;
    border: 1px solid rgba(129,140,248,0.3);
    background: linear-gradient(135deg, #4f46e5, #7c3aed);
    color: white;
    font-weight: 600;
    transition: all 0.25s ease;
    width: 100%;
}

.stButton button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(99,102,241,0.35);
    border-color: #a5b4fc;
}

/* Hero */

.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(2.5rem, 6vw, 4.2rem);
    font-weight: 800;
    text-align: center;
    letter-spacing: -3px;
    margin: 1.5rem 0 0.3rem;

    background: linear-gradient(
        90deg,
        #ffffff,
        #a5b4fc,
        #c084fc,
        #67e8f9,
        #ffffff
    );

    background-size: 300% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;

    animation: gradientMove 6s linear infinite;
}

@keyframes gradientMove {
    to { background-position: 300% center; }
}

.hero-subtitle {
    text-align: center;
    color: #94a3b8;
    margin-bottom: 2rem;
}

/* Status */

.status-container {
    display: flex;
    justify-content: center;
    margin-bottom: 1.5rem;
}

.status-badge {
    display: flex;
    align-items: center;
    gap: 8px;
    padding: 7px 16px;
    border-radius: 50px;
    color: #86efac;
    background: rgba(34,197,94,0.1);
    border: 1px solid rgba(34,197,94,0.25);
    font-size: 12px;
}

.status-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #22c55e;
    animation: pulse 1.8s infinite;
}

@keyframes pulse {
    50% { opacity: 0.4; transform: scale(0.75); }
}

/* Welcome */

.welcome-card {
    background: linear-gradient(
        135deg,
        rgba(79,70,229,0.15),
        rgba(124,58,237,0.10)
    );
    border: 1px solid rgba(165,180,252,0.17);
    border-radius: 24px;
    padding: 35px 25px;
    text-align: center;
    margin: 30px auto;
    animation: fadeUp 0.7s ease;
}

.welcome-icon {
    font-size: 3rem;
    animation: float 3s ease-in-out infinite;
}

@keyframes float {
    50% { transform: translateY(-10px); }
}

/* Chat */

div[data-testid="stChatMessage"] {
    background: rgba(255,255,255,0.045);
    border: 1px solid rgba(148,163,184,0.12);
    border-radius: 18px;
    padding: 15px;
    margin-bottom: 15px;
    animation: fadeUp 0.4s ease;
    transition: border-color 0.3s ease;
}

div[data-testid="stChatMessage"]:hover {
    border-color: rgba(129,140,248,0.35);
}

@keyframes fadeUp {
    from {
        opacity: 0;
        transform: translateY(12px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Chat input */

div[data-testid="stChatInput"] textarea {
    background: rgba(15,23,42,0.9) !important;
    color: white !important;
    border: 1px solid rgba(129,140,248,0.3) !important;
    border-radius: 16px !important;
}

/* History */

.history-item {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 10px;
    padding: 10px;
    margin: 7px 0;
    font-size: 12px;
    color: #cbd5e1;
}

/* Footer */

.footer {
    text-align: center;
    color: #64748b;
    font-size: 12px;
    padding: 25px;
}

::-webkit-scrollbar {
    width: 6px;
}

::-webkit-scrollbar-thumb {
    background: #4f46e5;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# CHAT MANAGEMENT
# ==========================================

def save_current_chat():
    st.session_state.conversations[
        st.session_state.current_chat
    ] = list(st.session_state.messages)


def new_chat():
    save_current_chat()

    st.session_state.chat_counter += 1

    chat_id = f"chat_{st.session_state.chat_counter}"

    st.session_state.current_chat = chat_id
    st.session_state.messages = []

    # Preserve the API key and selected model.
    # Chain can be reused for the same model.
    st.rerun()


def switch_chat(chat_id):
    save_current_chat()

    st.session_state.current_chat = chat_id
    st.session_state.messages = list(
        st.session_state.conversations.get(chat_id, [])
    )

    st.rerun()


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("""
    <div style="padding:15px 0 25px;">
        <div style="font-size:30px;font-weight:800;
                    font-family:Space Grotesk;">
            ✦ NOVA AI
        </div>
        <div style="color:#818cf8;font-size:12px;
                    letter-spacing:2px;">
            INTELLIGENCE REIMAGINED
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### ⚙️ Configuration")

    api_key = st.text_input(
        "Groq API Key",
        type="password",
        value=st.session_state.api_key,
        placeholder="Enter your API key..."
    )

    st.session_state.api_key = api_key

    model = None

    # Fetch models only when the API key changes
    if api_key:

        if st.session_state.models_key != api_key:

            try:
                with st.spinner("Loading models..."):

                    models = get_models(api_key)

                    st.session_state.available_models = models
                    st.session_state.models_key = api_key

            except Exception as e:
                st.session_state.available_models = []
                st.session_state.models_key = None
                st.error(f"Connection error: {e}")

        available_models = st.session_state.available_models

        if available_models:

            current_index = (
                available_models.index(st.session_state.model)
                if st.session_state.model in available_models
                else 0
            )

            model = st.selectbox(
                "🤖 Select AI Model",
                available_models,
                index=current_index,
                key="model_selector"
            )

        else:
            st.warning("No models available.")

    else:
        st.caption("🔑 Enter your Groq API key to get started.")

    st.divider()

    if model:
        st.markdown("""
        <div style="background:rgba(34,197,94,0.1);
                    border:1px solid rgba(34,197,94,0.2);
                    padding:10px;border-radius:10px;
                    color:#86efac;font-size:12px;">
            🟢 Configuration Ready
        </div>
        """, unsafe_allow_html=True)

    st.markdown("")

    if st.button("＋ New Conversation", use_container_width=True):
        new_chat()

    st.divider()

    st.markdown("### 🕘 Recent Conversations")

    # Save latest messages before showing history
    save_current_chat()

    if st.session_state.conversations:

        for chat_id, chat_messages in reversed(
            list(st.session_state.conversations.items())
        ):

            first_message = next(
                (
                    m["content"]
                    for m in chat_messages
                    if m["role"] == "user"
                ),
                "New Conversation"
            )

            title = first_message[:28]

            if len(first_message) > 28:
                title += "..."

            if st.button(
                f"💬 {title}",
                key=f"history_{chat_id}"
            ):
                switch_chat(chat_id)

    else:
        st.caption("Your conversations will appear here.")

    st.divider()

    st.markdown("""
    <div style="text-align:center;padding:15px 0;">
        <div style="font-size:12px;color:#64748b;">
            POWERED BY GROQ + LANGCHAIN
        </div>
        <div style="font-size:11px;color:#475569;">
            NOVA AI v3.0
        </div>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# MAIN HEADER
# ==========================================

st.markdown(
    '<div class="hero-title">Meet Nova AI ✦</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="hero-subtitle">'
    'Your intelligent assistant. Ask anything, explore everything.'
    '</div>',
    unsafe_allow_html=True
)


# ==========================================
# VALIDATION
# ==========================================

if not api_key or not model:

    st.markdown("""
    <div class="welcome-card">
        <div class="welcome-icon">🔐</div>
        <h2>Welcome to Nova AI</h2>
        <p>Enter your Groq API key and select a model to begin.</p>
    </div>
    """, unsafe_allow_html=True)

    st.stop()


# ==========================================
# INITIALIZE MODEL
# ==========================================

if (
    st.session_state.model != model
    or st.session_state.active_key != api_key
    or st.session_state.chain is None
):

    try:

        with st.spinner("Initializing Nova AI..."):

            new_chain = create_chain(api_key, model)

        st.session_state.chain = new_chain
        st.session_state.model = model
        st.session_state.active_key = api_key

    except Exception as e:
        st.error(f"Unable to initialize AI: {e}")
        st.stop()


# ==========================================
# STATUS
# ==========================================

st.markdown("""
<div class="status-container">
    <div class="status-badge">
        <span class="status-dot"></span>
        Ready to assist you
    </div>
</div>
""", unsafe_allow_html=True)


# ==========================================
# WELCOME SCREEN
# ==========================================

if not st.session_state.messages:

    st.markdown("""
    <div class="welcome-card">
        <div class="welcome-icon">✦</div>
        <h2>What can I help you with today?</h2>
        <p>
            Start a conversation and let your ideas come to life.
        </p>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# DISPLAY CHAT
# ==========================================

for message in st.session_state.messages:

    # Use standard built-in Streamlit avatar names
    avatar = "user" if message["role"] == "user" else "assistant"

    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])


# ==========================================
# CHAT INPUT
# ==========================================

question = st.chat_input("Message Nova AI...")

if question:

    user_message = {
        "role": "user",
        "content": question
    }

    st.session_state.messages.append(user_message)

    with st.chat_message("user", avatar="user"):
        st.markdown(question)

    with st.chat_message("assistant", avatar="assistant"):

        with st.spinner("✦ Nova is thinking..."):

            try:

                answer = ask(
                    st.session_state.chain,
                    question
                )

                if answer is None:
                    answer = "I couldn't generate a response."

                answer = str(answer)

            except Exception as e:
                answer = f"❌ Something went wrong: {e}"

        st.markdown(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    save_current_chat()

    st.rerun()


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    ✦ Nova AI — Powered by Groq & LangChain
    <br><br>
    Designed for curious minds.
</div>
""", unsafe_allow_html=True)
