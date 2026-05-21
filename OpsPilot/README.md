# OpsPilot

AI agent scaffold for automating business workflows such as support triage and invoice routing.

## Features

- Rule-backed agent loop with auditable decisions.
- Tool registry for CRM, ticketing, and finance actions.
- FastAPI `/run` endpoint plus pure service tests.

## Run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn src.opspilot.main:app --reload --port 8004
```

