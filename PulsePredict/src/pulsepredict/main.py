from pathlib import Path

import joblib
from fastapi import FastAPI
from pydantic import BaseModel, Field

from .train import FEATURES, MODEL_PATH, train_model

app = FastAPI(title="PulsePredict", version="0.1.0")


class PredictionRequest(BaseModel):
    visits: int = Field(..., ge=0)
    company_size: int = Field(..., ge=1)
    email_clicks: int = Field(..., ge=0)
    trial_days: int = Field(..., ge=0)


class PredictionResponse(BaseModel):
    converted_probability: float
    label: str


def load_model(path: Path = MODEL_PATH):
    if not path.exists():
        train_model()
    return joblib.load(path)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/predict", response_model=PredictionResponse)
def predict(payload: PredictionRequest) -> PredictionResponse:
    model = load_model()
    row = [[getattr(payload, feature) for feature in FEATURES]]
    probability = float(model.predict_proba(row)[0][1])
    return PredictionResponse(
        converted_probability=round(probability, 4),
        label="likely_to_convert" if probability >= 0.5 else "needs_nurture",
    )

