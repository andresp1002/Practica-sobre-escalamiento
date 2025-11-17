import requests
import time

url = "http://localhost/status"

for i in range(50):
    try:
        response = requests.get(url)
        print(f"Request {i+1}: {response.json()}")
    except Exception as e:
        print("Error en la petición")
    time.sleep(0.1)
