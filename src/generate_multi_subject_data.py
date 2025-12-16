import os
import numpy as np
import pandas as pd

from .config import DATA_DIR
from .utils import score_to_grade, grade_to_cgpa

# Subjects for BSc Computer Science (examples)
SUBJECTS = [
    "Programming Fundamentals",
    "Discrete Mathematics",
    "Data Structures",
    "Database Systems",
    "Computer Organization"
]


def generate_synthetic_dataset(n_samples: int = 100_000, random_state: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(random_state)

    rows = []

    for _ in range(n_samples):
        row = {}
        subject_cgpas = []

        for idx in range(1, 6):
            # Generate realistic marks with some bias toward mid/high scores
            quiz = int(rng.integers(5, 16))          # 5–15
            mid = int(rng.integers(10, 26))          # 10–25
            assignment = int(rng.integers(4, 11))    # 4–10
            final = int(rng.integers(15, 41))        # 15–40
            part = int(rng.integers(4, 11))          # 4–10

            total = quiz + mid + assignment + final + part
            grade = score_to_grade(total)
            cgpa = grade_to_cgpa(grade)
            subject_cgpas.append(cgpa)

            row[f"sub{idx}_quiz"] = quiz
            row[f"sub{idx}_midterm"] = mid
            row[f"sub{idx}_assignment"] = assignment
            row[f"sub{idx}_final"] = final
            row[f"sub{idx}_participation"] = part

        overall_cgpa = float(np.mean(subject_cgpas))
        row["overall_cgpa"] = overall_cgpa

        rows.append(row)

    df = pd.DataFrame(rows)
    return df


def main():
    os.makedirs(os.path.join(DATA_DIR, "raw"), exist_ok=True)
    out_path = os.path.join(DATA_DIR, "raw", "bsc_multi_subject_100k.csv")

    df = generate_synthetic_dataset()
    print("Generated dataset shape:", df.shape)
    print(df.head())

    df.to_csv(out_path, index=False)
    print("Saved synthetic dataset to:", out_path)


if __name__ == "__main__":
    main()