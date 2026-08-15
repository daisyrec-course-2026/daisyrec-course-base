import sys

import numpy as np
import pytest

from daisy.utils.metrics import Metric, Novelty
from daisy.utils.parser import parse_args


def test_novelty_is_mean_self_information():
    predictions = np.array([[0, 1], [1, 2]])
    item_popularity = np.array([1.0, 0.5, 0.25])

    assert Novelty(predictions, item_popularity) == pytest.approx(1.0)


def test_metric_dispatches_novelty():
    config = {
        'metrics': ['novelty'],
        'item_num': 3,
        'item_pop': np.array([1.0, 0.5, 0.25]),
    }
    result = Metric(config).run({}, np.array([[0, 2]]), [0])
    assert result == [pytest.approx(1.0)]


def test_metrics_can_be_selected_from_cli(monkeypatch):
    monkeypatch.setattr(sys, 'argv', ['test.py', '--metrics', '["recall","novelty"]'])
    assert parse_args().metrics == ['recall', 'novelty']
