from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import google.generativeai as genai
import os
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")

class LectureData(BaseModel):
    text: str

@app.post("/api/process")
def process_lecture(data: LectureData):
    if not data.text:
        raise HTTPException(status_code=400, detail="No text provided")
        
    prompt = f"""
    You are an academic copilot. Extract the following from the lecture transcript:
    1. Professor instructions (what to read, submit, solve).
    2. Exam signals (what the professor emphasized as important).
    3. Core lecture notes.
    
    Format strictly as:
    🔴 PROFESSOR ACTION ITEMS
    [List items here]
    
    ⚠️ EXAM SIGNALS
    [List items here]
    
    📚 LECTURE NOTES
    [Structured notes here]
    
    Transcript:
    {data.text}
    """
    
    try:
        response = model.generate_content(prompt)
        return {"notes": response.text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))