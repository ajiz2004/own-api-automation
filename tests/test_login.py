import requests


# TC_01: Successful Login
def test_successful_login(base_url):

    payload = {
        "email": "abdul@example.com",
        "password": "Abdul@123"
    }

    response = requests.post(f"{base_url}/login", json=payload)

    assert response.status_code == 200
    assert response.json()["message"] == "Login successful"


# TC_02: Login with Incorrect Password
def test_incorrect_password(base_url):

    payload = {
        "email": "abdul@example.com",
        "password": "Wrong@123"
    }

    response = requests.post(f"{base_url}/login", json=payload)

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password"


# TC_03: Login with Unregistered Email
def test_unregistered_email(base_url):

    payload = {
        "email": "unknown@example.com",
        "password": "Abdul@123"
    }

    response = requests.post(f"{base_url}/login", json=payload)

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password"


# TC_04: Login Using Uppercase Email
def test_uppercase_email(base_url):

    payload = {
        "email": "ABDUL@EXAMPLE.COM",
        "password": "Abdul@123"
    }

    response = requests.post(f"{base_url}/login", json=payload)

    assert response.status_code == 200
    assert response.json()["message"] == "Login successful"


# TC_05: Login Without Email
def test_missing_email(base_url):

    payload = {
        "password": "Abdul@123"
    }

    response = requests.post(f"{base_url}/login", json=payload)

    assert response.status_code == 422


# TC_06: Login Without Password
def test_missing_password(base_url):

    payload = {
        "email": "abdul@example.com"
    }

    response = requests.post(f"{base_url}/login", json=payload)

    assert response.status_code == 422


# TC_07: Login With Invalid Email Format
def test_invalid_email(base_url):

    payload = {
        "email": "abdul@invalid",
        "password": "Abdul@123"
    }

    response = requests.post(f"{base_url}/login", json=payload)

    assert response.status_code == 422


# TC_08: Login With Empty Password
def test_empty_password(base_url):

    payload = {
        "email": "abdul@example.com",
        "password": ""
    }

    response = requests.post(f"{base_url}/login", json=payload)

    assert response.status_code == 422


# TC_09: Verify Password Is Not Exposed
def test_password_not_exposed(base_url):

    payload = {
        "email": "abdul@example.com",
        "password": "Abdul@123"
    }

    response = requests.post(f"{base_url}/login", json=payload)

    assert response.status_code == 200
    assert "password" not in response.json()["user"]


# TC_10: Verify Incorrect Password Does Not Authenticate
def test_incorrect_password_authentication(base_url):

    payload = {
        "email": "abdul@example.com",
        "password": "Wrong@123"
    }

    response = requests.post(f"{base_url}/login", json=payload)

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password"
