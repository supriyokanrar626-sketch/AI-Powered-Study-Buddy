import streamlit as st
from utils import inject_custom_css

st.set_page_config(
    page_title="StudyBuddy AI - Your Personal AI Tutor",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_custom_css()

# Sidebar
with st.sidebar:
    st.markdown("### 🎓 StudyBuddy AI")
    st.markdown("Your personal AI-powered study assistant.")
    st.divider()
    
    api_key = st.text_input("🔑 Gemini API Key", type="password", help="Enter your Google Gemini API key to enable AI features.")
    if api_key:
        st.session_state["GEMINI_API_KEY"] = api_key
        st.success("✅ API Key saved!")
    
    st.divider()
    st.markdown("**Quick Links**")
    st.page_link("Home.py", label="🏠 Home", icon="🏠")
    st.page_link("pages/1_💬_AI_Assistant.py", label="💬 AI Assistant")
    st.page_link("pages/2_📝_Notes_Summarizer.py", label="📝 Notes Summarizer")
    st.page_link("pages/3_🎯_Quiz_Generator.py", label="🎯 Quiz Generator")
    st.page_link("pages/4_🧠_Flashcards.py", label="🧠 Flashcards")
    st.page_link("pages/5_📅_Study_Planner.py", label="📅 Study Planner")
    st.page_link("pages/6_📊_Dashboard.py", label="📊 Dashboard")

# ─── Hero Section ─────────────────────────────────────────────────────
st.markdown("""
<div class="hero-container">
    <div class="hero-title">Master Any Subject With<br>Your Personal AI Tutor</div>
    <div class="hero-subtitle">
        Upload notes, generate quizzes, create flashcards, and plan your study schedule instantly.
        Experience the future of learning with StudyBuddy AI.
    </div>
</div>
""", unsafe_allow_html=True)

# CTA buttons
col1, col2, col3 = st.columns([2, 1, 2])
with col2:
    if st.button("🚀 Start Studying Free", use_container_width=True):
        st.switch_page("pages/1_💬_AI_Assistant.py")

st.markdown("---")

# ─── Features Section ─────────────────────────────────────────────────
st.markdown('<h2 class="section-header">Everything you need to ace your exams</h2>', unsafe_allow_html=True)
st.markdown('<p class="section-subheader">Powerful tools designed to accelerate your learning process.</p>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">💬</div>
        <div class="feature-title">AI Chat Assistant</div>
        <div class="feature-desc">Ask questions, clarify concepts, and get instant explanations in simple language tailored to your level.</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📝</div>
        <div class="feature-title">Smart Summarizer</div>
        <div class="feature-desc">Upload PDF notes or paste text to instantly get concise summaries and extract key concepts.</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🎯</div>
        <div class="feature-title">Quiz Generator</div>
        <div class="feature-desc">Generate MCQ quizzes on any topic with AI-powered question creation and instant feedback.</div>
    </div>
    """, unsafe_allow_html=True)

col4, col5, col6 = st.columns(3)

with col4:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🧠</div>
        <div class="feature-title">Smart Flashcards</div>
        <div class="feature-desc">Interactive flashcards with flip animations. Mark as learned and track your mastery progress.</div>
    </div>
    """, unsafe_allow_html=True)

with col5:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📅</div>
        <div class="feature-title">Study Planner</div>
        <div class="feature-desc">Enter your syllabus and exam dates, and our AI creates a personalized daily study schedule.</div>
    </div>
    """, unsafe_allow_html=True)

with col6:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📊</div>
        <div class="feature-title">Progress Dashboard</div>
        <div class="feature-desc">Track topics studied, quizzes completed, study streak, and weekly progress at a glance.</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ─── How It Works ──────────────────────────────────────────────────────
st.markdown('<h2 class="section-header">How It Works</h2>', unsafe_allow_html=True)
st.markdown('<p class="section-subheader">Three simple steps to transform your study routine.</p>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="step-card">
        <div class="step-number">01</div>
        <h4 style="color: #e0e7ff;">Upload Material</h4>
        <p style="color: #a5b4fc;">Share your notes, syllabus, or topics you want to learn.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="step-card">
        <div class="step-number">02</div>
        <h4 style="color: #e0e7ff;">AI Processing</h4>
        <p style="color: #a5b4fc;">Our advanced Gemini AI analyzes and structures the information.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="step-card">
        <div class="step-number">03</div>
        <h4 style="color: #e0e7ff;">Start Learning</h4>
        <p style="color: #a5b4fc;">Interact with quizzes, flashcards, and your personal AI tutor.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ─── Footer ────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align: center; color: #64748b; padding: 2rem 0;">
    <p>© 2026 StudyBuddy AI. All rights reserved.</p>
    <p style="font-size: 0.85rem;">Built with ❤️ using Streamlit & Google Gemini</p>
</div>
""", unsafe_allow_html=True)
