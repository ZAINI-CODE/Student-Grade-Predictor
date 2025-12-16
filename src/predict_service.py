"""
Prediction service for a single subject.
Loads the trained single-subject model and predicts total score, grade, and CGPA.
"""

import os
import joblib
import pandas as pd

from .config import MODEL_PATH, FEATURE_NAMES
from .utils import validate_input, format_prediction_response


class GradePredictionService:
    def __init__(self):
        # Ensure model file exists
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(
                f"Model file not found at {MODEL_PATH}. Train the model first."
            )
        self.model = joblib.load(MODEL_PATH)

    def predict(self, input_data: dict) -> dict:
        """
        input_data example:
        {
            "quiz_marks": 10,
            "midterm_marks": 20,
            "assignment_marks": 8,
            "final_exam_marks": 35,
            "participation_marks": 9
        }
        """
        # 1) Validate input
        is_valid, error = validate_input(input_data)
        if not is_valid:
            return {"error": error}

        # 2) Convert to DataFrame in correct feature order
        row = [[float(input_data[feat]) for feat in FEATURE_NAMES]]
        df = pd.DataFrame(row, columns=FEATURE_NAMES)

        # 3) Model prediction
        predicted_score = float(self.model.predict(df)[0])

        # 4) Format using consistent grading/CGPA logic
        return format_prediction_response(predicted_score)


if __name__ == "__main__":
    print("This module is meant to be imported by the backend, not run directly.")