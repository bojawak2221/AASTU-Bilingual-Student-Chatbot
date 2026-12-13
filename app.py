
import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Page configuration
st.set_page_config(
    page_title="AASTU Student Services Chatbot",
    page_icon="🎓",
    layout="centered"
)

# Load dataset
df = pd.read_csv("chatbot_dataset.csv")

# Train TF-IDF
vectorizer = TfidfVectorizer(
    analyzer="char_wb",
    ngram_range=(2, 5)
)

X = vectorizer.fit_transform(df["question"].astype(str))

# Chatbot function
def get_answer(user_question):

    user_vector = vectorizer.transform([user_question])

    similarities = cosine_similarity(user_vector, X)

    best_index = similarities.argmax()
    score = similarities[0][best_index]

    if score < 0.15:
        return "Sorry, I could not understand. Please contact the university."

    return df.iloc[best_index]["answer"]


# Interface
st.title("🎓 AASTU Student Services Chatbot")

st.write(
    "Welcome! Ask questions in English or Afaan Oromoo."
)

st.info(
    "This is an academic prototype using TF-IDF "
    "and Cosine Similarity."
)

# Language selection
language = st.selectbox(
    "Select Language / Afaan filadhu",
    ["English", "Afaan Oromoo"]
)

if language == "English":
    question = st.text_input(
        "Enter your question:"
    )
else:
    question = st.text_input(
        "Gaaffii kee barreessi:"
    )

if st.button("Get Answer / Deebii argadhu"):

    if question.strip():

        answer = get_answer(question)

        st.success("Chatbot Answer:")

        st.write(answer)

    else:
        st.warning("Please enter a question.")

st.divider()

st.caption(
    "AASTU Bilingual Student Services Chatbot | NLP Assignment 2"
)
