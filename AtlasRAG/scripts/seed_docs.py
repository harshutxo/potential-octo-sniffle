from src.atlasrag.retrieval import VectorStore
from src.atlasrag.schemas import DocumentIn


docs = [
    DocumentIn(
        doc_id="rag-001",
        source="architecture.md",
        text="AtlasRAG ingests documents into a TF-IDF vector store and returns citations with every answer.",
    ),
    DocumentIn(
        doc_id="rag-002",
        source="operations.md",
        text="Production RAG systems should expose health checks, trace retrieval scores, and separate retrieval from generation.",
    ),
]


if __name__ == "__main__":
    print({"ingested": VectorStore().ingest(docs)})

