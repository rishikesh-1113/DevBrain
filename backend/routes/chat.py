from fastapi import APIRouter
from pydantic import BaseModel
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

router = APIRouter()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    reply: str

@router.post("/ask", response_model=ChatResponse)
def ask(request: ChatRequest):
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": "You are DevBrain, a personal AI assistant for developers. Be precise, technical, and helpful."
            },
            {
                "role": "user",
                "content": request.message
            }
        ],
        model="llama-3.3-70b-versatile",
    )

    reply = chat_completion.choices[0].message.content
    return ChatResponse(reply=reply)