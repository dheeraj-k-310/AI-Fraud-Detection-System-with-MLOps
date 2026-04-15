from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import pandas as pd

from app.model_loader import model, scaler
from app.schema import PredictionResponse, TransactionInput
from app.ui import get_home_page

app = FastAPI(
    title="Fraud Detection API",
    description="An ML-powered API to detect fraudulent transactions",
    version="1.0.0",
)


@app.get("/")
def ui_home():
    return HTMLResponse(content=get_home_page())


@app.get("/api")
def home():
    return {"message": "Fraud Detection API is running"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict", response_model=PredictionResponse)
def predict(transaction: TransactionInput):
    feature_frame = pd.DataFrame(
        [
            {
                "amount": transaction.amount,
                "transaction_time": transaction.transaction_time,
                "location_change": transaction.location_change,
                "device_change": transaction.device_change,
                "failed_attempts": transaction.failed_attempts,
            }
        ]
    )

    scaled_features = scaler.transform(feature_frame)
    prediction = model.predict(scaled_features)[0]
    probability = model.predict_proba(scaled_features)[0][1]

    return PredictionResponse(
        prediction="Fraud" if prediction == 1 else "Not Fraud",
        fraud_probability=round(float(probability), 4),
    )
