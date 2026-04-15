from pathlib import Path

import joblib

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "model" / "fraud_model.pkl"
SCALER_PATH = BASE_DIR / "model" / "scaler.pkl"


def load_artifacts():
    if not MODEL_PATH.exists() or not SCALER_PATH.exists():
        from model.train_model import main as train_main

        train_main()

    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
    return model, scaler


model, scaler = load_artifacts()

