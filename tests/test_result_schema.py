import pytest

from hamfl.metrics.results import ResultRecord


def test_result_record():
    record = ResultRecord("run", "fedavg", 1, "balanced_accuracy", None, True)
    assert record.to_dict()["placeholder"] is True


def test_result_record_requires_strategy():
    with pytest.raises(ValueError):
        ResultRecord("run", "", 1, "metric", None).validate()
