#PUT request

import pytest
import json
import requests
import random

def test_put():
    base_url = "https://gorest.co.in"
    endpoint = "/public/v2/users/"

    auth = "Bearer 1d4f6a63667a0e76ef5ab92a738f59d338d49fecba05471e35546f54465d0b2e"
    headers = {
            "Content-type" : "application/json",
            "Authorization" : auth
    }

    user_id = 8233126
    url = base_url + endpoint + str(user_id)

    rand_num = random.randint(1000,1000)
    data = {   
        "name": "Geetha Velraj",
        "email": f"geetha_v{rand_num}@gmail.com",
        "gender": "female",
        "status": "active"
    }
    response = requests.put(url,headers=headers,json=data)
    response_data = response.json()
    expected_status = 200
    assert response.status_code == expected_status
    assert response_data['name'] == "Geetha Velraj"
    assert response_data['status'] == "active"
    print(f"the Resource updated dataset :", response_data)
