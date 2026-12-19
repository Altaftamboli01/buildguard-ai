
import requests

API_URL = "http://127.0.0.1:8000/api/buildings/list/"

token = input("Enter your authentication token: ")

headers = {
    "Authorization": f"Token {token}"
}

response = requests.get(API_URL, headers=headers)

print("Status Code:", response.status_code)
print("Response:", response.json())
