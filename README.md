<<<<<<< HEAD

# Bilingual AASTU Student Services Chatbot

## Project Title
A Retrieval-Based Question Answering Bot for AASTU Student Services Using TF-IDF and Cosine Similarity

## 1. Introduction
This project develops a bilingual retrieval-based question-answering chatbot for student services at Addis Ababa Science and Technology University (AASTU).

The chatbot supports:
- English
- Afaan Oromoo

It retrieves answers from a manually prepared prototype FAQ dataset using TF-IDF and cosine similarity.

This is an academic prototype and is not an official AASTU chatbot.

## 2. Objectives
- Develop a bilingual FAQ chatbot.
- Apply TF-IDF for text representation.
- Use cosine similarity for question matching.
- Evaluate retrieval performance.
- Examine language fairness, privacy, and reliability.

## 3. Technologies
- Python 3.12
- Pandas
- Scikit-learn
- Streamlit
- TF-IDF
- Cosine Similarity

## 4. Project Structure

```text
AASTU_QA_Chatbot/
│
├── app.py
├── chatbot.py
├── faq_dataset.csv
├── test_queries.csv
├── evaluate.py
├── improve_dataset.py
├── ethical_audit.py
├── evaluation_results.csv
├── evaluation_results_improved.csv
├── ethical_audit_results.csv
└── README.md
```

## 5. Installation

Install the required packages:

```bash
pip install pandas scikit-learn streamlit
```

## 6. Run the Application

```bash
streamlit run app.py
```

Open the browser at:

```text
http://localhost:8501
```

## 7. Methodology

The system uses:
1. FAQ dataset preparation.
2. Text preprocessing.
3. Word-level TF-IDF.
4. Character-level TF-IDF.
5. Cosine similarity.
6. Best-match FAQ retrieval.
7. Confidence threshold and fallback response.

## 8. Evaluation Results

Test queries: 20

| Metric | Result |
|---|---:|
| Accuracy | 90.0% |
| Precision | 0.850 |
| Recall | 0.900 |
| F1-score | 0.867 |

### Language Evaluation

| Language | Accuracy |
|---|---:|
| Afaan Oromoo | 100% |
| English | 80% |

These are preliminary results from a small test set and require further validation with more independent test queries.

## 9. Ethical Audit

### Language Fairness
A 20-percentage-point accuracy difference was observed between the two languages.

### Privacy
The prototype does not request student names or passwords and does not store personal student records.

### Safety
The chatbot is an academic information prototype. Official university policies must be verified through official university channels.

### Data Provenance
The 50 FAQ records are synthetic prototype data. They are not verified official university answers.

## 10. Limitations
- Small FAQ dataset.
- Limited paraphrase coverage.
- No connection to official university databases.
- Limited dialect and spelling variation coverage.
- Evaluation uses only 20 test queries.

## 11. Future Improvements
- Expand the bilingual FAQ dataset.
- Collect and validate official university information.
- Increase independent test queries.
- Improve Afaan Oromoo spelling and dialect coverage.
- Add administrator tools for FAQ management.
- Conduct usability testing.

## 12. Conclusion
The project demonstrates a bilingual retrieval-based chatbot using TF-IDF and cosine similarity. Preliminary evaluation achieved 90% accuracy and an F1-score of 0.867 on 20 test queries.

The prototype provides a foundation for further development of bilingual university student support systems.

## 13. Academic Disclaimer
This system is developed for educational and research purposes. It is not an official AASTU service. Users should verify important information through official university channels.
=======

# Bilingual AASTU Student Services Chatbot

## Project Title
A Retrieval-Based Question Answering Bot for AASTU Student Services Using TF-IDF and Cosine Similarity

## 1. Introduction
This project develops a bilingual retrieval-based question-answering chatbot for student services at Addis Ababa Science and Technology University (AASTU).

The chatbot supports:
- English
- Afaan Oromoo

It retrieves answers from a manually prepared prototype FAQ dataset using TF-IDF and cosine similarity.

This is an academic prototype and is not an official AASTU chatbot.

## 2. Objectives
- Develop a bilingual FAQ chatbot.
- Apply TF-IDF for text representation.
- Use cosine similarity for question matching.
- Evaluate retrieval performance.
- Examine language fairness, privacy, and reliability.

## 3. Technologies
- Python 3.12
- Pandas
- Scikit-learn
- Streamlit
- TF-IDF
- Cosine Similarity

## 4. Project Structure

```text
AASTU_QA_Chatbot/
│
├── app.py
├── chatbot.py
├── faq_dataset.csv
├── test_queries.csv
├── evaluate.py
├── improve_dataset.py
├── ethical_audit.py
├── evaluation_results.csv
├── evaluation_results_improved.csv
├── ethical_audit_results.csv
└── README.md
```

## 5. Installation

Install the required packages:

```bash
pip install pandas scikit-learn streamlit
```

## 6. Run the Application

```bash
streamlit run app.py
```

Open the browser at:

```text
http://localhost:8501
```

## 7. Methodology

The system uses:
1. FAQ dataset preparation.
2. Text preprocessing.
3. Word-level TF-IDF.
4. Character-level TF-IDF.
5. Cosine similarity.
6. Best-match FAQ retrieval.
7. Confidence threshold and fallback response.

## 8. Evaluation Results

Test queries: 20

| Metric | Result |
|---|---:|
| Accuracy | 90.0% |
| Precision | 0.850 |
| Recall | 0.900 |
| F1-score | 0.867 |

### Language Evaluation

| Language | Accuracy |
|---|---:|
| Afaan Oromoo | 100% |
| English | 80% |

These are preliminary results from a small test set and require further validation with more independent test queries.

## 9. Ethical Audit

### Language Fairness
A 20-percentage-point accuracy difference was observed between the two languages.

### Privacy
The prototype does not request student names or passwords and does not store personal student records.

### Safety
The chatbot is an academic information prototype. Official university policies must be verified through official university channels.

### Data Provenance
The 50 FAQ records are synthetic prototype data. They are not verified official university answers.

## 10. Limitations
- Small FAQ dataset.
- Limited paraphrase coverage.
- No connection to official university databases.
- Limited dialect and spelling variation coverage.
- Evaluation uses only 20 test queries.

## 11. Future Improvements
- Expand the bilingual FAQ dataset.
- Collect and validate official university information.
- Increase independent test queries.
- Improve Afaan Oromoo spelling and dialect coverage.
- Add administrator tools for FAQ management.
- Conduct usability testing.

## 12. Conclusion
The project demonstrates a bilingual retrieval-based chatbot using TF-IDF and cosine similarity. Preliminary evaluation achieved 90% accuracy and an F1-score of 0.867 on 20 test queries.

The prototype provides a foundation for further development of bilingual university student support systems.

## 13. Academic Disclaimer
This system is developed for educational and research purposes. It is not an official AASTU service. Users should verify important information through official university channels.
>>>>>>> 3b09ed5d16ddb7fa368e9954367556d94a12ee03
