from flask import Flask, request, jsonify
from flask_cors import CORS

from src.predict_service import GradePredictionService
from src.multi_subject_service import MultiSubjectPredictionService

app = Flask(__name__)
CORS(app)

# Single-subject service
single_service = GradePredictionService()

# Multi-subject service (5 fixed subjects)
multi_service = MultiSubjectPredictionService()


@app.route("/predict", methods=["POST"])
def predict_single():
    """
    Single-subject prediction.
    Expects JSON:
    {
      "quiz_marks": 12,
      "midterm_marks": 20,
      "assignment_marks": 8,
      "final_exam_marks": 35,
      "participation_marks": 9
    }
    """
    data = request.get_json()
    if not data:
        return jsonify({"error": "No JSON payload provided"}), 400

    result = single_service.predict(data)
    if "error" in result:
        return jsonify(result), 400
    return jsonify(result), 200


@app.route("/predict-multi", methods=["POST"])
def predict_multi():
    """
    Multi-subject prediction (5 subjects).
    Expects JSON:
    {
      "subjects": [
        { "quiz": 12, "midterm": 20, "assignment": 8, "final": 35, "participation": 9 },
        ...
        (5 subjects total)
      ]
    }
    """
    data = request.get_json()
    if not data or "subjects" not in data:
        return jsonify({"error": "JSON must contain 'subjects' list"}), 400

    subjects = data["subjects"]
    result = multi_service.predict(subjects)
    if "error" in result:
        return jsonify(result), 400
    return jsonify(result), 200


@app.route("/", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200


if __name__ == "__main__":
    # Run with: python -m backend.app  (from project root)
    app.run(host="0.0.0.0", port=5000, debug=True)