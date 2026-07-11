import requests

url = "https://jsonplaceholder.typicode.com/users"

naya_user = {
    "name": "Firasat Ali",
    "username": "firasat",
    "email": "firasat@example.com"
}

print("--- API POST Automation Test Shuru ---")

response = requests.post(url, json=naya_user)

print(f"Actual Status Code: {response.status_code}")

assert response.status_code == 201, f"Expected 201, but got {response.status_code}"
print("Pass: Status Code 201 Created bilkul sahi hai!")

response_data = response.json()
print(f"Server ne yeh ID allot ki: {response_data['id']}")

assert response_data['name'] == "Firasat Ali", "User Name match nahi hua!"
print("Pass: Created User Name bilkul perfect verify ho gaya!")

print("--- API Test Status: ALL PASSED ---")