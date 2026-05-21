# PulsePredict

Live prediction system with training and deployment entrypoints.

## Features

- Trains a scikit-learn model from sample lead conversion data.
- Persists model artifacts with `joblib`.
- FastAPI `/predict` endpoint for live scoring.
- Dockerfile included for deployment.

## Run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m src.pulsepredict.train
uvicorn src.pulsepredict.main:app --reload --port 8003
```

