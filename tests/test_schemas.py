from app.schemas import ChurnPredictionResponse


def test_response_schema_accepts_valid_data():
    response = ChurnPredictionResponse(
        churn_prediction=1,
        churn_probability=0.75,
        model_version="production",
        drift_detected=False,
        drifted_features=[],
    )
    assert response.churn_prediction == 1
    assert response.drifted_features == []