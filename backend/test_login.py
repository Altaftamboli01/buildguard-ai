import requests

url = "http://127.0.0.1:8000/api/auth/login/"

data = {
    "email": "omkar123@gmail.com",
    "password": "omkarkhodve420"
}

response = requests.post(url, json=data)

print("Status Code:", response.status_code)
print("Response:", response.text)