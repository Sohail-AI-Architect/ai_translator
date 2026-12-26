import os
from pathlib import Path

import google.generativeai as genai
import streamlit as st
from dotenv import load_dotenv

# Load environment variables
load_dotenv(Path(__file__).with_name(".env"), override=False, interpolate=False)
api_key = os.getenv("GEMINI_API_KEY", "").strip()

# Supported Languages
languages = [
    "Urdu",
    "French",
    "Spanish",
    "German",
    "Chinese",
    "Japanese",
    "Korean",
    "Arabic",
    "Portuguese",
    "Russian",
    "Hindi",
    "Bengali",
    "Turkish",
    "Italian",
    "Dutch",
    "Greek",
    "Polish",
    "Swedish",
    "Thai",
    "Vietnamese",
    "Hebrew",
    "Malay",
    "Czech",
    "Romanian",
    "Finnish",
]

# Streamlit UI
st.set_page_config(page_title="AI Translator", layout="centered")
st.title("🌐 AI Translator")
st.write(
    "Created by **Sohail Nawaz** – Translate your English text into various languages using Gemini AI."
)

text = st.text_area("Enter English text to translate:", height=150)
lang = st.selectbox("Select target language:", languages)
btn = st.button("Translate")

if not api_key:
    st.error("Set GEMINI_API_KEY on the server before translating.")
    st.stop()

if btn and not text.strip():
    st.warning("Please enter some text to translate.")
elif btn and api_key:
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-1.5-flash")
        prompt = f"Translate the following text to {lang}:\n\n{text}"
        response = model.generate_content(prompt, request_options={"timeout": 30})
        result = response.text
    except Exception:  # noqa: BLE001 - keep all SDK exceptions inside the provider boundary.
        st.error("Translation is temporarily unavailable. Please try again.")
    else:
        st.success(f"✅ Translated to {lang}")
        st.text(result)
