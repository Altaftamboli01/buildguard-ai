import requests

url = "http://127.0.0.1:8000/api/inspections/create/"

token = "35f104528be994f537a5a4bc583d0a7536d46cef"

headers = {
    "Authorization": f"Token {token}",
    "Content-Type": "application/json"
}

data = {
    "building": 3,
    "inspector": 2,
    "inspection_type": "ROUTINE",
    "inspection_date": "2026-12-19",
    "observations": "Initial visual inspection scheduled.",
    "status": "SCHEDULED"
}

response = requests.post(url, json=data, headers=headers)

print("Status Code:", response.status_code)
print("Response:", response.text)