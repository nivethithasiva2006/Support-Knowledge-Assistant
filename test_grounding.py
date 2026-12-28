
import unittest

from knowledge_model import KnowledgeModel
from grounding_evaluator import GroundingEvaluator


class TestGroundingEvaluator(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.model = KnowledgeModel()
        cls.evaluator = GroundingEvaluator()

    def test_valid_answer_is_grounded(self):
        result = self.model.get_answer(
            "I want to reset my password"
        )
        evaluation = self.evaluator.evaluate(result)

        self.assertTrue(evaluation["grounded"])
        self.assertEqual(evaluation["status"], "GROUNDED")

    def test_modified_answer_is_unsupported(self):
        result = self.model.get_answer(
            "I want to reset my password"
        )
        result["answer"] = "You will receive a free subscription."

        evaluation = self.evaluator.evaluate(result)

        self.assertFalse(evaluation["grounded"])
        self.assertEqual(evaluation["status"], "UNSUPPORTED")

    def test_invalid_kb_id_is_unsupported(self):
        result = self.model.get_answer(
            "I want to reset my password"
        )
        result["kb_id"] = "KB99"

        evaluation = self.evaluator.evaluate(result)

        self.assertFalse(evaluation["grounded"])
        self.assertEqual(evaluation["status"], "UNSUPPORTED")

    def test_unknown_question_uses_safe_fallback(self):
        result = self.model.get_answer(
            "What is the weather today?"
        )
        evaluation = self.evaluator.evaluate(result)

        self.assertFalse(evaluation["grounded"])
        self.assertEqual(evaluation["status"], "SAFE_FALLBACK")


if __name__ == "__main__":
    unittest.main(verbosity=2)
