
import streamlit as st
from google import genai

st.set_page_config(page_title="Gemini Connection Test")

st.title("🤖 BILLWISE AI - Gemini Test")

if st.button("Test Gemini Connection"):

    try:
        client = genai.Client(
            api_key=st.secrets["GEMINI_API_KEY"]
        )

        response = client.models.generate_content(
            model=st.secrets["GEMINI_MODEL"],
            contents="Reply: BILLWISE AI Gemini connection successful!"
        )

        st.success(response.text)

    except Exception as e:
        st.error(f"Connection failed: {e}")
