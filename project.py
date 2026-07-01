# app.py

import streamlit as st
import pickle
import re
import string

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="WhatsApp Scam Detector",
    page_icon="💬",
    layout="centered"
)

# =========================
# LOAD MODEL + TFIDF
# =========================
model = pickle.load(open("spam_model.pkl", "rb"))
vectorizer = pickle.load(open("tfidf_vectorizer.pkl", "rb"))

# =========================
# TEXT CLEANING
# =========================
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    return text

# =========================
# CUSTOM CSS
# =========================
st.markdown("""
<style>

html, body, [class*="css"] {
    font-family: 'Segoe UI', sans-serif;
}

/* Main background */
.stApp {
    background-color: #0b141a;
}

/* WhatsApp Header */
.whatsapp-header {
    background-color: #202c33;
    padding: 15px;
    border-radius: 10px 10px 0px 0px;
    display: flex;
    align-items: center;
    color: white;
    font-size: 22px;
    font-weight: bold;
}

/* Chat container */
.chat-container {
    background-color: #0b141a;
    padding: 20px;
    border-radius: 0px 0px 10px 10px;
    min-height: 500px;
}

/* User message bubble */
.user-bubble {
    background-color: #005c4b;
    color: white;
    padding: 12px;
    border-radius: 15px;
    margin-top: 15px;
    width: fit-content;
    max-width: 80%;
    margin-left: auto;
    font-size: 16px;
}

/* Bot message bubble */
.bot-bubble {
    background-color: #202c33;
    color: white;
    padding: 12px;
    border-radius: 15px;
    margin-top: 15px;
    width: fit-content;
    max-width: 80%;
    font-size: 16px;
}

/* Input box */
.stTextArea textarea {
    background-color: #202c33;
    color: white;
    border-radius: 10px;
    border: 1px solid #2a3942;
}

/* Button */
.stButton button {
    background-color: #25d366;
    color: white;
    border: none;
    border-radius: 10px;
    width: 100%;
    font-size: 18px;
    font-weight: bold;
    padding: 10px;
}

.stButton button:hover {
    background-color: #1ebe5d;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# =========================
# HEADER
# =========================
st.markdown("""
<div class="whatsapp-header">
    💬 WhatsApp Scam Detector
</div>
""", unsafe_allow_html=True)

# =========================
# CHAT AREA
# =========================
st.markdown('<div class="chat-container">', unsafe_allow_html=True)

message = st.text_area(
    "",
    placeholder="Type a WhatsApp message...",
    height=120
)

predict_btn = st.button("Analyse")

if predict_btn and message:

    # Display user message
    st.markdown(
        f"""
        <div class="user-bubble">
            {message}
        </div>
        """,
        unsafe_allow_html=True
    )

    # Clean + transform
    cleaned = clean_text(message)
    vectorized = vectorizer.transform([cleaned])

    # Prediction
    prediction = model.predict(vectorized)[0]

    if prediction == 1:
        response = "🚨 This message is SCAM"
    else:
        response = "✅ This message is NOT SCAM"

    # Bot response
    st.markdown(
        f"""
        <div class="bot-bubble">
            {response}
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("</div>", unsafe_allow_html=True)