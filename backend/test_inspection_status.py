import requests

url = "http://127.0.0.1:8000/api/inspections/1/status/"

token = "e7e3c67acdac22df0bb73889b2a5ca09ce9da254"

headers = {
    "Authorization": f"Token {token}",
    "Content-Type": "application/json"
}

data = {
    "status": "IN_PROGRESS"
}

response = requests.patch(
    url,
    json=data,
    headers=headers
)

print("Status Code:", response.status_code)
print("Response:", response.text)