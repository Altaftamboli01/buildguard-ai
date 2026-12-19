
import requests

building_id = input("Enter Building ID: ")
token = input("Enter authentication token: ")

url = f"http://127.0.0.1:8000/api/buildings/detail/{building_id}/"

headers = {
    "Authorization": f"Token {token}"
}

response = requests.get(url, headers=headers)

print("Status Code:", response.status_code)
print("Response:", response.text)
