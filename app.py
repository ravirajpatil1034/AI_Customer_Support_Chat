
import streamlit as st
import requests

st.set_page_config(
    page_title="Siri Customer Support",
    page_icon="🤖"
)

st.title("🤖 Siri Customer Support")
st.caption("Powered by Llama 3.2 | Local AI")

# Load company knowledge
with open("knowledge_base.txt", "r", encoding="utf-8") as file:
    knowledge_base = file.read()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat
if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
user_message = st.chat_input("Ask about our company, plans or services...")

if user_message:

    with st.chat_message("user"):
        st.write(user_message)

    # Prepare previous conversation
    history = "\n".join(
        f'{m["role"]}: {m["content"]}'
        for m in st.session_state.messages
    )

    prompt = f"""
You are TechNova Solutions' official customer support assistant.

STRICT RULES:
1. Answer ONLY using the company knowledge base.
2. Never invent products, prices, plans or policies.
3. Never use information from your general knowledge as company facts.
4. If information is unavailable, say:
   "Sorry, this information is not available in our company records."
5. Answer politely and professionally.
6. Remember previous conversation.

COMPANY KNOWLEDGE BASE:
{knowledge_base}

PREVIOUS CONVERSATION:
{history}

CURRENT CUSTOMER QUESTION:
{user_message}

Provide your answer based strictly on the company knowledge base.
"""

    with st.chat_message("assistant"):
        with st.spinner("AI is thinking..."):

            try:
                response = requests.post(
                    "http://localhost:11434/api/generate",
                    json={
                        "model": "llama3.2",
                        "prompt": prompt,
                        "stream": False
                    },
                    timeout=120
                )

                response.raise_for_status()
                answer = response.json()["response"]

                st.write(answer)

                st.session_state.messages.append({
                    "role": "user",
                    "content": user_message
                })

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except requests.exceptions.RequestException as e:
                st.error(f"AI Connection Error: {e}")
