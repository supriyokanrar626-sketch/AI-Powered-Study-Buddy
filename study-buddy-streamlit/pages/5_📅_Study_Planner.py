import streamlit as st
import google.generativeai as genai
from utils import inject_custom_css
import os

st.set_page_config(page_title="Study Planner - StudyBuddy", page_icon="📅", layout="wide")
inject_custom_css()

st.markdown('<h2 class="section-header">📅 Study Planner</h2>', unsafe_allow_html=True)
st.markdown('<p class="section-subheader">Let AI organize your syllabus into a personalized daily study schedule.</p>', unsafe_allow_html=True)

# API Key
api_key = st.session_state.get("GEMINI_API_KEY") or os.environ.get("GEMINI_API_KEY")
try:
    if not api_key:
        api_key = st.secrets.get("GEMINI_API_KEY")
except Exception:
    pass

if not api_key:
    st.warning("⚠️ Please enter your Gemini API Key in the **sidebar on the Home page** to use the Study Planner.")
    st.stop()

genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-2.0-flash")

# Initialize
if "study_plan" not in st.session_state:
    st.session_state.study_plan = None

col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("📋 Plan Details")
    
    subject = st.text_input("📚 Subject / Exam Name", placeholder="e.g., Final Physics Exam")
    exam_date = st.date_input("📅 Exam Date")
    syllabus = st.text_area(
        "📖 Syllabus / Topics to Cover",
        height=200,
        placeholder="List your topics here, e.g.:\n- Newton's Laws of Motion\n- Thermodynamics\n- Wave Optics\n- Modern Physics"
    )
    hours_per_day = st.slider("⏰ Study Hours Per Day", 1, 8, 3)
    
    if st.button("🚀 Generate Study Plan", use_container_width=True, disabled=not (subject and syllabus)):
        with st.spinner("📅 AI is creating your personalized study plan..."):
            from datetime import date
            days_left = (exam_date - date.today()).days
            
            prompt = f"""Create a detailed daily study plan for a student preparing for "{subject}".

Details:
- Exam Date: {exam_date}
- Days remaining: {days_left} days
- Study hours per day: {hours_per_day} hours
- Syllabus/Topics: {syllabus}

Create a day-by-day study schedule in clean markdown format:
- Distribute topics logically across the available days
- Include revision days before the exam
- For each day, specify the topic, subtopics to cover, and suggested activities (reading, practice, etc.)
- Add motivational tips
- Format clearly with headers, bold text, and bullet points"""

            try:
                response = model.generate_content(prompt)
                st.session_state.study_plan = response.text
                st.rerun()
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")

with col2:
    st.subheader("📅 Your Study Plan")
    
    if st.session_state.study_plan:
        st.markdown(st.session_state.study_plan)
        
        st.divider()
        if st.button("🔄 Regenerate Plan"):
            st.session_state.study_plan = None
            st.rerun()
    else:
        st.info("👈 Fill out the details on the left and click **Generate Study Plan** to get your personalized schedule.")
