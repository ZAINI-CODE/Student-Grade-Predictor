from src.predict_service import GradePredictionService

service = GradePredictionService()

sample_input = {
    "quiz_marks": 12,
    "midterm_marks": 20,
    "assignment_marks": 8,
    "final_exam_marks": 35,
    "participation_marks": 9,
}

result = service.predict(sample_input)
print(result)