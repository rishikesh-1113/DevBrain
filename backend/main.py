from fastapi import FastAPI
from backend.routes.chat import router as chat_router

app = FastAPI(
    title="DevBrain API",
    description="Your personal AI assistant for developers",
    version="1.0.0"
)

app.include_router(chat_router, prefix="/chat", tags=["Chat"])