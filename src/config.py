"""
Configuration file for Student Grade Predictor (BSc Computer Science).
Contains constants, paths, feature definitions, grading rules, and model paths.
"""

import os

# ==================== PROJECT PATHS ====================

# Base directory of project (student-grade-predictor)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_DIR = os.path.join(BASE_DIR, "data")
RAW_DATA_DIR = os.path.join(DATA_DIR, "raw")
PROCESSED_DATA_DIR = os.path.join(DATA_DIR, "processed")
SAMPLES_DATA_DIR = os.path.join(DATA_DIR, "samples")

MODELS_DIR = os.path.join(BASE_DIR, "models")

# ==================== FEATURE CONFIGURATION (SINGLE SUBJECT) ====================

# Input features with their maximum marks per subject
FEATURES = {
    "quiz_marks": 15,           # Quiz total per course
    "midterm_marks": 25,        # Midterm
    "assignment_marks": 10,     # Assignments combined
    "final_exam_marks": 40,     # Final exam
    "participation_marks": 10   # Class activity / participation
}

# Ordered list of feature names (this order will be used for model input)
FEATURE_NAMES = list(FEATURES.keys())

# Total maximum marks (should be 100)
TOTAL_MAX_MARKS = sum(FEATURES.values())

# Target column name in single-subject dataset
TARGET_COLUMN = "total_marks"

# ==================== GRADING RULES ====================

# Grade boundaries in terms of total score (inclusive ranges)
# A: 85–100, B: 70–84, C: 55–69, D: 40–54, F: 0–39
GRADE_BOUNDARIES = {
    "A": (85, 100),
    "B": (70, 84),
    "C": (55, 69),
    "D": (40, 54),
    "F": (0, 39),
}

# CGPA mapping according to your custom scale
GRADE_TO_CGPA = {
    "A": 4.0,
    "B": 3.5,
    "C": 3.0,
    "D": 2.5,
    "F": 2.0,
}

# ==================== MODEL CONFIGURATION ====================

# File names for saved single-subject model and scaler (if any)
MODEL_FILENAME = "grade_model.pkl"
SCALER_FILENAME = "scaler.pkl"  # optional, not required if you don't use a scaler

# Full paths for single-subject model
MODEL_PATH = os.path.join(MODELS_DIR, MODEL_FILENAME)
SCALER_PATH = os.path.join(MODELS_DIR, SCALER_FILENAME)

# For multi-subject overall CGPA model
OVERALL_CGPA_MODEL_FILENAME = "overall_cgpa_model.pkl"
OVERALL_CGPA_MODEL_PATH = os.path.join(MODELS_DIR, OVERALL_CGPA_MODEL_FILENAME)

# Split ratio for training vs testing
TRAIN_TEST_SPLIT_RATIO = 0.2  # 80% train, 20% test

# Random seed for reproducibility
RANDOM_STATE = 42

# Chunk size for reading very large CSVs
CHUNK_SIZE = 50000  # 50k rows at a time

# ==================== MODEL HYPERPARAMETERS (OPTIONAL) ====================

MODEL_PARAMS = {
    "random_forest": {
        "n_estimators": 200,
        "max_depth": 20,
        "min_samples_split": 5,
        "min_samples_leaf": 2,
        "random_state": RANDOM_STATE,
        "n_jobs": -1
    },
    "gradient_boosting": {
        "n_estimators": 200,
        "learning_rate": 0.1,
        "max_depth": 5,
        "random_state": RANDOM_STATE
    },
    "neural_network": {
        "hidden_layers": [64, 32, 16],
        "epochs": 50,
        "batch_size": 128,
        "learning_rate": 0.001
    }
}

# ==================== BACKEND CONFIGURATION ====================

API_HOST = "0.0.0.0"
API_PORT = 5000
DEBUG_MODE = True

# ==================== INPUT VALIDATION RULES (SINGLE SUBJECT) ====================

VALIDATION_RULES = {
    "quiz_marks": {"min": 0, "max": 15},
    "midterm_marks": {"min": 0, "max": 25},
    "assignment_marks": {"min": 0, "max": 10},
    "final_exam_marks": {"min": 0, "max": 40},
    "participation_marks": {"min": 0, "max": 10},
}