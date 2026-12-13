
import pandas as pd

audit = {
    "Ethical Issue": [
        "Privacy",
        "Language Bias",
        "Fairness",
        "Transparency",
        "Incorrect Answers"
    ],

    "Risk": [
        "Student personal information may be exposed.",
        "English may receive better support than Afaan Oromoo.",
        "Some students may receive inaccurate answers.",
        "Users may not know how the chatbot works.",
        "The chatbot may provide incorrect information."
    ],

    "Mitigation": [
        "Do not collect unnecessary personal data.",
        "Improve and balance both language datasets.",
        "Test both languages independently.",
        "Explain that the system uses TF-IDF and Cosine Similarity.",
        "Provide a fallback and official university contact."
    ]
}

df = pd.DataFrame(audit)

print("===== ETHICAL AUDIT =====")
print(df.to_string(index=False))

df.to_csv("ethical_audit.csv", index=False)

print("\nEthical audit completed!")
print("File saved: ethical_audit.csv")
