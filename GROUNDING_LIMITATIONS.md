
# NovaDesk – Grounding Evaluation Limitations

## 1. Exact Matching
- The evaluator checks exact answer matching.
- Correct answers with different wording may be marked unsupported.
- Semantic similarity is not evaluated.

## 2. Knowledge Base Limitations
- Evaluation depends entirely on knowledge_base.csv.
- Incorrect or outdated source articles may produce incorrect answers.
- The evaluator cannot independently verify factual accuracy.

## 3. Model Limitations
- TF-IDF uses word frequency and does not understand context.
- Similarity scores are not probabilities of correctness.
- The system does not generate new answers.

## 4. Fallback Limitations
- Unsupported questions receive a human-support referral.
- A real human-support service is not connected.

## 5. Data and Privacy
- Only the supplied project knowledge base is used.
- No external or unlicensed datasets are included.
- Evaluation is performed locally.

## 6. Future Improvements
- Add semantic answer evaluation.
- Expand the approved knowledge base.
- Test more customer questions.
- Add human review for uncertain responses.
- Evaluate factual accuracy with approved reference answers.
