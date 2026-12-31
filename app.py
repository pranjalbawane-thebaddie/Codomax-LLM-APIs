
import streamlit as st
from google import genai
import os

st.set_page_config(page_title="AI Chatbot", page_icon="🤖")

st.title("🤖 Gemini AI Chatbot")
st.write("Ask anything and get an AI-powered response!")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Please set your Gemini API key in environment variables.")
    st.stop()

client = genai.Client(api_key=api_key)

prompt = st.text_input("Enter your question:")

if st.button("Generate Response"):
    if prompt:
        with st.spinner("Generating response..."):
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )
            st.write(response.text)

