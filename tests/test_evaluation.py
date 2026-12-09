
"""Regression tests for reproducible detection evaluation metrics."""

import pytest

from src.evaluation import calculate_metrics


def test_confusion_matrix_counts():
    result = calculate_metrics(
        tp=6,
        fp=2,
        tn=9,
        fn=3
    )

    assert result["tp"] == 6
    assert result["fp"] == 2
    assert result["tn"] == 9
    assert result["fn"] == 3


def test_detection_metrics():
    result = calculate_metrics(
        tp=6,
        fp=2,
        tn=9,
        fn=3
    )

    assert result["precision"] == pytest.approx(0.75)
    assert result["recall"] == pytest.approx(6 / 9)
    assert result["f1_score"] == pytest.approx(12 / 17)
    assert result["accuracy"] == pytest.approx(0.75)
    assert result["fpr"] == pytest.approx(2 / 11)
    assert result["fnr"] == pytest.approx(3 / 9)


def test_perfect_detection():
    result = calculate_metrics(
        tp=10,
        fp=0,
        tn=10,
        fn=0
    )

    assert result["precision"] == 1.0
    assert result["recall"] == 1.0
    assert result["f1_score"] == 1.0
    assert result["accuracy"] == 1.0
    assert result["fpr"] == 0.0
    assert result["fnr"] == 0.0


def test_no_positive_predictions():
    result = calculate_metrics(
        tp=0,
        fp=0,
        tn=8,
        fn=2
    )

    assert result["precision"] is None
    assert result["recall"] == 0.0
    assert result["f1_score"] == 0.0
    assert result["accuracy"] == pytest.approx(0.8)
    assert result["fpr"] == 0.0
    assert result["fnr"] == 1.0


def test_empty_evaluation():
    result = calculate_metrics(
        tp=0,
        fp=0,
        tn=0,
        fn=0
    )

    for metric in (
        "precision",
        "recall",
        "f1_score",
        "accuracy",
        "fpr",
        "fnr"
    ):
        assert result[metric] is None


@pytest.mark.parametrize(
    "counts",
    [
        (-1, 0, 0, 0),
        (0, -1, 0, 0),
        (0, 0, -1, 0),
        (0, 0, 0, -1)
    ]
)
def test_negative_counts_are_rejected(counts):
    tp, fp, tn, fn = counts

    with pytest.raises(ValueError):
        calculate_metrics(
            tp=tp,
            fp=fp,
            tn=tn,
            fn=fn
        )
