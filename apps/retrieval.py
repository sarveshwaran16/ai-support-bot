import chromadb
from apps.embeddings import load_and_chunk, embed_chunks, embed_query

# initialize ChromaDB persistent client
# vectors saved to disk in ./chroma_db folder automatically
client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_or_create_collection(name="knowledge")

def build_index(filepath: str):
    """Load md, chunk it, embed it, store in ChromaDB"""
    
    # clear existing data first (fresh rebuild)
    global collection
    client.delete_collection(name="knowledge")
    collection = client.get_or_create_collection(name="knowledge")
    
    # step 1 - chunk
    chunks = load_and_chunk(filepath)
    
    # step 2 - embed
    chunks, embeddings = embed_chunks(chunks)
    
    # step 3 - store in ChromaDB
    collection.add(
        documents=[chunk['text'] for chunk in chunks],
        metadatas=[{"source": chunk['source']} for chunk in chunks],
        ids=[str(i) for i in range(len(chunks))],
        embeddings=embeddings.tolist()
    )
    
    print(f"Index built! {len(chunks)} chunks stored to disk.")
    return len(chunks)


def search(query: str, top_k: int = 3) -> list[dict]:
    """Find top_k most relevant chunks for a query"""
    
    # embed the query
    query_embedding = embed_query(query)
    
    # search ChromaDB
    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=top_k
    )
    
    # format results
    chunks = []
    for i in range(len(results['documents'][0])):
        chunks.append({
            "source": results['metadatas'][0][i]['source'],
            "text": results['documents'][0][i],
            "score": results['distances'][0][i]
        })
    
    return chunks