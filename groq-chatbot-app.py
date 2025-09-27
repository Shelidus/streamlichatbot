
import os
import streamlit as st
from groq import Groq

# 🎯 Set your Groq API key in environment variable before running:
os.environ["GROQ_API_KEY"]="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" ## Add API Key

# Initialize Groq client
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

# App UI
st.set_page_config(page_title="Groq Chatbot", page_icon="🤖", layout="centered")
st.title("🤖 Groq Chatbot with Streamlit")

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello 👋! I'm powered by Groq. Ask me anything!"}
    ]

# Display chat history
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.chat_message("user").markdown(msg["content"])
    else:
        st.chat_message("assistant").markdown(msg["content"])

# User input box
if prompt := st.chat_input("Type your message here..."):
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").markdown(prompt)

    # Call Groq API
    try:
        chat_completion = client.chat.completions.create(
            messages=st.session_state.messages,
            model="llama-3.3-70b-versatile",
        )

        reply = chat_completion.choices[0].message.content

    except Exception as e:
        reply = f"⚠️ Error: {e}"

    # Add assistant reply to history
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").markdown(reply)
