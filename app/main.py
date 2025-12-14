import os
from fastapi import FastAPI
from pydantic import BaseModel
from inference import predict

app = FastAPI()

MODEL_VERSION = os.getenv("MODEL_VERSION", "v1.0.0")

class PredictRequest(BaseModel):
    x: list[float]

@app.get("/health")
def health():
    return {
        "status": "ok",
        "version": MODEL_VERSION
    }

@app.post("/predict")
def predict_endpoint(req: PredictRequest):
    y = predict(req.x)
    return {
        "version": MODEL_VERSION,
        "prediction": y
    }
