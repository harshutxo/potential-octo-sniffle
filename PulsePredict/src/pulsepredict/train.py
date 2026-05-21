from pathlib import Path

import joblib
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

DATA_PATH = Path("data/leads.csv")
MODEL_PATH = Path("artifacts/model.joblib")
FEATURES = ["visits", "company_size", "email_clicks", "trial_days"]


def train_model(data_path: Path = DATA_PATH, model_path: Path = MODEL_PATH) -> Path:
    df = pd.read_csv(data_path)
    X = df[FEATURES]
    y = df["converted"]
    model = Pipeline(
        [
            ("scale", StandardScaler()),
            ("clf", LogisticRegression(random_state=42)),
        ]
    )
    model.fit(X, y)
    model_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, model_path)
    return model_path


if __name__ == "__main__":
    print({"model": str(train_model())})

