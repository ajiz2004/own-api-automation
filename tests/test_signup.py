
import requests


# TC_01: Successful User Registration
def test_successful_signup(base_url):

    payload = {
        "name": "Test User",
        "email": "testuser01@example.com",
        "password": "Test@12345"
    }

    response = requests.post(f"{base_url}/signup", json=payload)

    assert response.status_code == 201
    assert response.json()["message"] == "User registered successfully"
    assert response.json()["user"]["name"] == "Test User"
    assert response.json()["user"]["email"] == "testuser01@example.com"
    assert "password" not in response.json()["user"]


# TC_02: Duplicate Email
def test_duplicate_email(base_url):

    payload = {
        "name": "Test User",
        "email": "duplicate@example.com",
        "password": "Test@12345"
    }

    first_response = requests.post(f"{base_url}/signup", json=payload)
    assert first_response.status_code == 201

    second_response = requests.post(f"{base_url}/signup", json=payload)

    assert second_response.status_code == 409
    assert second_response.json()["detail"] == "Email already registered"


# TC_03: Invalid Email
def test_invalid_email(base_url):

    payload = {
        "name": "Test User",
        "email": "abdul@invalid",
        "password": "Test@12345"
    }

    response = requests.post(f"{base_url}/signup", json=payload)

    assert response.status_code == 422


# TC_04: Missing Name
def test_missing_name(base_url):

    payload = {
        "email": "missingname@example.com",
        "password": "Test@12345"
    }

    response = requests.post(f"{base_url}/signup", json=payload)

    assert response.status_code == 422


# TC_05: Missing Email
def test_missing_email(base_url):

    payload = {
        "name": "Test User",
        "password": "Test@12345"
    }

    response = requests.post(f"{base_url}/signup", json=payload)

    assert response.status_code == 422


# TC_06: Missing Password
def test_missing_password(base_url):

    payload = {
        "name": "Test User",
        "email": "missingpassword@example.com"
    }

    response = requests.post(f"{base_url}/signup", json=payload)

    assert response.status_code == 422


# TC_07: Empty Name
def test_empty_name(base_url):

    payload = {
        "name": "",
        "email": "emptyname@example.com",
        "password": "Test@12345"
    }

    response = requests.post(f"{base_url}/signup", json=payload)

    assert response.status_code == 422


# TC_08: Name Below Minimum Length
def test_short_name(base_url):

    payload = {
        "name": "A",
        "email": "shortname@example.com",
        "password": "Test@12345"
    }

    response = requests.post(f"{base_url}/signup", json=payload)

    assert response.status_code == 422


# TC_09: Name Above Maximum Length
def test_long_name(base_url):

    payload = {
        "name": "A" * 51,
        "email": "longname@example.com",
        "password": "Test@12345"
    }

    response = requests.post(f"{base_url}/signup", json=payload)

    assert response.status_code == 422


# TC_10: Password Below Minimum Length
def test_short_password(base_url):

    payload = {
        "name": "Test User",
        "email": "shortpassword@example.com",
        "password": "Ab@123"
    }

    response = requests.post(f"{base_url}/signup", json=payload)

    assert response.status_code == 422


# TC_11: Empty Email
def test_empty_email(base_url):

    payload = {
        "name": "Test User",
        "email": "",
        "password": "Test@12345"
    }

    response = requests.post(f"{base_url}/signup", json=payload)

    assert response.status_code == 422


# TC_12: Empty Password
def test_empty_password(base_url):

    payload = {
        "name": "Test User",
        "email": "emptypassword@example.com",
        "password": ""
    }

    response = requests.post(f"{base_url}/signup", json=payload)

    assert response.status_code == 422


# TC_13: Additional Field
def test_additional_field(base_url):

    payload = {
        "name": "Test User",
        "email": "extra@example.com",
        "password": "Test@12345",
        "age": 25
    }

    response = requests.post(f"{base_url}/signup", json=payload)

    assert response.status_code == 201
    assert response.json()["user"]["email"] == "extra@example.com"


# TC_14: Password Not Exposed in Response
def test_password_not_exposed(base_url):

    payload = {
        "name": "Test User",
        "email": "security@example.com",
        "password": "Secret@123"
    }

    response = requests.post(f"{base_url}/signup", json=payload)

    assert response.status_code == 201
    assert "password" not in response.json()["user"]


# TC_15: Special Characters in Name
def test_special_characters_in_name(base_url):

    payload = {
        "name": "Abdul@123",
        "email": "specialname@example.com",
        "password": "Test@12345"
    }

    response = requests.post(f"{base_url}/signup", json=payload)

    assert response.status_code == 201
    assert response.json()["user"]["name"] == "Abdul@123"


# TC_16: Wrong HTTP Method
def test_wrong_http_method(base_url):

    response = requests.get(f"{base_url}/signup")

    assert response.status_code == 405
