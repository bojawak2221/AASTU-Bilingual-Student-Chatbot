import pandas as pd

data = {
    "question": [
        "Where is AASTU located?",
        "How can I register?",
        "What programs does AASTU offer?",
        "Where is the library?",
        "How can I contact the university?",
        "AASTU eessa argama?",
        "Akkamittan galmaa'a?",
        "Yuunivarsiitiin AASTU sagantaalee barnootaa maalii qaba?",
        "Mana kitaabaa eessa jira?",
        "Akkamittan yunivarsiiticha qunnamuu danda'a?"
    ],

    "answer": [
        "AASTU is located in Addis Ababa, Ethiopia.",
        "You can register through the university registration office.",
        "AASTU offers engineering, technology and science programs.",
        "The university library provides academic learning resources.",
        "Contact the university through its official communication channels.",
        "AASTU Finfinnee, Itoophiyaa keessatti argama.",
        "Waajjira galmee yunivarsiitichaa deemuun galmaa'uu dandeessa.",
        "AASTU sagantaalee Engineering, Technology fi Science qaba.",
        "Mana kitaabaa yunivarsiitichaa keessatti argama.",
        "Karaa qunnamtii ofiisaa yunivarsiitichaa fayyadamuu dandeessa."
    ],

    "language": [
        "English", "English", "English", "English", "English",
        "Afaan Oromoo", "Afaan Oromoo", "Afaan Oromoo",
        "Afaan Oromoo", "Afaan Oromoo"
    ]
}

df = pd.DataFrame(data)

df.to_csv("chatbot_dataset.csv", index=False)

print("Dataset created successfully!")
print(df)
print("\nDataset shape:", df.shape)
print("\nLanguage distribution:")
print(df["language"].value_counts())