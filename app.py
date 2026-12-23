
import csv

print("=" * 50)
print("   NOVADESK SUPPORT KNOWLEDGE ASSISTANT")
print("=" * 50)

knowledge_base = []

with open("knowledge_base.csv", "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    print("CSV columns:", reader.fieldnames)

    for row in reader:
        knowledge_base.append(row)

print("Knowledge base loaded successfully!")
print("Total articles:", len(knowledge_base))

while True:
    question = input("\nEnter your support question (or type exit): ")

    if question.strip().lower() == "exit":
        print("Thank you for using NovaDesk!")
        break

    question = question.lower().strip()
    matched = False

    for article in knowledge_base:
        keywords = article.get("keywords", "").split("|")

        for keyword in keywords:
            if keyword.strip().lower() in question:
                print("\nAnswer found!")
                print("Category:", article.get("intent", "Unknown"))
                print("Knowledge Base ID:", article.get("kb_id", "Unknown"))
                print("Answer:", article.get("answer", "No answer available."))

                matched = True
                break

        if matched:
            break

    if not matched:
        print("\nSorry, I could not identify your issue.")
        print("Please contact human support.")

