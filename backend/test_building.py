
import requests
from getpass import getpass

BASE_URL = "http://127.0.0.1:8000"

token = input("Enter your Building Owner login token: ").strip()

headers = {
    "Authorization": f"Token {token}"
}

building_data = {
    "name": "Green Valley Apartments",
    "address": "Baner Road",
    "city": "Pune",
    "state": "Maharashtra",
    "postal_code": "411045",
    "building_type": "RESIDENTIAL",
    "construction_year": 2018,
    "number_of_floors": 5,
    "structural_material": "RCC",
    "description": "Residential apartment building for testing."
}

response = requests.post(
    f"{BASE_URL}/api/buildings/create/",
    headers=headers,
    json=building_data
)

print("\nStatus Code:", response.status_code)
print("Response:", response.text)

if response.status_code == 201:
    print("\nBuilding registered successfully!")
elif response.status_code == 403:
    print("\nAccess denied. Check your account role and approval status.")
elif response.status_code == 401:
    print("\nAuthentication failed. Check your login token.")
else:
    print("\nRegistration failed. Check the response above.")
