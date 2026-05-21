from fastapi import FastAPI
from pydantic import BaseModel, Field

from .chat import ChatService
from .memory import MemoryStore

app = FastAPI(title="MemoMate", version="0.1.0")
service = ChatService(MemoryStore())


class ChatRequest(BaseModel):
    user_id: str = Field(..., min_length=1)
    message: str = Field(..., min_length=1)


class ChatResponse(BaseModel):
    reply: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat(payload: ChatRequest) -> ChatResponse:
    return ChatResponse(reply=service.respond(payload.user_id, payload.message))

