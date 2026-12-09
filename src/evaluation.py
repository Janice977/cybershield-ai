
"""Reproducible metrics for binary detection evaluation."""


def _safe_divide(numerator, denominator):
    """Return None when a metric is mathematically undefined."""
    return numerator / denominator if denominator else None


def calculate_metrics(tp, fp, tn, fn):
    """Calculate metrics from non-negative integer confusion matrix counts."""
    counts = {
        "tp": tp,
        "fp": fp,
        "tn": tn,
        "fn": fn
    }

    for name, value in counts.items():
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError(f"{name} must be an integer.")

        if value < 0:
            raise ValueError(f"{name} must be non-negative.")

    total = tp + fp + tn + fn

    return {
        **counts,
        "precision": _safe_divide(tp, tp + fp),
        "recall": _safe_divide(tp, tp + fn),
        "f1_score": _safe_divide(2 * tp, 2 * tp + fp + fn),
        "accuracy": _safe_divide(tp + tn, total),
        "fpr": _safe_divide(fp, fp + tn),
        "fnr": _safe_divide(fn, fn + tp),
    }
