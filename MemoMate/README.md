# MemoMate

LLM chatbot scaffold with durable user memory.

## Features

- FastAPI `/chat` endpoint.
- SQLite memory store for facts and conversation turns.
- Memory retrieval injected into the response context.
- Mock LLM adapter included so the app runs immediately.

## Run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn src.memomate.main:app --reload --port 8002
```

