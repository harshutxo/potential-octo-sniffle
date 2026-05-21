import pandas as pd

from src.flowforge.pipeline import transform, validate


def test_pipeline_transforms_paid_revenue():
    df = pd.DataFrame(
        [
            {"order_id": 1, "customer_id": "c1", "order_date": "2026-05-01", "amount": 10, "status": "paid"},
            {"order_id": 2, "customer_id": "c2", "order_date": "2026-05-01", "amount": 5, "status": "refunded"},
        ]
    )
    df["order_date"] = pd.to_datetime(df["order_date"])
    validate(df)
    result = transform(df)
    assert result.iloc[0]["total_revenue"] == 10

