from src.atlasrag.retrieval import VectorStore
from src.atlasrag.schemas import DocumentIn


def test_retrieval_returns_citations(tmp_path):
    store = VectorStore(str(tmp_path / "index.joblib"))
    store.ingest([DocumentIn(doc_id="1", text="RAG answers need citations.", source="test")])
    results = store.search("citations", top_k=1)
    assert results[0].doc_id == "1"
    assert results[0].score > 0

