from collections import defaultdict

import numpy as np
import pandas as pd

from daisy.utils.metrics import Metric, NDCG
from daisy.utils.sampler import BasicNegtiveSampler
from daisy.utils.splitter import split_validation


def test_ndcg_supports_numpy_2():
    test_ur = defaultdict(set, {0: {1}})
    assert NDCG(test_ur, np.array([[1, 2]]), [0]) == 1.0


def test_f1_and_auc_metric_dispatch():
    config = {"metrics": ["f1", "auc"], "item_num": 3}
    test_ur = defaultdict(set, {0: {1}})
    values = Metric(config).run(test_ur, np.array([[1, 2]]), [0])
    assert len(values) == 2
    assert all(np.isfinite(value) for value in values)


def test_cross_validation_works_with_current_scikit_learn():
    frame = pd.DataFrame({"user": [0, 0, 1, 1], "timestamp": [1, 2, 3, 4]})
    folds = list(split_validation(frame, val_method="cv", fold_num=2))
    assert len(folds) == 2


def test_negative_sampler_supports_current_pandas():
    frame = pd.DataFrame({"user": [0, 1], "item": [0, 1], "rating": [1, 1]})
    config = {
        "UID_NAME": "user",
        "IID_NAME": "item",
        "INTER_NAME": "rating",
        "item_num": 3,
        "user_num": 2,
        "train_ur": defaultdict(set, {0: {0}, 1: {1}}),
        "num_ng": 1,
        "sample_method": "uniform",
        "sample_ratio": 0,
        "loss_type": "BPR",
    }
    samples = BasicNegtiveSampler(frame, config).sampling()
    assert samples.shape == (2, 3)
