import streamlit as st
import requests

BACKEND_URL = "http://localhost:8000/chat"

# --- PAGE CONFIG ---
st.set_page_config(page_title="DineAI", page_icon="🍔", layout="wide")
st.title("🍔 DineAI, your GoodFoods Concierge")
st.subheader("Your AI-powered restaurant assistant")

# --- SESSION STATE ---
if "conversation_history" not in st.session_state:
    st.session_state.conversation_history = ""

if "chat_log" not in st.session_state:
    st.session_state.chat_log = []

# --- INITIAL MESSAGE ---
if not st.session_state.chat_log:
    greeting = "Hello! I'm DineAI, your personal assistant for GoodFoods. How can I help you today?"
    st.session_state.chat_log.append(("Assistant", greeting))
    st.session_state.conversation_history = f"Assistant to Customer: {greeting}\n"

# --- DISPLAY CHAT ---
for sender, message in st.session_state.chat_log:
    avatar = "👤" if sender == "Customer" else "🤖"
    with st.chat_message(sender, avatar=avatar):
        st.write(message)

# --- INPUT ---
if user_input := st.chat_input("Ask about reservations, menus, or anything else..."):
    st.session_state.chat_log.append(("Customer", user_input))
    with st.chat_message("Customer", avatar="👤"):
        st.write(user_input)

    with st.chat_message("Assistant", avatar="🤖"):
        with st.spinner("DineAI is thinking..."):
            try:
                response = requests.post(
                    BACKEND_URL,
                    json={
                        "conversation_history": st.session_state.conversation_history,
                        "user_input": user_input,
                    },
                    timeout=60,
                )
                data = response.json()
                reply = data.get("reply", "Sorry, no reply received.")
                st.write(reply)

                # Update conversation history + log
                st.session_state.conversation_history = data.get(
                    "updated_history", st.session_state.conversation_history
                )
                st.session_state.chat_log.append(("Assistant", reply))
            except Exception as e:
                err_msg = "⚠️ Connection error. Please ensure the backend is running."
                st.error(err_msg)
                print(e)
