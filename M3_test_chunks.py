from apps.retrieval import build_index
from apps.chat import get_answer

# build index first
build_index("docs/knowledge.md")

# test questions
questions = [
    "how do I reset my password?",
    "what are the password requirements?",
    "how do I cancel my subscription?",  # test "I don't know" case!
]

for q in questions:
    print(f"\nQ: {q}")
    result = get_answer(q)
    print(f"A: {result['answer']}")
    print(f"SOURCES: {result['sources']}")
    print("="*50)