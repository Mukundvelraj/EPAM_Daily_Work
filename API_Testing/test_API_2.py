#POST request

import pytest
import requests
import json
import random

def test_post():
    base_url = "https://gorest.co.in"
    endpoint = "/public/v2/users"

    auth = "Bearer 1d4f6a63667a0e76ef5ab92a738f59d338d49fecba05471e35546f54465d0b2e"
    headers = {
        "Content-type" : "application/json",
        "Authorization" : auth}

    url = base_url + endpoint
    rand_num = random.randint(1000, 9999)
    data = {   
        "name": "Mukund_Velraj",
        "email": f"mukund_v{rand_num}@gmail.com",
        "gender": "male",
        "status": "active"
    }
    response = requests.post(url, json=data, headers=headers)
    response_data = response.json()
    expected_status = 201
    print(response_data)
    assert response.status_code == expected_status,f"the Actual error code = {response.status_code}"
    assert 'id' in response_data
    print(response_data['id'])