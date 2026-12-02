
import streamlit as st
import pickle
import time

# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Valentine | Fake News Engine",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================================================
# 2. CUSTOM AURORA BACKGROUND + PREMIUM UI
# =========================================================

st.markdown("""
<style>

/* ---------- GLOBAL ---------- */

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #070711;
    color: #f8fafc;
}

/* Hide Streamlit default header */
header[data-testid="stHeader"] {
    background: transparent;
}

/* Main container */
.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* ---------- AURORA BACKGROUND ---------- */

.stApp::before {
    content: "";
    position: fixed;
    inset: 0;
    z-index: 0;
    pointer-events: none;

    background:
        radial-gradient(
            ellipse at 15% 20%,
            rgba(124, 58, 237, 0.24),
            transparent 45%
        ),
        radial-gradient(
            ellipse at 85% 30%,
            rgba(79, 70, 229, 0.22),
            transparent 45%
        ),
        radial-gradient(
            ellipse at 50% 100%,
            rgba(168, 85, 247, 0.16),
            transparent 50%
        );

    animation: auroraGlow 12s ease-in-out infinite alternate;
}

@keyframes auroraGlow {
    0% {
        opacity: 0.6;
        transform: scale(1);
    }
    100% {
        opacity: 1;
        transform: scale(1.08);
    }
}

/* Floating ambient stars */
.stApp::after {
    content: "";
    position: fixed;
    inset: 0;
    z-index: 0;
    pointer-events: none;

    background-image:
        radial-gradient(1px 1px at 10% 20%, #ffffff70 100%, transparent),
        radial-gradient(1px 1px at 30% 80%, #ffffff60 100%, transparent),
        radial-gradient(2px 2px at 70% 15%, #ffffff50 100%, transparent),
        radial-gradient(1px 1px at 90% 60%, #ffffff70 100%, transparent),
        radial-gradient(1px 1px at 50% 50%, #ffffff50 100%, transparent),
        radial-gradient(2px 2px at 20% 65%, #ffffff40 100%, transparent),
        radial-gradient(1px 1px at 80% 85%, #ffffff60 100%, transparent);

    background-size: 100% 100%;
    animation: starPulse 6s ease-in-out infinite alternate;
}

@keyframes starPulse {
    0% { opacity: 0.25; }
    100% { opacity: 0.8; }
}

/* Keep the content above the background */
div[data-testid="stAppViewContainer"] > .main {
    position: relative;
    z-index: 1;
}

/* ---------- HEADER ---------- */

.brand {
    font-size: 25px;
    font-weight: 800;
    color: #ffffff;
    letter-spacing: -1px;
}

.brand span {
    color: #a78bfa;
}

.brand-icon {
    color: #818cf8;
    font-size: 28px;
    margin-right: 8px;
}

.nav-text {
    color: #a1a1aa;
    text-align: right;
    font-size: 14px;
    padding-top: 10px;
}

/* ---------- HERO SECTION ---------- */

.hero-container {
    text-align: center;
    padding-top: 65px;
    padding-bottom: 35px;
}

.hero-badge {
    display: inline-block;
    padding: 8px 16px;
    border-radius: 50px;

    background: rgba(139, 92, 246, 0.12);
    border: 1px solid rgba(139, 92, 246, 0.3);

    color: #c4b5fd;
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 1.5px;
}

.hero-title {
    font-size: clamp(34px, 5vw, 60px);
    font-weight: 800;
    line-height: 1.2;
    letter-spacing: -2px;
    margin-top: 22px;

    background: linear-gradient(
        120deg,
        #ffffff 15%,
        #c4b5fd 50%,
        #818cf8 85%
    );

    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-subtitle {
    font-size: 16px;
    color: #a1a1aa;
    margin-top: 18px;
    line-height: 1.7;
}

/* ---------- GLASS PANEL ---------- */

.glass-panel {
    background: rgba(17, 17, 35, 0.72);
    border: 1px solid rgba(139, 92, 246, 0.22);
    border-radius: 20px;
    padding: 28px;

    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);

    box-shadow:
        0 15px 50px rgba(0, 0, 0, 0.25),
        inset 0 1px 0 rgba(255, 255, 255, 0.04);
}

/* ---------- INPUT BOX ---------- */

div[data-testid="stTextArea"] label {
    color: #e4e4e7 !important;
    font-weight: 600 !important;
}

div[data-testid="stTextArea"] textarea {
    background: rgba(8, 8, 20, 0.85) !important;
    color: #f8fafc !important;

    border: 1px solid #33334d !important;
    border-radius: 14px !important;

    font-size: 15px !important;
    line-height: 1.7 !important;

    padding: 18px !important;
    transition: all 0.3s ease;
}

div[data-testid="stTextArea"] textarea:focus {
    border-color: #8b5cf6 !important;

    box-shadow:
        0 0 0 2px rgba(139, 92, 246, 0.15),
        0 0 25px rgba(139, 92, 246, 0.08) !important;
}

div[data-testid="stTextArea"] textarea::placeholder {
    color: #71717a !important;
}

/* ---------- AUTHENTICATE BUTTON ---------- */

div[data-testid="stButton"] button {
    width: 100%;

    height: 56px;
    border-radius: 12px;

    background: linear-gradient(
        100deg,
        #7c3aed,
        #4f46e5
    );

    color: #ffffff;
    border: 1px solid rgba(167, 139, 250, 0.4);

    font-size: 15px;
    font-weight: 700;

    transition: all 0.3s ease;
}

div[data-testid="stButton"] button:hover {
    background: linear-gradient(
        100deg,
        #8b5cf6,
        #6366f1
    );

    border-color: #a78bfa;

    box-shadow:
        0 0 25px rgba(139, 92, 246, 0.3);

    transform: translateY(-2px);
}

div[data-testid="stButton"] button:active {
    transform: scale(0.98);
}

/* ---------- VERDICT CARDS ---------- */

.verdict-card {
    border-radius: 16px;
    padding: 24px;
    margin-top: 25px;

    text-align: center;
    animation: verdictAppear 0.5s ease;
}

.fake-verdict {
    background: rgba(127, 29, 29, 0.20);
    border: 1px solid rgba(248, 113, 113, 0.4);
}

.real-verdict {
    background: rgba(6, 95, 70, 0.20);
    border: 1px solid rgba(52, 211, 153, 0.4);
}

.verdict-label {
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 10px;
}

.fake-verdict .verdict-label {
    color: #f87171;
}

.real-verdict .verdict-label {
    color: #34d399;
}

.verdict-title {
    font-size: 28px;
    font-weight: 800;
    margin-bottom: 12px;
}

.fake-verdict .verdict-title {
    color: #000000;
}

.real-verdict .verdict-title {
    color: #6ee7b7;
}

.verdict-description {
    font-size: 14px;
    color: #d4d4d8;
    line-height: 1.7;
}

@keyframes verdictAppear {
    from {
        opacity: 0;
        transform: translateY(15px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* ---------- STATISTICS ---------- */

.section-label {
    color: #000000;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 18px;
}

.metric-card {
    background: rgba(17, 17, 35, 0.65);
    border: 1px solid rgba(139, 92, 246, 0.18);

    border-radius: 14px;
    padding: 22px 18px;

    min-height: 125px;

    transition: all 0.3s ease;
}

.metric-card:hover {
    border-color: rgba(167, 139, 250, 0.5);

    background: rgba(30, 27, 60, 0.8);

    transform: translateY(-3px);
}

.metric-title {
    font-size: 12px;
    color: #a1a1aa;
    font-weight: 600;
    margin-bottom: 12px;
}

.metric-value {
    font-size: 19px;
    font-weight: 700;
    color: #e9d5ff;
}

/* ---------- FOOTER ---------- */

.footer {
    text-align: center;
    color: #71717a;
    font-size: 12px;

    padding-top: 40px;
    padding-bottom: 15px;

    border-top: 1px solid rgba(139, 92, 246, 0.12);
}

.footer span {
    color: #a78bfa;
}

/* ---------- RESPONSIVE ---------- */

@media (max-width: 768px) {
    .block-container {
        padding: 1rem;
    }

    .hero-container {
        padding-top: 35px;
    }

    .hero-title {
        letter-spacing: -1px;
    }

    .glass-panel {
        padding: 18px;
    }

    .brand {
        font-size: 20px;
    }
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# 3. LOAD MACHINE LEARNING MODEL
# =========================================================

@st.cache_resource
def load_models():
    with open("vectorizer.pkl", "rb") as f:
        vectorizer = pickle.load(f)

    with open("model.pkl", "rb") as f:
        model = pickle.load(f)

    return vectorizer, model


vectorizer, model = load_models()


# =========================================================
# 4. HEADER
# =========================================================

head_col1, head_col2 = st.columns([1, 1])

with head_col1:
    st.markdown("""
        <div class="brand">
            🛡️ VERITAS<span>.</span>
        </div>
    """, unsafe_allow_html=True)

with head_col2:
    st.markdown("""
        <div class="nav-text">
            HOME &nbsp;&nbsp;&nbsp;
            DOCUMENTATION &nbsp;&nbsp;&nbsp;
            CONTACT
        </div>
    """, unsafe_allow_html=True)

st.markdown("""
    <div style="
        border-bottom: 1px solid rgba(139,92,246,0.18);
        margin-top: 22px;
    "></div>
""", unsafe_allow_html=True)


# =========================================================
# =========================================================
# 5. HERO SECTION
# =========================================================

st.markdown("""
<div class="hero-container">
<div class="hero-badge">✦ AI-POWERED NEWS VERIFICATION</div>
<div class="hero-title">Fake News Detection<br>Engine</div>
<div class="hero-subtitle">Uncover misinformation with intelligent NLP analysis.<br>Paste any news article and verify its authenticity.</div>
</div>
""", unsafe_allow_html=True)


# =========================================================
# 6. INPUT PANEL
# =========================================================

left_space, center_content, right_space = st.columns([1, 2.2, 1])

with center_content:
    # Use Streamlit's native container so HTML wrappers don't break across calls.
    with st.container(border=True):
        st.markdown(
            '<div style="color:#e4e4e7;font-size:15px;font-weight:700;margin-bottom:8px;">📝 Article Analysis</div>',
            unsafe_allow_html=True
        )
        st.markdown(
            '<div style="color:#71717a;font-size:13px;margin-bottom:20px;">Enter the complete article text below.</div>',
            unsafe_allow_html=True
        )

        user_input = st.text_area(
            "Article Input",
            height=230,
            placeholder="Paste the full text of the news article here...",
            label_visibility="collapsed"
        )

        st.markdown(
            '<div style="color:#71717a;font-size:12px;margin-top:8px;margin-bottom:10px;">🔒 Your article is analyzed using the trained ML model.</div>',
            unsafe_allow_html=True
        )

        analyze_button = st.button(
            "🛡️ Authenticate Article",
            use_container_width=True
        )


# 7. VERIFICATION LOGIC
# =========================================================

if analyze_button:

    if user_input.strip() == "":
        st.warning("⚠️ Please paste an article into the text box first.")

    else:

        with center_content:

            with st.spinner("Analyzing article patterns..."):

                time.sleep(0.8)

                input_numbers = vectorizer.transform([user_input])

                prediction = model.predict(input_numbers)

                result = prediction[0]

            if result == 1:
                st.markdown("""
<div class="verdict-card fake-verdict">
    <div class="verdict-label">ANALYSIS COMPLETE</div>
    <div class="verdict-title">🚨 FAKE NEWS</div>
    <div class="verdict-description">
        This article exhibits linguistic patterns commonly associated with fabricated or sensationalized media.
    </div>
</div>
""", unsafe_allow_html=True)

            else:
                st.markdown("""
<div class="verdict-card real-verdict">
    <div class="verdict-label">ANALYSIS COMPLETE</div>
    <div class="verdict-title">✅ REAL NEWS</div>
    <div class="verdict-description">
        This article closely matches patterns associated with factual, professional journalism.
    </div>
</div>
""", unsafe_allow_html=True)

            st.caption(
                "Note: This is an ML prediction, not a guarantee "
                "of factual accuracy. Please verify important claims "
                "with trusted sources."
            )


# =========================================================
# 8. PERFORMANCE STATISTICS
# =========================================================

st.markdown("<br><br>", unsafe_allow_html=True)

st.markdown(
    '<div class="section-label">SYSTEM OVERVIEW</div>',
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

def metric_card(title, value):
    st.markdown(
        f'<div class="metric-card"><div class="metric-title">{title}</div><div class="metric-value">{value}</div></div>',
        unsafe_allow_html=True
    )

with col1:
    metric_card("⚙️ ALGORITHM", "Logistic Regression")

with col2:
    metric_card("📊 MODEL ACCURACY", "98.78%")

with col3:
    metric_card("📚 TRAINING DATA", "44,898 Articles")

with col4:
    metric_card("🟢 SYSTEM STATUS", "Online & Ready")


# =========================================================
# 9. FOOTER
# =========================================================

st.markdown("""
<div class="footer">
<span>🛡️ VERITAS</span> &nbsp; | &nbsp; AI-Powered Fake News Detection System
<br><br>
Developed as an academic machine learning project.
<br>
© 2026 Veritas. All rights reserved.
</div>
""", unsafe_allow_html=True)
