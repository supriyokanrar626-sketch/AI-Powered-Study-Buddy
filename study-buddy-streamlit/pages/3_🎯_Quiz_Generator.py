import streamlit as st
import google.generativeai as genai
from utils import inject_custom_css
import json
import os

st.set_page_config(page_title="Quiz Generator - StudyBuddy", page_icon="🎯", layout="wide")
inject_custom_css()

st.markdown('<h2 class="section-header">🎯 Quiz Generator</h2>', unsafe_allow_html=True)
st.markdown('<p class="section-subheader">Test your knowledge with AI-generated quizzes on any topic.</p>', unsafe_allow_html=True)

# API Key
api_key = st.session_state.get("GEMINI_API_KEY") or os.environ.get("GEMINI_API_KEY")
try:
    if not api_key:
        api_key = st.secrets.get("GEMINI_API_KEY")
except Exception:
    pass

if not api_key:
    st.warning("⚠️ Please enter your Gemini API Key in the **sidebar on the Home page** to use the Quiz Generator.")
    st.stop()

genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-2.0-flash")

# Initialize session state
if "quiz_data" not in st.session_state:
    st.session_state.quiz_data = None
if "quiz_answers" not in st.session_state:
    st.session_state.quiz_answers = {}
if "quiz_submitted" not in st.session_state:
    st.session_state.quiz_submitted = False

# Setup form
if st.session_state.quiz_data is None:
    with st.container():
        st.subheader("⚙️ Configure Your Quiz")
        
        col1, col2 = st.columns(2)
        with col1:
            topic = st.text_input("📚 Topic / Subject", placeholder="e.g., Molecular Biology, World War II...")
            difficulty = st.selectbox("📈 Difficulty", ["Easy", "Medium", "Hard"])
        with col2:
            num_questions = st.selectbox("🔢 Number of Questions", [3, 5, 10], index=1)
        
        if st.button("🚀 Generate Quiz", use_container_width=True, disabled=not topic):
            with st.spinner("🧠 AI is generating your quiz..."):
                prompt = f"""Generate exactly {num_questions} multiple-choice quiz questions about "{topic}" at {difficulty} difficulty level.

Return ONLY a valid JSON array with this exact format, no other text:
[
  {{
    "question": "The question text?",
    "options": ["Option A", "Option B", "Option C", "Option D"],
    "correct": 0,
    "explanation": "Brief explanation of the correct answer."
  }}
]

The "correct" field should be the index (0-3) of the correct option.
Make the questions educational and challenging for the {difficulty} level.
Return ONLY the JSON array, no markdown formatting."""

                try:
                    response = model.generate_content(prompt)
                    response_text = response.text.strip()
                    
                    # Clean up response
                    if response_text.startswith("```"):
                        response_text = response_text.split("\n", 1)[1]
                        response_text = response_text.rsplit("```", 1)[0]
                    
                    quiz = json.loads(response_text)
                    st.session_state.quiz_data = quiz
                    st.session_state.quiz_answers = {}
                    st.session_state.quiz_submitted = False
                    st.rerun()
                except json.JSONDecodeError:
                    st.error("❌ Failed to parse quiz from AI. Please try again.")
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")

# Quiz playing state
else:
    quiz = st.session_state.quiz_data
    
    # Progress
    total = len(quiz)
    answered = len(st.session_state.quiz_answers)
    st.progress(answered / total, text=f"Question {min(answered + 1, total)} of {total}")
    
    if not st.session_state.quiz_submitted:
        # Display questions
        for i, q in enumerate(quiz):
            st.markdown(f"### Q{i+1}. {q['question']}")
            
            selected = st.radio(
                f"Select your answer for Q{i+1}:",
                options=q["options"],
                key=f"q_{i}",
                index=None,
                label_visibility="collapsed"
            )
            
            if selected is not None:
                st.session_state.quiz_answers[i] = q["options"].index(selected)
            
            st.divider()
        
        # Submit button
        col1, col2, col3 = st.columns([2, 1, 2])
        with col2:
            if st.button("✅ Submit Quiz", use_container_width=True, disabled=len(st.session_state.quiz_answers) < total):
                st.session_state.quiz_submitted = True
                st.rerun()
    
    else:
        # Results
        score = 0
        for i, q in enumerate(quiz):
            user_answer = st.session_state.quiz_answers.get(i, -1)
            is_correct = user_answer == q["correct"]
            if is_correct:
                score += 1
            
            if is_correct:
                st.markdown(f'<div class="quiz-option quiz-correct">✅ <strong>Q{i+1}. {q["question"]}</strong><br>Your answer: {q["options"][user_answer]} — Correct!</div>', unsafe_allow_html=True)
            else:
                correct_text = q["options"][q["correct"]]
                user_text = q["options"][user_answer] if user_answer >= 0 else "Not answered"
                st.markdown(f'<div class="quiz-option quiz-incorrect">❌ <strong>Q{i+1}. {q["question"]}</strong><br>Your answer: {user_text}<br>✅ Correct: {correct_text}</div>', unsafe_allow_html=True)
            
            st.info(f"💡 **Explanation:** {q['explanation']}")
            st.markdown("")
        
        # Score card
        percentage = round((score / total) * 100)
        st.markdown("---")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">{percentage}%</div>
                <div class="metric-label">Score</div>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">{score}/{total}</div>
                <div class="metric-label">Correct Answers</div>
            </div>
            """, unsafe_allow_html=True)
        with col3:
            emoji = "🏆" if percentage >= 80 else "👍" if percentage >= 50 else "📖"
            grade = "Excellent!" if percentage >= 80 else "Good Job!" if percentage >= 50 else "Keep Studying!"
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">{emoji}</div>
                <div class="metric-label">{grade}</div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("")
        col1, col2, col3 = st.columns([2, 1, 2])
        with col2:
            if st.button("🔄 Try Another Quiz", use_container_width=True):
                st.session_state.quiz_data = None
                st.session_state.quiz_answers = {}
                st.session_state.quiz_submitted = False
                st.rerun()
