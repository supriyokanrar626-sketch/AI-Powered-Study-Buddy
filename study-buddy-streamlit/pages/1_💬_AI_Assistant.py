import streamlit as st
import google.generativeai as genai
from utils import inject_custom_css, get_gemini_model
import os

st.set_page_config(page_title="AI Assistant - StudyBuddy", page_icon="💬", layout="wide")
inject_custom_css()

st.markdown('<h2 class="section-header">💬 AI Study Assistant</h2>', unsafe_allow_html=True)
st.markdown('<p class="section-subheader">Ask anything, and I\'ll explain it clearly and simply.</p>', unsafe_allow_html=True)

# API Key handling
api_key = st.session_state.get("GEMINI_API_KEY") or os.environ.get("GEMINI_API_KEY")

try:
    if not api_key:
        api_key = st.secrets.get("GEMINI_API_KEY")
except Exception:
    pass

if not api_key:
    st.warning("⚠️ Please enter your Gemini API Key in the **sidebar on the Home page** to use the AI Assistant.")
    st.stop()

# Configure Gemini
genai.configure(api_key=api_key)
model = genai.GenerativeModel(
    "gemini-2.0-flash",
    system_instruction="You are an expert, friendly AI Study Buddy for students. Explain concepts clearly, concisely, and educationally. Use markdown formatting like **bold**, bullet lists, code blocks, and headers where appropriate. Always be encouraging and supportive."
)

# Initialize chat history
if "chat_messages" not in st.session_state:
    st.session_state.chat_messages = [
        {"role": "assistant", "content": "Hi there! 👋 I'm your AI Study Buddy powered by Google Gemini.\n\nI can help you with:\n- 📚 **Explaining concepts** in any subject\n- 🧮 **Solving problems** step-by-step\n- 📝 **Summarizing topics** for quick revision\n- 💡 **Answering questions** in simple language\n\nWhat would you like to learn today?"}
    ]

if "gemini_chat" not in st.session_state:
    st.session_state.gemini_chat = model.start_chat(history=[])

# Display chat messages
for msg in st.session_state.chat_messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
if user_input := st.chat_input("Ask me anything... (e.g., What is a cell?)"):
    # Display user message
    st.session_state.chat_messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Get AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = st.session_state.gemini_chat.send_message(user_input)
                ai_response = response.text
            except Exception as e:
                ai_response = f"❌ Sorry, I encountered an error: {str(e)}"
        
        st.markdown(ai_response)
        st.session_state.chat_messages.append({"role": "assistant", "content": ai_response})

# Sidebar with chat controls
with st.sidebar:
    st.markdown("### 💬 Chat Controls")
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.chat_messages = [
            {"role": "assistant", "content": "Chat cleared! What would you like to learn now?"}
        ]
        st.session_state.gemini_chat = model.start_chat(history=[])
        st.rerun()
    
    st.divider()
    st.markdown("**💡 Try asking:**")
    st.markdown("- What is photosynthesis?")
    st.markdown("- Explain Newton's laws")
    st.markdown("- What is machine learning?")
    st.markdown("- Solve: 2x + 5 = 15")
