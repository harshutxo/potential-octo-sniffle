from pydantic import BaseModel, Field


class DocumentIn(BaseModel):
    doc_id: str = Field(..., min_length=1)
    text: str = Field(..., min_length=1)
    source: str = "manual"


class IngestRequest(BaseModel):
    documents: list[DocumentIn]


class AskRequest(BaseModel):
    question: str = Field(..., min_length=3)
    top_k: int = Field(default=3, ge=1, le=8)


class Citation(BaseModel):
    doc_id: str
    source: str
    score: float
    snippet: str


class AskResponse(BaseModel):
    answer: str
    citations: list[Citation]

