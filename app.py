
import os
from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-pro")

# ✅ THIS LINE WAS MISSING (MOST IMPORTANT)
app = FastAPI(
    title="Digital Kanoon Gemini AI API",
    description="Case-based legal information AI for Pakistan",
    version="1.0"
)

class Query(BaseModel):
    question: str

# Load system prompt
with open("system_prompt.txt", "r", encoding="utf-8") as f:
    SYSTEM_PROMPT = f.read()

@app.post("/ask")
async def ask_ai(data: Query):
    prompt = f"""
{SYSTEM_PROMPT}

User Question:
{data.question}
"""
    response = model.generate_content(prompt)

    return {
        "answer": response.text
    }
