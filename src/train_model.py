"""
Train a regression model to predict total_marks
based on quiz, midterm, assignment, final exam, participation.

Steps:
- Load dataset from data/raw/student_records_50k.csv
- Split into train/test
- Train several models (LinearRegression, RandomForest, GradientBoosting)
- Compare performance
- Save the best model to models/grade_model.pkl
"""

import os
import joblib

import numpy as np
import pandas as pd

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

from .config import (
    RAW_DATA_DIR,
    FEATURE_NAMES,
    TARGET_COLUMN,
    MODEL_PATH,
    TRAIN_TEST_SPLIT_RATIO,
    RANDOM_STATE,
)
from .data_preprocessing import load_dataset, train_test_split_from_df


def train_and_evaluate_model(df: pd.DataFrame):
    # Split into train / test
    X_train, X_test, y_train, y_test = train_test_split_from_df(df)

    models = {
        "LinearRegression": LinearRegression(),
        "RandomForest": RandomForestRegressor(
            n_estimators=200,
            max_depth=20,
            min_samples_split=5,
            min_samples_leaf=2,
            n_jobs=-1,
            random_state=RANDOM_STATE,
        ),
        "GradientBoosting": GradientBoostingRegressor(
            n_estimators=200,
            learning_rate=0.1,
            max_depth=5,
            random_state=RANDOM_STATE,
        ),
    }

    results = {}

    for name, model in models.items():
        print(f"\n=== Training {name} ===")
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)

        mae = mean_absolute_error(y_test, y_pred)
        mse = mean_squared_error(y_test, y_pred)
        rmse = np.sqrt(mse)
        r2 = r2_score(y_test, y_pred)

        results[name] = {
            "model": model,
            "MAE": mae,
            "RMSE": rmse,
            "R2": r2,
        }

        print(f"{name} performance:")
        print(f"  MAE  = {mae:.4f}")
        print(f"  RMSE = {rmse:.4f}")
        print(f"  R^2  = {r2:.4f}")

    # Choose best by highest R2
    best_name = max(results.keys(), key=lambda n: results[n]["R2"])
    best_model = results[best_name]["model"]
    best_r2 = results[best_name]["R2"]

    print(f"\nBest model: {best_name} (R^2 = {best_r2:.4f})")

    return best_model, results


def main():
    # Use the 50k CSV we just generated
    csv_name = "student_records_50k.csv"
    csv_path = os.path.join(RAW_DATA_DIR, csv_name)

    if not os.path.exists(csv_path):
        raise FileNotFoundError(
            f"Dataset file {csv_name} not found in {RAW_DATA_DIR}. "
            f"Run 'python -m src.generate_dataset' first."
        )

    print(f"Loading dataset from: {csv_path}")
    df = load_dataset(csv_name)

    # Basic sanity check
    print("Data sample:")
    print(df.head())

    # Train and evaluate
    best_model, results = train_and_evaluate_model(df)

    # Ensure models directory exists
    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)

    # Save best model
    joblib.dump(best_model, MODEL_PATH)
    print(f"\nSaved best model to: {MODEL_PATH}")


if __name__ == "__main__":
    main()