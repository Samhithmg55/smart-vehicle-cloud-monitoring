
import requests
import random
import time

URL = "http://127.0.0.1:5000/add_data"

while True:
    data = {
        "speed": random.randint(40, 120),
        "fuel": random.randint(10, 100),
        "temp": random.randint(70, 120)
    }

    response = requests.post(URL, json=data)
    print(response.json())
    time.sleep(5)
