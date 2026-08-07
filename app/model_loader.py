"""
Loads the current production model from the MLflow registry.

This is the bridge between Project 2 (the retraining pipeline that decides
what's production-worthy) and this project (which serves it). In a real
setup, both projects would point at the same MLflow tracking server —
here we point at the same local mlflow.db your other project already has.
"""
import os
import mlflow.sklearn

MLFLOW_TRACKING_URI = os.environ.get(
    "MLFLOW_TRACKING_URI",
    "sqlite:////Users/harshithaa/churn-retraining-pipeline/mlflow.db"
)
REGISTERED_MODEL_NAME = "churn-classifier"
MODEL_ALIAS = "production"

_model = None
_feature_names = [
    "tenure_months", "monthly_charges", "total_charges", "num_support_tickets",
    "contract_length_score", "avg_session_minutes", "num_products",
    "late_payments_last_year", "satisfaction_score", "competitor_offer_seen",
]


def load_production_model():
    """Loads (and caches) the model currently aliased 'production'."""
    global _model
    import mlflow
    mlflow.set_tracking_uri(MLFLOW_TRACKING_URI)
    model_uri = f"models:/{REGISTERED_MODEL_NAME}@{MODEL_ALIAS}"
    _model = mlflow.sklearn.load_model(model_uri)
    return _model


def get_model():
    if _model is None:
        return load_production_model()
    return _model


def get_feature_names():
    return _feature_names