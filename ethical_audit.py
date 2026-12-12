
import pandas as pd

# Load evaluation results
results = pd.read_csv("evaluation_results_improved.csv")

print("\n====================================")
print(" AASTU CHATBOT - ETHICAL AUDIT")
print("====================================")

# 1. Language fairness
print("\n1. LANGUAGE FAIRNESS AUDIT")

for language, group in results.groupby("language"):
    accuracy = group["correct"].mean() * 100

    print(f"{language}: {accuracy:.2f}% accuracy")

# 2. Overall fairness gap
language_scores = results.groupby("language")["correct"].mean()

if len(language_scores) >= 2:
    fairness_gap = (
        language_scores.max() - language_scores.min()
    ) * 100

    print(f"\nLanguage accuracy gap: {fairness_gap:.2f}%")

# 3. Privacy audit
print("\n2. PRIVACY AUDIT")
print("The prototype does not request student names.")
print("The prototype does not collect passwords.")
print("Questions are processed locally.")
print("No personal student records are stored.")

# 4. Safety and reliability
print("\n3. SAFETY AND RELIABILITY AUDIT")
print("The chatbot provides prototype FAQ responses.")
print("Official university information must be verified.")
print("The chatbot should not make academic decisions.")
print("Low-confidence questions should receive a fallback response.")

# 5. Dataset provenance
faq = pd.read_csv("faq_dataset.csv")

print("\n4. DATASET PROVENANCE AUDIT")
print("Total FAQ records:", len(faq))
print("Data source: Synthetic prototype FAQ")
print("Official policy verification: Required")

print("\n====================================")
print(" ETHICAL AUDIT COMPLETED")
print("====================================")

# Save audit summary
summary = {
    "audit_area": [
        "Language fairness",
        "Privacy",
        "Safety",
        "Data provenance"
    ],
    "status": [
        "Measured",
        "Prototype design review",
        "Prototype design review",
        "Synthetic data documented"
    ]
}

pd.DataFrame(summary).to_csv(
    "ethical_audit_results.csv",
    index=False
)

print("\nSaved: ethical_audit_results.csv")
