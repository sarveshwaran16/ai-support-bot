from apps.embeddings import load_and_chunk, embed_chunks, embed_query

# test chunking
chunks = load_and_chunk("docs/knowledge.md")

print(f"Total chunks: {len(chunks)}")
print("\nFirst 3 chunks:\n")

for chunk in chunks[:3]:
    print(f"SOURCE: {chunk['source']}")
    print(f"TEXT: {chunk['text'][:100]}...")
    print("---")