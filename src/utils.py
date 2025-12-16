"""
Utility functions for validation, grading, and formatting responses.
"""

from __future__ import annotations

from typing import Dict, Tuple, Any

from .config import GRADE_BOUNDARIES, GRADE_TO_CGPA, VALIDATION_RULES


# ==================== CORE GRADING HELPERS ====================

def score_to_grade(score: float) -> str:
    """
    Convert numeric score (0-100) to letter grade (A/B/C/D/F)
    using explicit if/elif ranges to avoid boundary issues.
    """
    try:
        s = float(score)
    except (TypeError, ValueError):
        return "F"

    if 85 <= s <= 100:
        return "A"
    elif 70 <= s <= 84:
        return "B"
    elif 55 <= s <= 69:
        return "C"
    elif 40 <= s <= 54:
        return "D"
    elif 0 <= s < 40:
        return "F"
    else:
        return "F"


def grade_to_cgpa(grade: str) -> float:
    """
    Map a letter grade to CGPA based on your custom scale.
    Unknown grades default to F (2.0).
    """
    grade = str(grade).upper().strip()
    return float(GRADE_TO_CGPA.get(grade, 2.0))


def score_to_cgpa(score: float) -> float:
    """
    Convenience: convert a numeric score directly to CGPA
    using score_to_grade + grade_to_cgpa.
    """
    grade = score_to_grade(score)
    return grade_to_cgpa(grade)


# ==================== SINGLE-SUBJECT VALIDATION & RESPONSE ====================

def validate_input(input_data: Dict[str, Any]) -> Tuple[bool, str | None]:
    """
    Validate input for single-subject prediction.
    Expects keys: quiz_marks, midterm_marks, assignment_marks,
                  final_exam_marks, participation_marks.
    Uses VALIDATION_RULES from config.py.
    """
    for field, rules in VALIDATION_RULES.items():
        if field not in input_data:
            return False, f"Missing field: {field}"

        try:
            value = float(input_data[field])
        except (TypeError, ValueError):
            return False, f"Field '{field}' must be a number"

        min_val = rules.get("min", 0)
        max_val = rules.get("max", 100)

        if value < min_val or value > max_val:
            return (
                False,
                f"Field '{field}' must be between {min_val} and {max_val} (got {value})",
            )

    return True, None


def format_prediction_response(predicted_score: float) -> Dict[str, Any]:
    """
    Build a consistent JSON response for single-subject prediction.
    Includes predicted_score, predicted_grade, and cgpa.
    """
    grade = score_to_grade(predicted_score)
    cgpa = grade_to_cgpa(grade)

    return {
        "predicted_score": round(float(predicted_score), 2),
        "predicted_grade": grade,
        "cgpa": float(cgpa),
    }


# ==================== MULTI-SUBJECT HELPERS (5 FIXED SUBJECTS) ====================

def validate_subject_marks(subject: dict, subject_index: int) -> tuple[bool, str | None]:
    """
    Validate marks for a single subject in the multi-subject flow.
    Subject keys: quiz, midterm, assignment, final, participation.
    Enforces the same max marks as single-subject but with simpler keys.
    """
    required_keys = ["quiz", "midterm", "assignment", "final", "participation"]
    max_values = {
        "quiz": 15,
        "midterm": 25,
        "assignment": 10,
        "final": 40,
        "participation": 10,
    }

    for key in required_keys:
        if key not in subject:
            return False, f"Subject {subject_index}: missing field '{key}'"

        try:
            val = float(subject[key])
        except (TypeError, ValueError):
            return False, f"Subject {subject_index}: '{key}' must be a number"

        if val < 0 or val > max_values[key]:
            return (
                False,
                f"Subject {subject_index}: '{key}' must be between 0 and {max_values[key]} (got {val})",
            )

    return True, None


def compute_subject_total_and_grade(subject: dict) -> tuple[float, str]:
    """
    Compute total marks and grade for a single subject dict.
    subject: { "quiz": ..., "midterm": ..., "assignment": ..., "final": ..., "participation": ... }
    """
    total = (
        float(subject["quiz"])
        + float(subject["midterm"])
        + float(subject["assignment"])
        + float(subject["final"])
        + float(subject["participation"])
    )
    grade = score_to_grade(total)
    return total, grade