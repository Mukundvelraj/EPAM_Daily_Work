#GET request

import pytest
import requests
import json

base_url = "https://gorest.co.in"
endpoint = "/public/v2/users/7583031"
url = base_url + endpoint
print(url)

def test_get():
    response = requests.get(url)
    response_data = json.dumps(response.json(), indent = 5)
    print(f"The data received from the URL {response_data}")
    expected_status = 200
    assert response.status_code == expected_status, f"Expected {expected_status}, but got {response.status_code}"
    assert 'id' in response_data
