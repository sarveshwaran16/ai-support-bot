from fastapi import FastAPI
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/test-groq")
def test_groq():
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": "say hello in one word"}
        ]
    )
    return {"response": response.choices[0].message.content}