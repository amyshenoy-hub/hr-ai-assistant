
from knowledge_base import load_policies, search_policies

documents = load_policies()

print("Policies loaded:", len(documents))

questions = [
    "How many annual leave days do employees receive?",
    "How many days in advance should I request remote work?",
    "What happens if my manager is the person I want to report?",
    "What is the overtime pay rate?"
]

for question in questions:

    print("\nQUESTION:", question)

    results = search_policies(question, documents)

    if not results:
        print("No relevant policy sections found.")
    else:
        for result in results:
            print(
                result["filename"],
                "| Section:", result["section"],
                "| Score:", result["score"]
            )
