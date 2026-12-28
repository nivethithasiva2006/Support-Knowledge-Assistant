
import csv
from pathlib import Path


class GroundingEvaluator:
    def __init__(self, csv_file="knowledge_base.csv"):
        self.csv_file = Path(__file__).parent / csv_file

        with open(
            self.csv_file,
            "r",
            encoding="utf-8-sig",
            newline=""
        ) as file:
            reader = csv.DictReader(file)
            self.articles = {
                article["kb_id"]: article
                for article in reader
            }

    def evaluate(self, result):

        # Check whether the model used the fallback
        if not result.get("matched", False):
            return {
                "grounded": False,
                "status": "SAFE_FALLBACK",
                "reason": (
                    "No suitable knowledge-base answer was found. "
                    "The assistant referred the question to human support."
                )
            }

        kb_id = result.get("kb_id")
        answer = result.get("answer")

        # Check whether the knowledge-base ID exists
        if kb_id not in self.articles:
            return {
                "grounded": False,
                "status": "UNSUPPORTED",
                "reason": "Knowledge-base ID does not exist."
            }

        approved_answer = self.articles[kb_id]["answer"]

        # Check whether the response matches the approved answer
        if answer != approved_answer:
            return {
                "grounded": False,
                "status": "UNSUPPORTED",
                "reason": (
                    "The response does not exactly match "
                    "the approved knowledge-base answer."
                )
            }

        return {
            "grounded": True,
            "status": "GROUNDED",
            "reason": (
                f"Response verified against {kb_id}."
            )
        }
