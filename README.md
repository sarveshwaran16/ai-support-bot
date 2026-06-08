# AI Customer Support Assistant

A RAG-based customer support chatbot microservice built with FastAPI.
Answers customer queries from a markdown knowledge base using semantic search and LLM generation.

## Tech Stack

| Component | Tool | Reason |
|-----------|------|--------|
| Web Framework | FastAPI | Fast, auto-docs generation |
| Embeddings | Sentence-Transformers (all-MiniLM-L6-v2) | Free, local, no API cost |
| Vector Storage | ChromaDB | Persistent, purpose-built for RAG |
| Answer Generation | Groq API (llama-3.3-70b-versatile) | Free tier, fast inference |

## Project Structure
ai-support-bot/
│
├── .env
├── requirements.txt
├── docs/
│   └── knowledge.md
├── apps/
│   ├── main.py
│   ├── embeddings.py
│   ├── retrieval.py
│   └── chat.py
└── tests/

## Setup

**1. Clone the repo:**
```bash
git clone https://github.com/sarveshwaran16/ai-support-bot
cd ai-support-bot
```

**2. Install dependencies:**
```bash
python -m pip install -r requirements.txt
```

**3. Create .env file:**
**4. Add your knowledge base:**
- replace docs/knowledge.md with your own markdown file
- use #, ##, ### heading structure

**5. Run the server:**
```bash
python -m uvicorn apps.main:app --reload
```

## API Endpoints

### Health Check
GET /health
Response: {"status": "ok"}
### Ask a Question
POST /ask
Request:
{
"question": "how do I reset my password?"
}
Response:
{
"question": "how do I reset my password?",
"answer": "To reset your password...",
"sources": ["Knowledge Base > Account Management > Resetting a Password"]
}
## Key Design Decisions

- **Sentence-Transformers over OpenAI embeddings** — eliminates embedding API costs entirely. For narrow domain, single language knowledge bases, retrieval quality is comparable.
- **ChromaDB over FAISS** — persistent disk storage means index survives server restarts without rebuilding.
- **Groq over OpenAI for generation** — free tier provides sufficient inference for development and small scale production.
- **Single md file per deployment** — swap docs/knowledge.md to deploy for different clients instantly.

## Notes

- Never commit your .env file
- chroma_db/ folder is auto-generated, not committed
- scikit-learn must be pinned to 1.5.2 on Windows due to DLL policy restrictions
