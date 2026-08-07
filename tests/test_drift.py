"""
Tests the drift detection logic directly, without needing a running server.
"""
from app.drift import check_drift, TRAINING_STATS


def test_no_drift_for_typical_values():
    normal_request = {feature: 0.0 for feature in TRAINING_STATS.keys()}
    drifted = check_drift(normal_request)
    assert drifted == []


def test_drift_detected_for_extreme_values():
    extreme_request = {feature: 500.0 for feature in TRAINING_STATS.keys()}
    drifted = check_drift(extreme_request)
    assert len(drifted) == len(TRAINING_STATS)


def test_partial_drift_only_flags_the_drifted_feature():
    request = {feature: 0.0 for feature in TRAINING_STATS.keys()}
    request["monthly_charges"] = 500.0  # only this one is extreme

    drifted = check_drift(request)
    assert drifted == ["monthly_charges"]