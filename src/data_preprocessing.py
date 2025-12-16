"""
Data preprocessing utilities:
- loading CSVs
- splitting train/test
- (later) scaling/normalization and chunked reading for very large files
"""

import os
import pandas as pd
from sklearn.model_selection import train_test_split

from .config import (
    RAW_DATA_DIR,
    FEATURE_NAMES,
    TARGET_COLUMN,
    TRAIN_TEST_SPLIT_RATIO,
    RANDOM_STATE,
)


def load_dataset(file_name: str) -> pd.DataFrame:
    """
    Load a dataset CSV from RAW_DATA_DIR.
    """
    file_path = os.path.join(RAW_DATA_DIR, file_name)
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Dataset not found: {file_path}")
    return pd.read_csv(file_path)


def train_test_split_from_df(df: pd.DataFrame):
    """
    Split a DataFrame into X_train, X_test, y_train, y_test.
    """
    X = df[FEATURE_NAMES]
    y = df[TARGET_COLUMN]
    return train_test_split(
        X,
        y,
        test_size=TRAIN_TEST_SPLIT_RATIO,
        random_state=RANDOM_STATE,
    )