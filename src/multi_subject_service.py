"""
Service for predicting overall CGPA for 5 fixed subjects.

Each subject has:
  - quiz        (0–15)
  - midterm     (0–25)
  - assignment  (0–10)
  - final       (0–40)
  - participation (0–10)

The service:
  - Validates all 5 subjects' marks.
  - Computes total and grade per subject using your rules.
  - Converts each grade to CGPA and averages them (rule-based overall CGPA).
  - Uses a trained model to predict overall CGPA from all marks (model-based).
"""

import os
import joblib
import pandas as pd

from .config import OVERALL_CGPA_MODEL_PATH
from .utils import (
    validate_subject_marks,
    compute_subject_total_and_grade,
    grade_to_cgpa,
)


class MultiSubjectPredictionService:
    def __init__(self):
        if not os.path.exists(OVERALL_CGPA_MODEL_PATH):
            raise FileNotFoundError(
                f"Overall CGPA model not found at {OVERALL_CGPA_MODEL_PATH}. "
                f"Train it with 'python -m src.train_overall_cgpa'."
            )
        self.model = joblib.load(OVERALL_CGPA_MODEL_PATH)

    def predict(self, subjects: list[dict]) -> dict:
        """
        subjects is a list of exactly 5 subject dicts:
        [
          { "quiz": 12, "midterm": 20, "assignment": 8, "final": 35, "participation": 9 },
          ...
        ]
        """
        if not isinstance(subjects, list) or len(subjects) != 5:
            return {"error": "Exactly 5 subjects are required."}

        # 1) Validate each subject
        for idx, subj in enumerate(subjects, start=1):
            ok, err = validate_subject_marks(subj, idx)
            if not ok:
                return {"error": err}

        # 2) Compute per-subject totals & grades (rule-based)
        subject_results = []
        subject_cgpas = []
        flat_features = {}

        for idx, subj in enumerate(subjects, start=1):
            total, grade = compute_subject_total_and_grade(subj)
            cgpa = grade_to_cgpa(grade)
            subject_cgpas.append(cgpa)

            subject_results.append(
                {
                    "subject_index": idx,
                    "total_marks": round(total, 2),
                    "grade": grade,
                }
            )

            flat_features[f"sub{idx}_quiz"] = float(subj["quiz"])
            flat_features[f"sub{idx}_midterm"] = float(subj["midterm"])
            flat_features[f"sub{idx}_assignment"] = float(subj["assignment"])
            flat_features[f"sub{idx}_final"] = float(subj["final"])
            flat_features[f"sub{idx}_participation"] = float(subj["participation"])

        # 3) Rule-based overall CGPA = average of subject CGPAs
        rule_overall_cgpa = sum(subject_cgpas) / len(subject_cgpas)

        # 4) Model-based overall CGPA
        df = pd.DataFrame([flat_features])
        model_overall_cgpa = float(self.model.predict(df)[0])

        return {
            "subjects": subject_results,
            "rule_overall_cgpa": round(rule_overall_cgpa, 2),
            "model_overall_cgpa": round(model_overall_cgpa, 2),
        }


if __name__ == "__main__":
    print("This module is meant to be imported by the backend, not run directly.")