import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np
import joblib

from .config import DATA_DIR, MODELS_DIR, RANDOM_STATE

DATA_FILE = os.path.join(DATA_DIR, "raw", "bsc_multi_subject_100k.csv")
MODEL_FILENAME = "overall_cgpa_model.pkl"
MODEL_PATH = os.path.join(MODELS_DIR, MODEL_FILENAME)


def main():
    if not os.path.exists(DATA_FILE):
        raise FileNotFoundError(
            f"Dataset not found at {DATA_FILE}. Run src.generate_multi_subject_data first."
        )

    df = pd.read_csv(DATA_FILE)
    print("Loaded dataset:", df.shape)
    print(df.head())

    # Features: all columns except target
    X = df.drop(columns=["overall_cgpa"])
    y = df["overall_cgpa"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=RANDOM_STATE
    )

    model = LinearRegression()
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    mae = mean_absolute_error(y_test, y_pred)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    r2 = r2_score(y_test, y_pred)

    print("Overall CGPA model performance on test set:")
    print(f"  MAE : {mae:.3f}")
    print(f"  RMSE: {rmse:.3f}")
    print(f"  R^2 : {r2:.4f}")

    os.makedirs(MODELS_DIR, exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    print("Saved overall CGPA model to:", MODEL_PATH)


if __name__ == "__main__":
    main()