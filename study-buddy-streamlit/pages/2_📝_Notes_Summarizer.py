import streamlit as st
import google.generativeai as genai
from utils import inject_custom_css
import os

st.set_page_config(page_title="Notes Summarizer - StudyBuddy", page_icon="📝", layout="wide")
inject_custom_css()

st.markdown('<h2 class="section-header">📝 Notes Summarizer</h2>', unsafe_allow_html=True)
st.markdown('<p class="section-subheader">Paste your notes or upload a file — AI will summarize, extract keywords, or generate study material.</p>', unsafe_allow_html=True)

# API Key
api_key = st.session_state.get("GEMINI_API_KEY") or os.environ.get("GEMINI_API_KEY")
try:
    if not api_key:
        api_key = st.secrets.get("GEMINI_API_KEY")
except Exception:
    pass

if not api_key:
    st.warning("⚠️ Please enter your Gemini API Key in the **sidebar on the Home page** to use the Summarizer.")
    st.stop()

genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-2.0-flash")

# Input section
col1, col2 = st.columns([3, 2])

with col1:
    st.subheader("📄 Input Your Notes")
    
    uploaded_file = st.file_uploader("Upload a TXT or PDF file", type=["txt", "pdf"])
    
    text_input = st.text_area(
        "Or paste your text below:",
        height=300,
        placeholder="Paste your lecture notes, textbook content, or article here..."
    )
    
    # Read uploaded file
    if uploaded_file:
        if uploaded_file.type == "text/plain":
            text_input = uploaded_file.read().decode("utf-8")
            st.success(f"✅ Loaded {uploaded_file.name} ({len(text_input)} characters)")
        else:
            st.info("📄 PDF uploaded. Text extraction will be attempted.")
            try:
                text_input = uploaded_file.read().decode("utf-8", errors="ignore")
            except:
                st.error("Could not read PDF content. Please paste text manually.")

    st.divider()
    
    # Action buttons
    bcol1, bcol2, bcol3, bcol4 = st.columns(4)
    
    with bcol1:
        summarize = st.button("📋 Summarize", use_container_width=True)
    with bcol2:
        keywords = st.button("🔑 Keywords", use_container_width=True)
    with bcol3:
        gen_quiz = st.button("🎯 Gen Quiz", use_container_width=True)
    with bcol4:
        gen_flash = st.button("🧠 Flashcards", use_container_width=True)

with col2:
    st.subheader("📊 Result")
    
    if not text_input:
        st.info("👈 Enter or upload text, then click an action button.")
    else:
        if summarize:
            with st.spinner("AI is summarizing your notes..."):
                prompt = f"""Summarize the following notes into a clear, concise summary.
                Use bullet points and markdown formatting.
                Highlight the most important concepts.
                
                Notes:
                {text_input}"""
                response = model.generate_content(prompt)
                st.markdown("### 📋 Summary")
                st.markdown(response.text)
        
        elif keywords:
            with st.spinner("Extracting key concepts..."):
                prompt = f"""Extract the key concepts and important keywords from the following text.
                Present them as a structured list with brief descriptions.
                Use markdown formatting.
                
                Text:
                {text_input}"""
                response = model.generate_content(prompt)
                st.markdown("### 🔑 Key Concepts")
                st.markdown(response.text)
        
        elif gen_quiz:
            with st.spinner("Generating quiz questions..."):
                prompt = f"""Based on the following notes, generate 5 multiple-choice quiz questions.
                For each question, provide:
                - The question
                - 4 options (A, B, C, D)
                - The correct answer
                - A brief explanation
                
                Format in clean markdown.
                
                Notes:
                {text_input}"""
                response = model.generate_content(prompt)
                st.markdown("### 🎯 Generated Quiz")
                st.markdown(response.text)
        
        elif gen_flash:
            with st.spinner("Creating flashcards..."):
                prompt = f"""Based on the following notes, create 5 flashcards.
                Each flashcard should have:
                - **Front**: A question or term
                - **Back**: The answer or definition
                
                Format each flashcard clearly in markdown using headers.
                
                Notes:
                {text_input}"""
                response = model.generate_content(prompt)
                st.markdown("### 🧠 Generated Flashcards")
                st.markdown(response.text)
