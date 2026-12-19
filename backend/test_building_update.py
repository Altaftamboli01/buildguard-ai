import requests

# url = "http://127.0.0.1:8000/api/buildings/update/1/"
url = "http://127.0.0.1:8000/api/buildings/update/1/"
token = "35f104528be994f537a5a4bc583d0a7536d46cef"

headers = {
    "Authorization": f"Token {token}",
    "Content-Type": "application/json"
}

data = {
    "name": "Updated Green Valley Apartments",
    "address": "Main Road",
    "city": "Pune",
    "state": "Maharashtra",
    "postal_code": "411001",
    "building_type": "RESIDENTIAL",
    "construction_year": 2015,
    "number_of_floors": 5,
    "structural_material": "RCC",
    "description": "Updated building details"
}

response = requests.put(url, json=data, headers=headers)

print("Status Code:", response.status_code)
print("Response:", response.text)