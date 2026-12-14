
import requests
from getpass import getpass

BASE_URL = "http://127.0.0.1:8000"

token = input("Enter your Inspector login token: ").strip()

headers = {
    "Authorization": f"Token {token}"
}

response = requests.get(
    f"{BASE_URL}/api/auth/inspector-test/",
    headers=headers
)

print("\nStatus Code:", response.status_code)
print("Response:", response.text)
