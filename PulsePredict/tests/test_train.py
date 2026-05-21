from src.pulsepredict.train import train_model


def test_train_model_writes_artifact(tmp_path):
    model_path = train_model(model_path=tmp_path / "model.joblib")
    assert model_path.exists()

