from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from apps.retrieval import build_index, search
from apps.chat import get_answer
import os

load_dotenv()

app = FastAPI()

# build index when server starts
@app.on_event("startup")
def startup_event():
    build_index("docs/knowledge.md")
    print("Knowledge base loaded!")

# request model
class QuestionRequest(BaseModel):
    question: str

# endpoints
@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/ask")
def ask(request: QuestionRequest):
    result = get_answer(request.question)
    return {
        "question": request.question,
        "answer": result["answer"],
        "sources": result["sources"]
    }