from fastapi import FastAPI

from .llm import MockLLMClient
from .retrieval import VectorStore
from .schemas import AskRequest, AskResponse, IngestRequest

app = FastAPI(title="AtlasRAG", version="0.1.0")
store = VectorStore()
llm = MockLLMClient()


@app.get("/health")
def health() -> dict[str, str | int]:
    return {"status": "ok", "documents": len(store.documents)}


@app.post("/ingest")
def ingest(payload: IngestRequest) -> dict[str, int]:
    count = store.ingest(payload.documents)
    return {"ingested": count, "total_documents": len(store.documents)}


@app.post("/ask", response_model=AskResponse)
def ask(payload: AskRequest) -> AskResponse:
    citations = store.search(payload.question, payload.top_k)
    return AskResponse(answer=llm.answer(payload.question, citations), citations=citations)

