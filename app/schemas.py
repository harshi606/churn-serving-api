from pydantic import BaseModel


class ChurnPredictionRequest(BaseModel):
    tenure_months: float
    monthly_charges: float
    total_charges: float
    num_support_tickets: float
    contract_length_score: float
    avg_session_minutes: float
    num_products: float
    late_payments_last_year: float
    satisfaction_score: float
    competitor_offer_seen: float

    class Config:
        json_schema_extra = {
            "example": {
                "tenure_months": 12.0,
                "monthly_charges": 70.5,
                "total_charges": 846.0,
                "num_support_tickets": 2.0,
                "contract_length_score": 0.5,
                "avg_session_minutes": 45.0,
                "num_products": 3.0,
                "late_payments_last_year": 1.0,
                "satisfaction_score": 0.7,
                "competitor_offer_seen": 0.0,
            }
        }


class ChurnPredictionResponse(BaseModel):
    churn_prediction: int
    churn_probability: float
    model_version: str
    drift_detected: bool
    drifted_features: list[str]