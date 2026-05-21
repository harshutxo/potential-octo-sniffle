from pathlib import Path

import pandas as pd

RAW_PATH = Path("data/raw/orders.csv")
PROCESSED_PATH = Path("data/processed/daily_revenue.csv")
REQUIRED_COLUMNS = {"order_id", "customer_id", "order_date", "amount", "status"}


def extract(path: Path = RAW_PATH) -> pd.DataFrame:
    return pd.read_csv(path, parse_dates=["order_date"])


def validate(df: pd.DataFrame) -> None:
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    if df[["order_id", "customer_id", "order_date", "amount"]].isna().any().any():
        raise ValueError("Required fields contain null values")
    if (df["amount"] < 0).any():
        raise ValueError("Amount cannot be negative")


def transform(df: pd.DataFrame) -> pd.DataFrame:
    paid = df[df["status"] == "paid"].copy()
    daily = (
        paid.groupby(paid["order_date"].dt.date, as_index=False)
        .agg(total_revenue=("amount", "sum"), orders=("order_id", "count"))
        .rename(columns={"order_date": "date"})
    )
    return daily


def load(df: pd.DataFrame, path: Path = PROCESSED_PATH) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    return path


def run() -> Path:
    raw = extract()
    validate(raw)
    processed = transform(raw)
    return load(processed)


if __name__ == "__main__":
    print({"written": str(run())})

