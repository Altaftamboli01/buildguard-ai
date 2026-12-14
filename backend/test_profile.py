
import requests

BASE_URL = "http://127.0.0.1:8000"

token = input("Enter your login token: ").strip()

headers = {
    "Authorization": f"Token {token}"
}

response = requests.get(
    f"{BASE_URL}/api/auth/profile/",
    headers=headers
)

print("Status Code:", response.status_code)
print("Response:", response.text)