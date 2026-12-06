import streamlit as st

st.set_page_config(
    page_title="Python Information Chatbot",
    page_icon="🐍",
    layout="wide"
)

# Knowledge Base
pairs = {
    "what is python": "Python is a high-level, interpreted programming language.",
    "what is variable": "A variable is used to store data in Python.",
    "what is dictionary": "A dictionary stores data in key-value pairs.",
    "what is list": "A list is an ordered and mutable collection.",
    "what is tuple": "A tuple is an ordered and immutable collection.",
    "what is function": "A function is a reusable block of code.",
    "what is loop": "A loop is used to execute code repeatedly."
}

# Session State
if "history" not in st.session_state:
    st.session_state.history = []

if "selected_chat" not in st.session_state:
    st.session_state.selected_chat = None

# Sidebar
st.sidebar.title("💬 Chat History")

if st.sidebar.button("➕ New Chat"):
    st.session_state.selected_chat = None
    st.rerun()

for i, chat in enumerate(st.session_state.history):
    if st.sidebar.button(
        chat["question"],
        key=f"history_{i}",
        use_container_width=True
    ):
        st.session_state.selected_chat = i
        st.rerun()

st.sidebar.markdown("---")

if st.sidebar.button("🗑 Clear History"):
    st.session_state.history = []
    st.session_state.selected_chat = None
    st.rerun()

# Main Page
st.title("🐍 Python Information Chatbot")

# NEW CHAT SCREEN
if st.session_state.selected_chat is None:

    st.subheader("Ask a New Question")

    question = st.text_input("Ask Question")

    if st.button("Send") and question:

        answer = pairs.get(
            question.lower().strip(),
            "Sorry, I don't know the answer."
        )

        st.session_state.history.append({
            "question": question,
            "answer": answer
        })

        st.session_state.selected_chat = (
            len(st.session_state.history) - 1
        )

        st.rerun()

# HISTORY SCREEN
else:

    chat = st.session_state.history[
        st.session_state.selected_chat
    ]

    st.subheader("💬 Conversation")

    with st.chat_message("user"):
        st.write(chat["question"])

    with st.chat_message("assistant"):
        st.write(chat["answer"])
