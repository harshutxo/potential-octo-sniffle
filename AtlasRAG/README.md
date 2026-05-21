# AtlasRAG

Production-style Retrieval Augmented Generation API for answering questions against private documents.

## Features

- FastAPI service with `/ingest`, `/ask`, and `/health` endpoints.
- Deterministic local retrieval using TF-IDF so it runs without paid APIs.
- Citation-aware responses that return source document IDs and snippets.
- Swappable `LLMClient` interface for OpenAI, Azure OpenAI, local models, or mock mode.

## Run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python scripts/seed_docs.py
uvicorn src.atlasrag.main:app --reload --port 8001
```

Ask a question:

```powershell
Invoke-RestMethod -Method Post http://localhost:8001/ask -ContentType "application/json" -Body '{"question":"How does AtlasRAG handle citations?"}'
```

