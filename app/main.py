"""
FastAPI service serving the current production churn model.
"""
import time
import pandas as pd
from fastapi import FastAPI
from fastapi.responses import Response
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST

from app.model_loader import get_model, get_feature_names, load_production_model
from app.schemas import ChurnPredictionRequest, ChurnPredictionResponse
from app.drift import check_drift
from app.metrics import (
    PREDICTION_REQUESTS_TOTAL,
    PREDICTION_ERRORS_TOTAL,
    PREDICTION_LATENCY_SECONDS,
    PREDICTIONS_BY_CLASS,
    DRIFT_DETECTED_TOTAL,
)

app = FastAPI(title="Churn Prediction Service")


@app.on_event("startup")
def startup_event():
    load_production_model()
    print("Production model loaded and ready.")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)


@app.post("/predict", response_model=ChurnPredictionResponse)
def predict(request: ChurnPredictionRequest):
    PREDICTION_REQUESTS_TOTAL.inc()
    start = time.time()

    try:
        model = get_model()
        feature_names = get_feature_names()
        request_dict = request.model_dump()

        row = pd.DataFrame([request_dict])[feature_names]

        drifted = check_drift(request_dict)
        if drifted:
            DRIFT_DETECTED_TOTAL.inc()

        prediction = int(model.predict(row)[0])
        probability = float(model.predict_proba(row)[0][1])

        PREDICTIONS_BY_CLASS.labels(predicted_class=str(prediction)).inc()

        return ChurnPredictionResponse(
            churn_prediction=prediction,
            churn_probability=probability,
            model_version="production",
            drift_detected=bool(drifted),
            drifted_features=drifted,
        )
    except Exception:
        PREDICTION_ERRORS_TOTAL.inc()
        raise
    finally:
        PREDICTION_LATENCY_SECONDS.observe(time.time() - start)