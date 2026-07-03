import google.generativeai as genai
import streamlit as st
import os

def get_gemini_model():
    """Configure and return a Gemini model instance."""
    api_key = None

    # Try Streamlit secrets first (for cloud deployment)
    try:
        api_key = st.secrets["GEMINI_API_KEY"]
    except Exception:
        pass

    # Fallback to environment variable (for local development)
    if not api_key:
        api_key = os.environ.get("GEMINI_API_KEY")

    if not api_key:
        return None

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-2.0-flash")
    return model


def ask_gemini(model, prompt, system_instruction=""):
    """Send a prompt to Gemini and return the response text."""
    try:
        full_prompt = f"{system_instruction}\n\n{prompt}" if system_instruction else prompt
        response = model.generate_content(full_prompt)
        return response.text
    except Exception as e:
        return f"❌ Error: {str(e)}"


def ask_gemini_chat(model, messages):
    """Send chat history to Gemini and return response text."""
    try:
        chat = model.start_chat(history=[])
        # Replay conversation history
        for msg in messages[:-1]:
            if msg["role"] == "user":
                chat.send_message(msg["content"])
        # Send the latest message
        last_msg = messages[-1]["content"]
        response = chat.send_message(last_msg)
        return response.text
    except Exception as e:
        return f"❌ Error: {str(e)}"


def inject_custom_css():
    """Inject custom CSS to make the app look premium."""
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Outfit:wght@400;500;600;700;800&display=swap');

    /* Global */
    .stApp {
        font-family: 'Inter', sans-serif;
    }

    /* Hide default streamlit elements for cleaner look */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Hero styling */
    .hero-container {
        text-align: center;
        padding: 4rem 2rem;
        background: linear-gradient(135deg, #1e1b4b 0%, #312e81 30%, #4c1d95 60%, #1e1b4b 100%);
        border-radius: 24px;
        margin-bottom: 2rem;
        border: 1px solid rgba(139, 92, 246, 0.3);
        box-shadow: 0 0 40px rgba(139, 92, 246, 0.15);
    }

    .hero-title {
        font-family: 'Outfit', sans-serif;
        font-size: 3.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #c4b5fd, #818cf8, #a78bfa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1rem;
        line-height: 1.2;
    }

    .hero-subtitle {
        font-size: 1.25rem;
        color: #a5b4fc;
        max-width: 600px;
        margin: 0 auto 2rem;
        line-height: 1.6;
    }

    /* Feature cards */
    .feature-card {
        background: rgba(30, 27, 75, 0.6);
        border: 1px solid rgba(139, 92, 246, 0.2);
        border-radius: 16px;
        padding: 2rem;
        text-align: center;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        backdrop-filter: blur(10px);
        height: 100%;
    }

    .feature-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 10px 30px rgba(139, 92, 246, 0.2);
    }

    .feature-icon {
        font-size: 2.5rem;
        margin-bottom: 1rem;
    }

    .feature-title {
        font-family: 'Outfit', sans-serif;
        font-size: 1.4rem;
        font-weight: 700;
        color: #e0e7ff;
        margin-bottom: 0.75rem;
    }

    .feature-desc {
        color: #a5b4fc;
        font-size: 0.95rem;
        line-height: 1.6;
    }

    /* Metric cards */
    .metric-card {
        background: linear-gradient(135deg, rgba(30, 27, 75, 0.8), rgba(49, 46, 129, 0.6));
        border: 1px solid rgba(139, 92, 246, 0.25);
        border-radius: 16px;
        padding: 1.5rem;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }

    .metric-value {
        font-family: 'Outfit', sans-serif;
        font-size: 2.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #c4b5fd, #818cf8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .metric-label {
        color: #a5b4fc;
        font-size: 0.95rem;
        font-weight: 500;
    }

    /* Quiz options */
    .quiz-option {
        background: rgba(30, 27, 75, 0.5);
        border: 1px solid rgba(139, 92, 246, 0.2);
        border-radius: 12px;
        padding: 1rem 1.5rem;
        margin-bottom: 0.75rem;
        cursor: pointer;
        transition: all 0.2s ease;
    }

    .quiz-option:hover {
        border-color: rgba(139, 92, 246, 0.6);
        background: rgba(49, 46, 129, 0.5);
    }

    .quiz-correct {
        background: rgba(16, 185, 129, 0.15) !important;
        border-color: #10b981 !important;
    }

    .quiz-incorrect {
        background: rgba(239, 68, 68, 0.15) !important;
        border-color: #ef4444 !important;
    }

    /* Flashcard */
    .flashcard-container {
        perspective: 1000px;
        width: 100%;
        max-width: 600px;
        margin: 0 auto;
    }

    .flashcard {
        background: linear-gradient(135deg, rgba(30, 27, 75, 0.9), rgba(49, 46, 129, 0.7));
        border: 1px solid rgba(139, 92, 246, 0.3);
        border-radius: 20px;
        padding: 4rem 3rem;
        text-align: center;
        min-height: 300px;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        box-shadow: 0 10px 40px rgba(0,0,0,0.3);
    }

    .flashcard-front {
        font-family: 'Outfit', sans-serif;
        font-size: 1.75rem;
        font-weight: 700;
        color: #e0e7ff;
        line-height: 1.4;
    }

    .flashcard-back {
        font-size: 1.15rem;
        color: #a5b4fc;
        line-height: 1.8;
    }

    /* Step section */
    .step-card {
        background: rgba(30, 27, 75, 0.5);
        border: 1px solid rgba(139, 92, 246, 0.15);
        border-radius: 16px;
        padding: 2rem;
        text-align: center;
    }

    .step-number {
        font-family: 'Outfit', sans-serif;
        font-size: 2rem;
        font-weight: 800;
        background: linear-gradient(135deg, #8b5cf6, #6366f1);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.75rem;
    }

    /* Timeline for planner */
    .timeline-item {
        border-left: 3px solid #8b5cf6;
        padding: 1rem 1.5rem;
        margin-left: 1rem;
        margin-bottom: 1rem;
        background: rgba(30, 27, 75, 0.4);
        border-radius: 0 12px 12px 0;
    }

    .timeline-item.completed {
        border-left-color: #10b981;
        opacity: 0.7;
    }

    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #7c3aed, #6366f1) !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 0.6rem 1.5rem !important;
        font-weight: 600 !important;
        transition: all 0.2s ease !important;
    }

    .stButton > button:hover {
        opacity: 0.9 !important;
        box-shadow: 0 4px 15px rgba(124, 58, 237, 0.4) !important;
    }

    /* Chat messages */
    .stChatMessage {
        border-radius: 16px !important;
    }

    /* Section header */
    .section-header {
        font-family: 'Outfit', sans-serif;
        text-align: center;
        margin-bottom: 0.5rem;
    }

    .section-subheader {
        text-align: center;
        color: #a5b4fc;
        margin-bottom: 2rem;
    }

    /* Activity item */
    .activity-item {
        background: rgba(30, 27, 75, 0.4);
        border: 1px solid rgba(139, 92, 246, 0.15);
        border-radius: 12px;
        padding: 1rem 1.25rem;
        margin-bottom: 0.75rem;
    }
    </style>
    """, unsafe_allow_html=True)
