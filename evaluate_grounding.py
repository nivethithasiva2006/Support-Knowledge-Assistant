
from knowledge_model import KnowledgeModel
from grounding_evaluator import GroundingEvaluator


model = KnowledgeModel()
evaluator = GroundingEvaluator()

test_questions = [
    "I want to reset my password",
    "I need my money back",
    "I want to upgrade my plan",
    "What is the weather today?"
]

print("=" * 60)
print("NOVADESK GROUNDED RESPONSE EVALUATION")
print("=" * 60)

for question in test_questions:
    result = model.get_answer(question)
    evaluation = evaluator.evaluate(result)

    print("\nCustomer question:", question)

    if result["matched"]:
        print("Knowledge Base ID:", result["kb_id"])
        print("Assistant response:", result["answer"])
    else:
        print("Assistant response:", result["message"])

    print("Evaluation status:", evaluation["status"])
    print("Grounded:", evaluation["grounded"])
    print("Reason:", evaluation["reason"])

    print("-" * 60)
