
import streamlit as st
from google import genai

# Page configuration
st.set_page_config(
    page_title="Gemini AI Chatbot",
    page_icon="🤖"
)

# App title
st.title("🤖 Gemini AI Chatbot")
st.write("Ask anything and get an AI-powered response!")

# Get API key from Streamlit Secrets
try:
    api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    st.error("Gemini API key not found. Please configure Streamlit Secrets.")
    st.stop()

# Connect to Gemini
client = genai.Client(api_key=api_key)

# User input
prompt = st.text_input("Enter your question:")

# Generate response
if st.button("Generate Response"):
    if prompt.strip():
        try:
            with st.spinner("Generating response..."):
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

            st.subheader("AI Response")
            st.write(response.text)

        except Exception as e:
            st.error(f"Gemini API error: {e}")
    else:
        st.warning("Please enter a question first.")


