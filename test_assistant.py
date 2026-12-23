import csv

# Load knowledge base
with open("knowledge_base.csv", "r", encoding="utf-8-sig") as file:
    knowledge_base = list(csv.DictReader(file))

# Load test cases
with open("test_cases.csv", "r", encoding="utf-8-sig") as file:
    test_cases = list(csv.DictReader(file))

passed = 0
failed = 0

print("=" * 55)
print("       NOVADESK AUTOMATED TESTING")
print("=" * 55)

for test in test_cases:

    question = test["question"].lower()
    expected = test["expected_intent"]

    found_intent = "Unknown"

    for article in knowledge_base:
        keywords = article["keywords"].split("|")

        if any(keyword.strip().lower() in question
               for keyword in keywords):
            found_intent = article["intent"]
            break

    if found_intent == expected:
        print(test["test_id"], "- PASS")
        passed += 1
    else:
        print(test["test_id"], "- FAIL")
        print("Expected:", expected)
        print("Found:", found_intent)
        failed += 1

print("\n" + "=" * 55)
print("TEST SUMMARY")
print("=" * 55)
print("Total tests:", len(test_cases))
print("Passed:", passed)
print("Failed:", failed)

if failed == 0:
    print("Result: ALL TESTS PASSED")
else:
    print("Result: SOME TESTS FAILED")
