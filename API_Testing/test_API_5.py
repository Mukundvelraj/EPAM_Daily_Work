import pytest
import json
import requests
import random


auth = "Bearer 1d4f6a63667a0e76ef5ab92a738f59d338d49fecba05471e35546f54465d0b2e"
headers = {
    "Content-type": "application/json",
    "Authorization": auth
}

@pytest.fixture(scope="session")
def url_link():
    base_url = "https://gorest.co.in"
    endpoint = "/public/v2/users"
    url = base_url + endpoint
    print(f"\nBase URL: {url}")
    return url

@pytest.fixture
def create_user(url_link):
    rand_num = random.randint(1000, 9999)
    data = {
        "name": "Vanitha Shree",
        "email": f"vanitha{rand_num}@gmail.com",
        "gender": "female",
        "status": "active"
    }
    response = requests.post(url_link, json=data, headers=headers)
    response_data = response.json()
    print("\nPOST Response:", response_data)

    expected_status = 201
    assert response.status_code == expected_status, f"Expected {expected_status}, got {response.status_code}"
    assert 'id' in response_data

    return response_data['id']


def test_get(url_link, create_user):
    user_url = f"{url_link}/{create_user}"
    response = requests.get(user_url, headers=headers)
    response_data = response.json()
    print("\nGET Response:", json.dumps(response_data, indent=4))

    expected_status = 200
    assert response.status_code == expected_status, f"Expected {expected_status}, got {response.status_code}"
    assert response_data['id'] == create_user

def test_patch(url_link, create_user):
    user_url = f"{url_link}/{create_user}"
    rand_num = random.randint(10000, 99999)
    data = {
        "name": "Geetha Velraj",
        "email": f"geetha_v{rand_num}@gmail.com",
        "gender": "female",
        "status": "inactive"
    }
    response = requests.patch(user_url, json=data, headers=headers)
    response_data = response.json()
    print("\nPATCH Response:", json.dumps(response_data, indent=4))

    expected_status = 200
    assert response.status_code == expected_status, f"Expected {expected_status}, got {response.status_code}"
    assert response_data['status'] == "inactive"
    assert response_data['name'] == "Geetha Velraj"