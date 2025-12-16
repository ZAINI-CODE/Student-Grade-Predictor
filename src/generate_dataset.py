import os
import numpy as np
import pandas as pd
from tqdm import tqdm

from src.config import (
    RAW_DATA_DIR,
    SAMPLES_DATA_DIR,
    SMALL_SAMPLE_SIZE,
    LARGE_SAMPLE_SIZE,
    ATTENDANCE_MIN,
    ATTENDANCE_MAX,
    STUDY_HOURS_MIN,
    STUDY_HOURS_MAX,
    ASSIGNMENT_SCORE_MIN,
    ASSIGNMENT_SCORE_MAX,
    PREVIOUS_CGPA_MIN,
    PREVIOUS_CGPA_MAX,
    EXTRACURRICULAR_MIN,
    EXTRACURRICULAR_MAX,
    CGPA_MIN,
    CGPA_MAX,
    SAMPLE_DATASET,
    LARGE_DATASET,
    RANDOM_STATE,
)


def _ensure_dirs():
    os.makedirs(RAW_DATA_DIR, exist_ok=True)
    os.makedirs(SAMPLES_DATA_DIR, exist_ok=True)


def _generate_features(n_rows: int, rng: np.random.RandomState) -> pd.DataFrame:
    attendance = rng.uniform(ATTENDANCE_MIN, ATTENDANCE_MAX, n_rows)
    study_hours_per_day = rng.uniform(STUDY_HOURS_MIN, STUDY_HOURS_MAX, n_rows)
    assignment_score = rng.uniform(ASSIGNMENT_SCORE_MIN, ASSIGNMENT_SCORE_MAX, n_rows)
    previous_cgpa = rng.uniform(PREVIOUS_CGPA_MIN, PREVIOUS_CGPA_MAX, n_rows)
    extracurricular_activities = rng.randint(
        EXTRACURRICULAR_MIN, EXTRACURRICULAR_MAX + 1, n_rows
    )

    df = pd.DataFrame(
        {
            "attendance": attendance,
            "study_hours_per_day": study_hours_per_day,
            "assignment_score": assignment_score,
            "previous_cgpa": previous_cgpa,
            "extracurricular_activities": extracurricular_activities,
        }
    )
    return df


def _generate_target(df: pd.DataFrame, rng: np.random.RandomState) -> pd.Series:
    """
    Create a pseudo-realistic CGPA signal with noise.
    """
    # weights: tune to get realistic behavior
    w_attendance = 0.02
    w_study_hours = 0.15
    w_assignment = 0.015
    w_prev_cgpa = 0.6
    w_extra = 0.08

    noise = rng.normal(0, 0.15, size=len(df))

    raw_cgpa = (
        1.5
        + w_attendance * (df["attendance"] - ATTENDANCE_MIN) / (ATTENDANCE_MAX - ATTENDANCE_MIN)
        + w_study_hours * df["study_hours_per_day"]
        + w_assignment * df["assignment_score"] / 100.0
        + w_prev_cgpa * (df["previous_cgpa"] - PREVIOUS_CGPA_MIN)
        + w_extra * df["extracurricular_activities"]
        + noise
    )

    cgpa = np.clip(raw_cgpa, CGPA_MIN, CGPA_MAX)
    return pd.Series(cgpa, name="cgpa")


def generate_dataset(n_rows: int, out_path: str):
    _ensure_dirs()
    rng = np.random.RandomState(RANDOM_STATE)

    print(f"🔄 Generating dataset with {n_rows:,} rows -> {out_path}")
    df_features = _generate_features(n_rows, rng)
    df_features["cgpa"] = _generate_target(df_features, rng)

    df_features.to_csv(out_path, index=False)
    print(f"✅ Saved dataset: {out_path}")


def generate_sample_and_large():
    # Small sample
    generate_dataset(SMALL_SAMPLE_SIZE, SAMPLE_DATASET)
    # Large training dataset
    generate_dataset(LARGE_SAMPLE_SIZE, LARGE_DATASET)


if __name__ == "__main__":
    generate_sample_and_large()