import requests
import time

url = "http://127.0.0.1:8001/predict"

payload = {"price": 500, "promotion": 1, "footfall": 250, "weekday": 2}

for i in range(30):
    response = requests.post(url, json=payload)

    print(f"Request {i + 1}: " f"Status = {response.status_code}")

    print(response.text)

    time.sleep(1)
