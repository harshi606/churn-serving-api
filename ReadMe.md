# Churn Prediction Serving API

A FastAPI service that serves the production churn model from the
[retraining pipeline](https://github.com/harshi606/churn-retraining-pipeline),
with real-time monitoring, drift detection, and load-tested performance.

## Why this exists

A retraining pipeline that decides which model is "production-worthy" is only
half the story. This project is the other half: actually serving that model,
watching how it behaves under real traffic, and knowing when incoming data
looks unlike anything the model was trained on.

## Architecture

Request → FastAPI /predict
→ loads current production model from MLflow registry
→ checks incoming data for drift vs. training distribution
→ returns prediction + drift flag
→ Prometheus scrapes /metrics every 5s
→ Grafana dashboards visualize request rate, latency, drift events


**Stack:** FastAPI · MLflow (model loading) · Prometheus + Grafana (monitoring)
· Docker Compose · pytest · GitHub Actions (CI) · Locust (load testing)

## Running it

```bash
docker compose up --build
```

This starts three containers:
- **API** — `http://localhost:8000` (docs at `/docs`)
- **Prometheus** — `http://localhost:9090`
- **Grafana** — `http://localhost:3000` (login: admin/admin)

## Endpoints

- `POST /predict` — returns a churn prediction, probability, and drift status
- `GET /health` — basic health check
- `GET /metrics` — Prometheus-formatted metrics

## Drift detection

Each incoming request's features are compared against the training data's
mean/standard deviation. Any feature more than 3 standard deviations from
its training mean is flagged in the response (`drift_detected`,
`drifted_features`), and a Prometheus counter tracks how often this happens.

## Monitoring

A Grafana dashboard tracks:
- Request rate
- P95 latency
- Predictions by class

## Load testing

```bash
locust -f locustfile.py --host http://127.0.0.1:8000
```

Results at 20 concurrent users:
- **492 requests, 0 failures**
- **37.4 RPS**
- **Median: 190ms | P95: 430ms | P99: 670ms**

## Tests

```bash
pytest tests/ -v
```

CI runs these automatically on every push via GitHub Actions.

## Related project

The model this service serves is produced by an
[automated retraining pipeline](https://github.com/harshi606/churn-retraining-pipeline)
with its own promotion gate and rollback logic.