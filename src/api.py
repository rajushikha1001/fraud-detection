from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI()
model = joblib.load("models/fraud_model.pkl")


class Transaction(BaseModel):
    features: list[float]


@app.post("/predict")
def predict(tx: Transaction):
    X = np.array([tx.features])
    prob = model.predict_proba(X)[0, 1]
    return {"fraud_probability": float(prob), "fraud": prob > 0.5}
