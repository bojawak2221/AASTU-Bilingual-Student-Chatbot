<<<<<<< HEAD

import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import FeatureUnion
from sklearn.metrics.pairwise import cosine_similarity


class AASTUChatbot:

    def __init__(self, dataset_path="faq_dataset.csv"):

        self.data = pd.read_csv(dataset_path)

        self.data["question"] = self.data["question"].fillna("")
        self.data["answer"] = self.data["answer"].fillna("")
        self.data["language"] = self.data["language"].fillna("English")

        self.models = {}

        # Train a separate model for each language
        for language in self.data["language"].unique():

            language_data = self.data[
                self.data["language"].str.lower() == language.lower()
            ]

            vectorizer = FeatureUnion([
                ("word", TfidfVectorizer(
                    lowercase=True,
                    ngram_range=(1, 2),
                    sublinear_tf=True
                )),

                ("char", TfidfVectorizer(
                    analyzer="char_wb",
                    ngram_range=(2, 5),
                    sublinear_tf=True
                ))
            ])

            vectors = vectorizer.fit_transform(
                language_data["question"]
            )

            self.models[language.lower()] = {
                "data": language_data,
                "vectorizer": vectorizer,
                "vectors": vectors
            }

    def get_response(self, user_question, language="English"):

        if not user_question.strip():
            return "Please enter a question.", 0.0

        model = self.models.get(language.lower())

        if model is None:

            return "Sorry, this language is not available.", 0.0

        vectorizer = model["vectorizer"]
        vectors = model["vectors"]
        data = model["data"]

        query_vector = vectorizer.transform([user_question])

        similarities = cosine_similarity(
            query_vector,
            vectors
        )[0]

        best_position = similarities.argmax()

        best_score = float(similarities[best_position])

        best_row = data.iloc[best_position]

        # Confidence threshold
        if best_score < 0.15:

            if language.lower() == "afaan oromoo":

                return (
                    "Dhiifama. Gaaffii kee sirriitti hin hubanne. "
                    "Maaloo gaaffii biraa gaafadhu.",
                    best_score
                )

            return (
                "Sorry, I could not understand your question. "
                "Please try asking in another way.",
                best_score
            )

        return best_row["answer"], best_score


if __name__ == "__main__":

    bot = AASTUChatbot()

    print("\n====================================")
    print(" AASTU STUDENT SERVICES CHATBOT")
    print("====================================")

    while True:

        print("\n1. English")
        print("2. Afaan Oromoo")
        print("3. Exit")

        choice = input("Select language: ").strip()

        if choice == "3":
            print("Thank you. Goodbye!")
            break

        if choice == "1":
            language = "English"

        elif choice == "2":
            language = "Afaan Oromoo"

        else:
            print("Invalid choice. Try again.")
            continue

        question = input("Enter your question: ")

        answer, confidence = bot.get_response(
            question,
            language
        )

        print("\nChatbot:", answer)
        print("Similarity score:", round(confidence, 3))
=======

import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import FeatureUnion
from sklearn.metrics.pairwise import cosine_similarity


class AASTUChatbot:

    def __init__(self, dataset_path="faq_dataset.csv"):

        self.data = pd.read_csv(dataset_path)

        self.data["question"] = self.data["question"].fillna("")
        self.data["answer"] = self.data["answer"].fillna("")
        self.data["language"] = self.data["language"].fillna("English")

        self.models = {}

        # Train a separate model for each language
        for language in self.data["language"].unique():

            language_data = self.data[
                self.data["language"].str.lower() == language.lower()
            ]

            vectorizer = FeatureUnion([
                ("word", TfidfVectorizer(
                    lowercase=True,
                    ngram_range=(1, 2),
                    sublinear_tf=True
                )),

                ("char", TfidfVectorizer(
                    analyzer="char_wb",
                    ngram_range=(2, 5),
                    sublinear_tf=True
                ))
            ])

            vectors = vectorizer.fit_transform(
                language_data["question"]
            )

            self.models[language.lower()] = {
                "data": language_data,
                "vectorizer": vectorizer,
                "vectors": vectors
            }

    def get_response(self, user_question, language="English"):

        if not user_question.strip():
            return "Please enter a question.", 0.0

        model = self.models.get(language.lower())

        if model is None:

            return "Sorry, this language is not available.", 0.0

        vectorizer = model["vectorizer"]
        vectors = model["vectors"]
        data = model["data"]

        query_vector = vectorizer.transform([user_question])

        similarities = cosine_similarity(
            query_vector,
            vectors
        )[0]

        best_position = similarities.argmax()

        best_score = float(similarities[best_position])

        best_row = data.iloc[best_position]

        # Confidence threshold
        if best_score < 0.15:

            if language.lower() == "afaan oromoo":

                return (
                    "Dhiifama. Gaaffii kee sirriitti hin hubanne. "
                    "Maaloo gaaffii biraa gaafadhu.",
                    best_score
                )

            return (
                "Sorry, I could not understand your question. "
                "Please try asking in another way.",
                best_score
            )

        return best_row["answer"], best_score


if __name__ == "__main__":

    bot = AASTUChatbot()

    print("\n====================================")
    print(" AASTU STUDENT SERVICES CHATBOT")
    print("====================================")

    while True:

        print("\n1. English")
        print("2. Afaan Oromoo")
        print("3. Exit")

        choice = input("Select language: ").strip()

        if choice == "3":
            print("Thank you. Goodbye!")
            break

        if choice == "1":
            language = "English"

        elif choice == "2":
            language = "Afaan Oromoo"

        else:
            print("Invalid choice. Try again.")
            continue

        question = input("Enter your question: ")

        answer, confidence = bot.get_response(
            question,
            language
        )

        print("\nChatbot:", answer)
        print("Similarity score:", round(confidence, 3))
>>>>>>> 3b09ed5d16ddb7fa368e9954367556d94a12ee03
