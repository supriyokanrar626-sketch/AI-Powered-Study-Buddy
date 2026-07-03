import streamlit as st
import google.generativeai as genai
from utils import inject_custom_css
import json
import os

st.set_page_config(page_title="Flashcards - StudyBuddy", page_icon="🧠", layout="wide")
inject_custom_css()

st.markdown('<h2 class="section-header">🧠 Flashcards</h2>', unsafe_allow_html=True)
st.markdown('<p class="section-subheader">Review key concepts with interactive flashcards. Generate them on any topic!</p>', unsafe_allow_html=True)

# API Key
api_key = st.session_state.get("GEMINI_API_KEY") or os.environ.get("GEMINI_API_KEY")
try:
    if not api_key:
        api_key = st.secrets.get("GEMINI_API_KEY")
except Exception:
    pass

if not api_key:
    st.warning("⚠️ Please enter your Gemini API Key in the **sidebar on the Home page** to generate flashcards.")
    st.stop()

genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-2.0-flash")

# Initialize session state
if "flashcard_deck" not in st.session_state:
    st.session_state.flashcard_deck = None
if "flashcard_index" not in st.session_state:
    st.session_state.flashcard_index = 0
if "flashcard_flipped" not in st.session_state:
    st.session_state.flashcard_flipped = False
if "flashcard_learned" not in st.session_state:
    st.session_state.flashcard_learned = set()

# Generate flashcards
if st.session_state.flashcard_deck is None:
    st.subheader("📚 Generate Flashcards")
    topic = st.text_input("Enter a topic:", placeholder="e.g., Cell Biology, Python Programming, French Revolution...")
    num_cards = st.selectbox("Number of cards:", [5, 10, 15], index=0)
    
    if st.button("⚡ Generate Flashcards", use_container_width=False, disabled=not topic):
        with st.spinner("🧠 AI is creating your flashcards..."):
            prompt = f"""Create exactly {num_cards} flashcards about "{topic}".

Return ONLY a valid JSON array with this exact format, no other text:
[
  {{
    "front": "Question or term on the front of the card",
    "back": "Answer or definition on the back of the card"
  }}
]

Make the flashcards educational and cover the key concepts of the topic.
Return ONLY the JSON array, no markdown formatting."""

            try:
                response = model.generate_content(prompt)
                response_text = response.text.strip()
                
                if response_text.startswith("```"):
                    response_text = response_text.split("\n", 1)[1]
                    response_text = response_text.rsplit("```", 1)[0]
                
                deck = json.loads(response_text)
                st.session_state.flashcard_deck = deck
                st.session_state.flashcard_index = 0
                st.session_state.flashcard_flipped = False
                st.session_state.flashcard_learned = set()
                st.rerun()
            except json.JSONDecodeError:
                st.error("❌ Failed to generate flashcards. Please try again.")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")

else:
    deck = st.session_state.flashcard_deck
    idx = st.session_state.flashcard_index
    total = len(deck)
    learned = st.session_state.flashcard_learned
    
    # Progress
    progress = len(learned) / total
    st.progress(progress, text=f"Mastered: {len(learned)} / {total}")
    
    # Current card
    card = deck[idx]
    is_learned = idx in learned
    
    # Display flashcard
    st.markdown("---")
    
    col1, col2, col3 = st.columns([1, 3, 1])
    with col2:
        if st.session_state.flashcard_flipped:
            # Show back (answer)
            st.markdown(f"""
            <div class="flashcard" style="border-color: rgba(16, 185, 129, 0.4);">
                <div style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">ANSWER • Card {idx+1}/{total}</div>
                <div class="flashcard-back">{card['back']}</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            # Show front (question)
            st.markdown(f"""
            <div class="flashcard">
                <div style="font-size: 0.85rem; color: #64748b; margin-bottom: 1rem;">QUESTION • Card {idx+1}/{total}</div>
                <div class="flashcard-front">{card['front']}</div>
                <div style="margin-top: 1.5rem; font-size: 0.85rem; color: #64748b;">👇 Click "Flip" to reveal answer</div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("")
    
    # Controls
    c1, c2, c3, c4, c5 = st.columns(5)
    
    with c1:
        if st.button("⬅️ Previous", use_container_width=True):
            st.session_state.flashcard_index = (idx - 1) % total
            st.session_state.flashcard_flipped = False
            st.rerun()
    
    with c2:
        if st.button("🔄 Flip", use_container_width=True):
            st.session_state.flashcard_flipped = not st.session_state.flashcard_flipped
            st.rerun()
    
    with c3:
        label = "✅ Mastered" if is_learned else "☐ Mark Mastered"
        if st.button(label, use_container_width=True):
            if is_learned:
                st.session_state.flashcard_learned.discard(idx)
            else:
                st.session_state.flashcard_learned.add(idx)
            st.rerun()
    
    with c4:
        if st.button("🔀 Shuffle", use_container_width=True):
            import random
            random.shuffle(st.session_state.flashcard_deck)
            st.session_state.flashcard_index = 0
            st.session_state.flashcard_flipped = False
            st.rerun()
    
    with c5:
        if st.button("➡️ Next", use_container_width=True):
            st.session_state.flashcard_index = (idx + 1) % total
            st.session_state.flashcard_flipped = False
            st.rerun()
    
    st.markdown("---")
    
    # Reset
    if st.button("🆕 Generate New Deck"):
        st.session_state.flashcard_deck = None
        st.session_state.flashcard_index = 0
        st.session_state.flashcard_flipped = False
        st.session_state.flashcard_learned = set()
        st.rerun()
