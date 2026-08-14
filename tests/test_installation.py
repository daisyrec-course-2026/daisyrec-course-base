from pathlib import Path

import colorama
import colorlog
import numpy
import optuna
import pandas
import requests
import scipy
import sklearn
import torch
import tqdm
import yaml

from daisy.model.Models import RecommenderModel
from daisy.utils.loader import Preprocessor, RawDataReader


def test_required_packages_and_core_imports_are_available():
    assert all(
        package is not None
        for package in (
            colorama,
            colorlog,
            numpy,
            optuna,
            pandas,
            requests,
            scipy,
            sklearn,
            torch,
            tqdm,
            yaml,
            Preprocessor,
            RawDataReader,
        )
    )


def test_bundled_movielens_data_exists():
    assert Path("data/ml-100k/u.data").is_file()


def test_course_baselines_are_registered():
    assert RecommenderModel("mostpop").__name__ == "MostPop"
    assert RecommenderModel("mf").__name__ == "MF"
