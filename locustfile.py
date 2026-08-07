"""
Load test for the churn prediction API.

Run with: locust -f locustfile.py --host http://127.0.0.1:8000
Then open http://localhost:8089 to configure users/spawn rate and start the test.
"""
from locust import HttpUser, task, between


class ChurnAPIUser(HttpUser):
    wait_time = between(0.1, 0.5)

    @task
    def predict(self):
        self.client.post("/predict", json={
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
        })