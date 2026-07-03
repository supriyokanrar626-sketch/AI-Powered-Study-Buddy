import streamlit as st
from utils import inject_custom_css

st.set_page_config(page_title="Dashboard - StudyBuddy", page_icon="📊", layout="wide")
inject_custom_css()

st.markdown('<h2 class="section-header">📊 Dashboard</h2>', unsafe_allow_html=True)
st.markdown('<p class="section-subheader">Track your learning progress at a glance.</p>', unsafe_allow_html=True)

# ─── Stats Cards ──────────────────────────────────────────────────────
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-value">📚 12</div>
        <div class="metric-label">Topics Studied</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-value">🎯 8</div>
        <div class="metric-label">Quizzes Completed</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-value">🔥 5</div>
        <div class="metric-label">Day Study Streak</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-value">🧠 142</div>
        <div class="metric-label">Flashcards Mastered</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ─── Charts Section ───────────────────────────────────────────────────
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📈 Weekly Study Progress")
    
    import random
    chart_data = {
        "Day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
        "Hours Studied": [2.5, 4.0, 3.0, 5.0, 3.5, 1.5, 4.5],
        "Questions Answered": [15, 25, 18, 35, 22, 10, 30]
    }
    
    st.bar_chart(chart_data, x="Day", y="Hours Studied", color="#8b5cf6")

with col2:
    st.subheader("🕐 Recent Activity")
    
    st.markdown("""
    <div class="activity-item">
        <strong>🎯 Completed Quiz</strong><br>
        <span style="color: #a5b4fc;">Molecular Biology • Score: 90%</span><br>
        <span style="color: #64748b; font-size: 0.8rem;">2 hours ago</span>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="activity-item">
        <strong>📝 Summarized Notes</strong><br>
        <span style="color: #a5b4fc;">Chapter 4: Thermodynamics</span><br>
        <span style="color: #64748b; font-size: 0.8rem;">Yesterday</span>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="activity-item">
        <strong>🧠 Mastered Flashcards</strong><br>
        <span style="color: #a5b4fc;">20 History flashcards completed</span><br>
        <span style="color: #64748b; font-size: 0.8rem;">2 days ago</span>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="activity-item">
        <strong>💬 AI Chat Session</strong><br>
        <span style="color: #a5b4fc;">Discussed Newton's Laws</span><br>
        <span style="color: #64748b; font-size: 0.8rem;">3 days ago</span>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ─── Subject Breakdown ───────────────────────────────────────────────
st.subheader("📚 Subject Breakdown")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🧬</div>
        <div class="feature-title">Biology</div>
        <div class="feature-desc">4 topics • 3 quizzes • 45 flashcards</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🔢</div>
        <div class="feature-title">Mathematics</div>
        <div class="feature-desc">5 topics • 3 quizzes • 62 flashcards</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🏛️</div>
        <div class="feature-title">History</div>
        <div class="feature-desc">3 topics • 2 quizzes • 35 flashcards</div>
    </div>
    """, unsafe_allow_html=True)
