from groq import Groq
from dotenv import load_dotenv
import os
from apps.retrieval import search

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_answer(question: str, top_k: int = 3) -> dict:
    """
    Full RAG pipeline:
    1. find relevant chunks
    2. build prompt
    3. send to Groq
    4. return answer + sources
    """
    
    # step 1 - retrieve relevant chunks
    relevant_chunks = search(question, top_k=top_k)
    
    # step 2 - build context from chunks
    context = ""
    for chunk in relevant_chunks:
        context += f"\n[{chunk['source']}]\n{chunk['text']}\n"
    
    # step 3 - build prompt
    system_prompt = """You are a helpful customer support assistant.
Answer the user's question using ONLY the documentation provided.
If the answer is not in the documentation, say:
"I'm sorry, I don't have information about that in my knowledge base."
Always be polite and concise.
At the end of your answer, mention which section it came from."""

    user_prompt = f"""Documentation:
{context}

Customer Question: {question}

Answer:"""

    # step 4 - call Groq
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
    )
    
    answer = response.choices[0].message.content
    
    # step 5 - return answer + sources
    return {
        "answer": answer,
        "sources": [chunk['source'] for chunk in relevant_chunks]
    }