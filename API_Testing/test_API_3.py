#PATCH Request

import pytest
import json
import requests

base_url = "https://gorest.co.in"
endpoint = "/public/v2/users/"

auth = "Bearer 1d4f6a63667a0e76ef5ab92a738f59d338d49fecba05471e35546f54465d0b2e"
headers = {
            "Content-type" : "application/json",
            "Authorization" : auth
}
        
user_id = 8233126
url = base_url + endpoint + str(user_id)

def test_patch():
    try: 
        data = {   
            "name": "Mukund_Velraj",
            "email": f"mukund_v6754@gmail.com",
            "gender": "male",
            "status": "inactive"
        }
        response =  requests.patch(url,json=data, headers=headers)
        response_data = response.json()
        print("The Updated Dataset: ",response_data)
        expected_status = 200
        assert response.status_code == expected_status
        assert response_data['status'] == "inactive"
    except requests.exceptions.RequestException as e:
        print("Unexcepted error :", e)