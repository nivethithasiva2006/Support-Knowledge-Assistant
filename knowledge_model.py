
import csv
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class KnowledgeModel:
    def __init__(self, csv_file="knowledge_base.csv", threshold=0.15):
        self.csv_file = Path(__file__).parent / csv_file
        self.threshold = threshold

        self.articles = []
        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            ngram_range=(1, 2),
            stop_words="english"
        )

        self.load_knowledge_base()

    def load_knowledge_base(self):
        with open(self.csv_file, "r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)
            self.articles = list(reader)

        if not self.articles:
            raise ValueError("Knowledge base is empty.")

        documents = [
            f"{article['intent']} {article['keywords'].replace('|', ' ')}"
            for article in self.articles
        ]

        self.article_vectors = self.vectorizer.fit_transform(documents)

    def get_answer(self, question):
        question_vector = self.vectorizer.transform([question])

        scores = cosine_similarity(
            question_vector,
            self.article_vectors
        ).flatten()

        best_index = scores.argmax()
        confidence = float(scores[best_index])

        if confidence < self.threshold:
            return {
                "matched": False,
                "message": "I could not find a suitable answer. Please contact human support.",
                "confidence": confidence
            }

        article = self.articles[best_index]

        return {
            "matched": True,
            "kb_id": article["kb_id"],
            "intent": article["intent"],
            "answer": article["answer"],
            "confidence": confidence
        }


if __name__ == "__main__":
    model = KnowledgeModel()

    print("NovaDesk Knowledge Model")
    print("Type 'exit' to stop.")

    while True:
        question = input("\nEnter your question: ")

        if question.lower() == "exit":
            break

        result = model.get_answer(question)

        if result["matched"]:
            print("\nIntent:", result["intent"])
            print("Knowledge Base ID:", result["kb_id"])
            print("Confidence:", round(result["confidence"], 3))
            print("Answer:", result["answer"])
        else:
            print("\n", result["message"])
            print("Confidence:", round(result["confidence"], 3))
