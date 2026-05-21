# FlowForge

Batch data pipeline project with explicit extract, validate, transform, and load stages.

## Features

- CSV extraction from `data/raw`.
- Schema checks and null validation.
- Daily revenue aggregation.
- Processed output written to `data/processed`.

## Run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m src.flowforge.pipeline
```

