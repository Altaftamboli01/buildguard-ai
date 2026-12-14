
import requests
from getpass import getpass

BASE_URL = "http://127.0.0.1:8000"

# Enter your login token securely
token = getpass("Enter your login token: ").strip()

# Authentication header
headers = {
    "Authorization": f"Token {token}"
}

# Send logout request
response = requests.post(
    f"{BASE_URL}/api/auth/Logout/",
    headers=headers
)

# Display response
print("\nStatus Code:", response.status_code)
print("Response:", response.text)

if response.status_code == 200:
    print("\nLogout completed successfully!")

elif response.status_code == 401:
    print("\nAuthentication failed. Token is invalid or expired.")

else:
    print("\nSomething went wrong. Check the response above.")
