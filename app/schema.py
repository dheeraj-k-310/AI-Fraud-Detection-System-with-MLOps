from pydantic import BaseModel, Field


class TransactionInput(BaseModel):
    amount: float = Field(..., examples=[5000])
    transaction_time: int = Field(..., ge=0, le=23, examples=[2])
    location_change: int = Field(..., ge=0, le=1, examples=[1])
    device_change: int = Field(..., ge=0, le=1, examples=[1])
    failed_attempts: int = Field(..., ge=0, examples=[3])


class PredictionResponse(BaseModel):
    prediction: str
    fraud_probability: float

