
from pathlib import Path

import joblib
import numpy as np

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import desc

from api.database import SessionLocal
from api.models import TransactionRecord


# Locate project root
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "models"


# Load saved ML components
model = joblib.load(MODEL_DIR / "fraud_model.pkl")
scaler = joblib.load(MODEL_DIR / "scaler.pkl")
threshold = float(joblib.load(MODEL_DIR / "threshold.pkl"))


# Initialize FastAPI
app = FastAPI(
    title="FraudLens API",
    description="Credit Card Fraud Detection System",
    version="1.0.0"
)


# Request schema
class Transaction(BaseModel):
    features: list[float] = Field(
        ...,
        description="30 transaction features in training dataset order"
    )


@app.get("/")
def home():
    return {
        "message": "Welcome to FraudLens API",
        "status": "running"
    }


@app.post("/predict")
def predict_fraud(transaction: Transaction):

    # Validate feature count
    if len(transaction.features) != 30:
        raise HTTPException(
            status_code=400,
            detail="Exactly 30 features are required."
        )

    try:
        # Convert input into NumPy array
        input_data = np.array(
            transaction.features,
            dtype=float
        ).reshape(1, -1)

        # Validate finite values
        if not np.isfinite(input_data).all():
            raise ValueError("Features must contain finite numbers.")

        # Apply saved scaler
        scaled_data = scaler.transform(input_data)

        # Predict fraud probability
        fraud_probability = float(
            model.predict_proba(scaled_data)[0][1]
        )

        # Debug output in Render logs
        print(
            "RAW FRAUD PROBABILITY:",
            repr(fraud_probability),
            flush=True
        )

        # Apply classification threshold
        is_fraud = fraud_probability >= threshold

        prediction = "Fraud" if is_fraud else "Legitimate"

        # Save prediction to PostgreSQL
        db = SessionLocal()

        try:
            record = TransactionRecord(
                fraud_probability=fraud_probability,
                prediction=prediction
            )

            db.add(record)
            db.commit()
            db.refresh(record)

            transaction_id = record.id

        finally:
            db.close()

        return {
            "transaction_id": transaction_id,
            "fraud_probability": round(fraud_probability, 10),
            "threshold": threshold,
            "prediction": prediction,
            "message": "Prediction saved successfully"
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


@app.get("/transactions")
def get_transactions():

    db = SessionLocal()

    try:
        records = (
            db.query(TransactionRecord)
            .order_by(desc(TransactionRecord.created_at))
            .all()
        )

        return {
            "total_transactions": len(records),
            "transactions": [
                {
                    "id": record.id,
                    "fraud_probability": record.fraud_probability,
                    "prediction": record.prediction,
                    "created_at": record.created_at
                }
                for record in records
            ]
        }

    finally:
        db.close()
