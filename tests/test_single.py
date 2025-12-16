import requests
import json

url = "http://127.0.0.1:5000/predict"
payload = {
    "quiz_marks": 12,
    "midterm_marks": 20,
    "assignment_marks": 8,
    "final_exam_marks": 35,
    "participation_marks": 9
}

r = requests.post(url, json=payload)
print("Status:", r.status_code)
print(json.dumps(r.json(), indent=2))