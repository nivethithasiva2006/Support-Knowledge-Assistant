
# NovaDesk – Model Limitations

## 1. Model Limitations
- TF-IDF uses word frequency and does not understand meaning like a language model.
- Similar questions with different wording may receive low similarity scores.
- The model cannot generate new answers.
- The confidence score is a similarity score, not a probability.

## 2. Knowledge Base Limitations
- The knowledge base contains only nine simulated support articles.
- Answers are limited to the information in knowledge_base.csv.
- Missing or outdated articles can result in incorrect or incomplete responses.

## 3. Language Limitations
- The current system is designed for English questions.
- Other languages and spelling variations may not match reliably.

## 4. Human Support Fallback
- Questions below the configured similarity threshold are referred to human support.
- A human support process is not connected to this prototype; the application only displays the referral message.

## 5. Data and Privacy
- The system uses the supplied project knowledge base.
- No external customer datasets or unlicensed training data are used.
- Customer questions are processed locally by the application.
- No automatic customer data collection or external API integration is implemented.

## 6. Future Improvements
- Expand and review the knowledge base.
- Add more test cases and evaluate matching accuracy.
- Support multiple languages.
- Add a real human support integration.
- Consider semantic embeddings for better matching.
