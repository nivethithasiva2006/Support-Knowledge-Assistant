
import unittest

from knowledge_model import KnowledgeModel


class TestKnowledgeModel(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.model = KnowledgeModel()

    def test_login_question(self):
        result = self.model.get_answer(
            "I cannot access my account"
        )
        self.assertTrue(result["matched"])
        self.assertEqual(result["kb_id"], "KB01")

    def test_password_reset_question(self):
        result = self.model.get_answer(
            "I want to reset my password"
        )
        self.assertTrue(result["matched"])
        self.assertEqual(result["kb_id"], "KB02")

    def test_refund_question(self):
        result = self.model.get_answer(
            "I need my money back"
        )
        self.assertTrue(result["matched"])
        self.assertEqual(result["kb_id"], "KB05")

    def test_upgrade_question(self):
        result = self.model.get_answer(
            "I want to upgrade my plan"
        )
        self.assertTrue(result["matched"])
        self.assertEqual(result["kb_id"], "KB06")

    def test_unknown_question(self):
        result = self.model.get_answer(
            "What is the weather today?"
        )
        self.assertFalse(result["matched"])

    def test_answer_is_not_empty(self):
        result = self.model.get_answer(
            "I cannot access my account"
        )
        self.assertTrue(result["answer"].strip())


if __name__ == "__main__":
    unittest.main(verbosity=2)
