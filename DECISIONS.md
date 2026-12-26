
# NovaDesk – Model Integration Decisions

## 1. Project Objective
Integrate a text retrieval model with the existing NovaDesk customer support knowledge base to identify relevant support articles and return suitable answers.

## 2. Model Selection
Selected TF-IDF (Term Frequency–Inverse Document Frequency) with cosine similarity.

Reason:
- Lightweight and suitable for a small knowledge base.
- Does not require paid API access.
- Works with the existing CSV data.
- Easy to test and explain.

## 3. Knowledge Base Source
The existing project file `knowledge_base.csv` is the only knowledge source used.

It contains nine support articles covering login, password reset, registration, billing, refunds, subscriptions, cancellation, technical issues, and human support.

No external or unlicensed datasets were added.

## 4. Assumptions
- Knowledge-base answers are accurate for this simulated project.
- Customer questions are provided in English.
- Each article has an intent, keywords, and answer.
- The knowledge base is small and stored locally.
- Questions without a sufficiently strong match should be referred to human support.

## 5. Technical Decisions
- Python is used for application development.
- Scikit-learn provides TF-IDF vectorization.
- Cosine similarity measures question-to-article similarity.
- The matching threshold is set to 0.15.
- Tkinter provides the desktop interface.
- CSV is used for knowledge-base storage.

## 6. Matching Process
1. Load the CSV knowledge base.
2. Combine each article's intent and keywords.
3. Convert article text into TF-IDF vectors.
4. Convert the customer question into a vector.
5. Calculate cosine similarity.
6. Select the highest-scoring article.
7. Return its answer if the score meets the threshold.
8. Otherwise, recommend human support.

## 7. Limitations
- This is a retrieval model, not a generative AI model.
- It does not understand context like a large language model.
- Results depend on the keywords and article content.
- The current knowledge base supports English questions.
- The similarity score is not a probability of correctness.
- The model does not learn automatically from customer interactions.
