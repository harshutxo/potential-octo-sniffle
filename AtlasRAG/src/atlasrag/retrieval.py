from dataclasses import dataclass
from pathlib import Path

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .schemas import Citation, DocumentIn


@dataclass
class StoredDocument:
    doc_id: str
    text: str
    source: str


class VectorStore:
    def __init__(self, path: str = "data/vector_store/index.joblib") -> None:
        self.path = Path(path)
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.documents: list[StoredDocument] = []
        self.matrix = None
        self.load()

    def ingest(self, documents: list[DocumentIn]) -> int:
        existing = {doc.doc_id: doc for doc in self.documents}
        for item in documents:
            existing[item.doc_id] = StoredDocument(item.doc_id, item.text, item.source)
        self.documents = list(existing.values())
        self.matrix = self.vectorizer.fit_transform([doc.text for doc in self.documents])
        self.save()
        return len(documents)

    def search(self, query: str, top_k: int = 3) -> list[Citation]:
        if not self.documents or self.matrix is None:
            return []
        query_vector = self.vectorizer.transform([query])
        scores = cosine_similarity(query_vector, self.matrix).ravel()
        ranked = scores.argsort()[::-1][:top_k]
        citations: list[Citation] = []
        for idx in ranked:
            doc = self.documents[int(idx)]
            citations.append(
                Citation(
                    doc_id=doc.doc_id,
                    source=doc.source,
                    score=round(float(scores[int(idx)]), 4),
                    snippet=doc.text[:280],
                )
            )
        return citations

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(
            {
                "documents": self.documents,
                "vectorizer": self.vectorizer,
                "matrix": self.matrix,
            },
            self.path,
        )

    def load(self) -> None:
        if not self.path.exists():
            return
        payload = joblib.load(self.path)
        self.documents = payload["documents"]
        self.vectorizer = payload["vectorizer"]
        self.matrix = payload["matrix"]

