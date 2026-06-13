from hamfl.aggregation.staleness import exponential_staleness_weight


def test_staleness_discount():
    assert exponential_staleness_weight(1.0, 0, 0.1) == 1.0
    assert exponential_staleness_weight(1.0, 5, 0.1) < 1.0
