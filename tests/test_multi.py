import requests
import json

url = "http://127.0.0.1:5000/predict-multi"
payload = {
    "subjects": [
        { "quiz": 12, "midterm": 20, "assignment": 8, "final": 35, "participation": 9 },
        { "quiz": 10, "midterm": 18, "assignment": 7, "final": 30, "participation": 8 },
        { "quiz": 13, "midterm": 22, "assignment": 9, "final": 38, "participation": 9 },
        { "quiz": 11, "midterm": 19, "assignment": 8, "final": 32, "participation": 8 },
        { "quiz": 9,  "midterm": 17, "assignment": 6, "final": 28, "participation": 7 }
    ]
}

r = requests.post(url, json=payload)
print("Status:", r.status_code)
print(json.dumps(r.json(), indent=2))