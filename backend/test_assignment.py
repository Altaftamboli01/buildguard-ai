
import requests

API_URL = "http://127.0.0.1:8000/api/buildings/assign/"

token = input("Enter Building Owner token: ")

payload = {
    "building": 1,
    "user": 7,
    "role": "INSPECTOR"
}

headers = {
    "Authorization": f"Token {token}",
    "Content-Type": "application/json"
}

response = requests.post(
    API_URL,
    json=payload,
    headers=headers
)

print("Status Code:", response.status_code)
print("Response:", response.json())
