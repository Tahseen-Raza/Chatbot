import streamlit as st
from fuzzywuzzy import fuzz

st.set_page_config(page_title="Chatbot", layout="centered")
st.title("🤖 Smart Python Chatbot")

# Store chat history
if "history" not in st.session_state:
    st.session_state.history = []

def chatbot_response(user_input):
    user_input = user_input.lower()
    responses = {
        "hello": "Salam! Kya haal hai? 😊",
        "how are you": "Main theek hoon, tum sunao?",
        "your name": "Main ek Python Chatbot hoon.",
        "bye": "Khuda Hafiz! Phir milenge.",
        "help": "Tum hello, how are you, ya bye keh sakte ho."
    }

    for key in responses:
        if fuzz.partial_ratio(user_input, key) > 80:
            return responses[key]
    return "Mujhe samajh nahi aaya. Zra dubara poochho."

# Chat UI using form
with st.form(key="chat_form", clear_on_submit=True):
    user_input = st.text_input("You:")
    submitted = st.form_submit_button("Send")

if submitted and user_input:
    reply = chatbot_response(user_input)
    st.session_state.history.append(("You", user_input))
    st.session_state.history.append(("Bot", reply))

# Show chat history
for sender, message in st.session_state.history:
    st.write(f"**{sender}:** {message}")
