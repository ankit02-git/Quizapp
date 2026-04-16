import streamlit as st
import requests

st.set_page_config(page_title="MedAssist AI", layout="wide")

st.title("🏥 MedAssist AI")
st.write("Your AI Healthcare Assistant")

if "chat" not in st.session_state:
    st.session_state.chat = []

user_input = st.chat_input("Type your message...")

if user_input:
    st.session_state.chat.append(("user", user_input))

    try:
        res = requests.post(
            "http://127.0.0.1:8000/chat",
            json={"message": user_input}
        )
        reply = res.json()["response"]
    except:
        reply = "Backend not running."

    st.session_state.chat.append(("bot", reply))

for role, msg in st.session_state.chat:
    with st.chat_message(role):
        st.write(msg)