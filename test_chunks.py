from apps.retrieval import build_index, search

# build index
build_index("docs/knowledge.md")

# test search
results = search("how do I reset my password?", top_k=3)

print("\nTop 3 relevant chunks:\n")
for r in results:
    print(f"SOURCE: {r['source']}")
    print(f"SCORE: {r['score']}")
    print(f"TEXT: {r['text'][:150]}...")
    print("---")