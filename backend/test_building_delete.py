import requests

building_id = 7 # Replace with your temporary building ID

url = f"http://127.0.0.1:8000/api/buildings/delete/{1}/"

token = "35f104528be994f537a5a4bc583d0a7536d46cef"

headers = {
    "Authorization": f"Token {token}"
}

response = requests.delete(url, headers=headers)

print("Status Code:", response.status_code)
print("Response:", response.text)