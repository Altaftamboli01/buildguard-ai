import requests

url = "http://127.0.0.1:8000/api/inspections/building/3/history/"

token = "35f104528be994f537a5a4bc583d0a7536d46cef"

headers = {
    "Authorization": f"Token {token}"
}

response = requests.get(url, headers=headers)

print("Status Code:", response.status_code)
print("Response:", response.text)