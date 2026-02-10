import requests

# Test the GET API
try:
    response = requests.get('http://localhost:5000/api/clients')
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
except Exception as e:
    print(f"Error: {e}")
