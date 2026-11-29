import os
import uuid
import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()
BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000").rstrip("/")

st.set_page_config(page_title="Universal Agent", page_icon="🤖", layout="centered")
st.title("🤖 Universal AI Agent")
st.caption("Powered by LangChain, OpenRouter (120B), FastAPI & LangSmith")

if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.subheader("Session Controls")
    if st.button("New Conversation"):
        st.session_state.thread_id = str(uuid.uuid4())
        st.session_state.messages = []
        st.rerun()
    st.markdown("**Available Tools:**")
    st.markdown(
        "- 🌦️ Live Weather\n- 🐍 Python Runner\n- 🔍 Tavily Search\n- 📧 Email Reports\n- 📁 File CRUD"
    )

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input(
    "Ask me to search, run Python, check weather, manage files, or email a report..."
):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking & running tools..."):
            try:
                res = requests.post(
                    f"{BACKEND_URL}/chat",
                    json={"message": prompt, "thread_id": st.session_state.thread_id},
                    timeout=120,
                )
                res.raise_for_status()
                reply = res.json()["reply"]
            except Exception as e:
                reply = f"⚠️ Error communicating with backend: {e}"

        st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})
