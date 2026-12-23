import random
import time

import httpx

URL = "http://127.0.0.1:8000/readings"

co2 = 600

while True:
    co2 = co2 + random.randint(-20, 30)
    co2 = max(420, min(co2, 2000))

    reading = {
        "co2_ppm": co2,
        "temperature_c": round(random.uniform(20, 23), 1),
        "humidity_pct": round(random.uniform(35, 45), 1),
    }

    try:
        response = httpx.post(URL, json=reading)
        print(response.status_code, reading)
    except httpx.RequestError as error:
        print("Could not send reading:", error)
    
    time.sleep(5)