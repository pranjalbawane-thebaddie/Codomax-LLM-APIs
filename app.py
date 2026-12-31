
import streamlit as st
from openai import OpenAI

st.set_page_config(
    page_title="Codomax AI Chatbot",
    page_icon="🤖"
)

st.title("🤖 Codomax AI Chatbot")
st.caption("LLM APIs & Application Development")

with st.sidebar:
    st.header("Chat Settings")
    instructions = st.text_area(
        "Custom instructions",
        value="You are a helpful AI assistant. Give clear and simple answers."
    )

    if st.button("New Chat"):
        st.session_state.messages = []
        st.rerun()

    st.subheader("Conversation History")

    if st.button("Clear History"):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

api_key = st.secrets.get("OPENAI_API_KEY", "")

if not api_key:
    st.info(
        "API key is not configured yet. "
        "Add OPENAI_API_KEY in Streamlit Secrets after deployment."
    )

prompt = st.chat_input("Ask me anything...")

if prompt:
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    if not api_key:
        st.warning("Please configure your OpenAI API key to get AI responses.")
    else:
        try:
            client = OpenAI(api_key=api_key)

            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    response = client.chat.completions.create(
                        model="gpt-4o-mini",
                        messages=[
                            {"role": "system", "content": instructions}
                        ] + st.session_state.messages[-20:],
                        max_tokens=500,
                        temperature=0.7
                    )

                    answer = response.choices[0].message.content
                    st.markdown(answer)

            st.session_state.messages.append(
                {"role": "assistant", "content": answer}
            )

        except Exception as error:
            st.error(f"API Error: {error}")
