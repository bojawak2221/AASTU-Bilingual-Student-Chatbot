
import streamlit as st
from chatbot import AASTUChatbot

st.set_page_config(
    page_title="AASTU Student Services Chatbot",
    page_icon="🎓",
    layout="centered"
)

@st.cache_resource
def load_chatbot():
    return AASTUChatbot("faq_dataset.csv")

bot = load_chatbot()

st.title("🎓 AASTU Student Services Chatbot")
st.write(
    "A bilingual FAQ chatbot for English and Afaan Oromoo."
)

language = st.selectbox(
    "Choose your language / Afaan filadhu",
    ["English", "Afaan Oromoo"]
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input("Enter your question...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    answer, score = bot.get_response(question, language)

    response = f"{answer}\n\nSimilarity score: {score:.3f}"

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    st.rerun()

if st.button("Clear conversation"):
    st.session_state.messages = []
    st.rerun()

st.divider()
st.caption(
    "Academic prototype only. Verify university policies "
    "through official AASTU channels."
)
