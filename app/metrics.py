"""
Prometheus metrics for the prediction service.

These get scraped by Prometheus periodically via the /metrics endpoint —
we don't push data anywhere, we just track counts/timings in memory and
expose them in a format Prometheus knows how to read.
"""
from prometheus_client import Counter, Histogram

PREDICTION_REQUESTS_TOTAL = Counter(
    "prediction_requests_total",
    "Total number of prediction requests received",
)

PREDICTION_ERRORS_TOTAL = Counter(
    "prediction_errors_total",
    "Total number of prediction requests that errored",
)

PREDICTION_LATENCY_SECONDS = Histogram(
    "prediction_latency_seconds",
    "Time taken to serve a prediction request",
)

# Tracks how many predictions came back as "will churn" vs "won't churn" —
# this is the piece that lets you later notice: "wait, why is 90% of
# traffic suddenly predicting churn? did the input data change upstream?"
PREDICTIONS_BY_CLASS = Counter(
    "predictions_by_class_total",
    "Total predictions broken down by predicted class",
    ["predicted_class"],
)
DRIFT_DETECTED_TOTAL = Counter(
    "drift_detected_total",
    "Total number of requests where at least one feature appeared drifted",
)