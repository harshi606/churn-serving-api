"""
Simple drift detection: for each numeric feature, compare an incoming
request's value against the training data's mean/std. If a value falls
more than DRIFT_THRESHOLD_STD standard deviations from the training mean,
that feature is flagged as drifted for this request.


"""
import json
import os

DRIFT_THRESHOLD_STD = 3.0

_stats_path = os.path.join(os.path.dirname(__file__), "training_stats.json")
with open(_stats_path) as f:
    TRAINING_STATS = json.load(f)


def check_drift(request_dict: dict) -> list[str]:
    """
    Returns a list of feature names that appear drifted for this request.
    Empty list means no drift detected.
    """
    drifted_features = []

    for feature, value in request_dict.items():
        if feature not in TRAINING_STATS:
            continue

        mean = TRAINING_STATS[feature]["mean"]
        std = TRAINING_STATS[feature]["std"]

        if std == 0:
            continue

        z_score = abs((value - mean) / std)
        if z_score > DRIFT_THRESHOLD_STD:
            drifted_features.append(feature)

    return drifted_features