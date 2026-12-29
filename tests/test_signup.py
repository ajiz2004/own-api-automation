
import requests
import json
from pathlib import Path
from jsonschema import validate

# TC_01: Successful User Registration
def test_successful_signup(base_url,signup_payload):

    response = requests.post(
        f"{base_url}/signup",
        json=signup_payload,
        timeout=10
    )

    assert response.status_code == 201

    response_body = response.json()

    assert response_body["message"] == "User registered successfully"

    assert response_body["user"]["name"] == signup_payload["name"]

    assert response_body["user"]["email"] == signup_payload["email"]

    assert "password" not in response_body["user"]


# TC_02: Duplicate Email
def test_duplicate_email(base_url,signup_payload):

    # First registration
    first_response = requests.post(
        f"{base_url}/signup",
        json=signup_payload,
        timeout=10
    )

    assert first_response.status_code == 201

    # Register the SAME email again
    second_response = requests.post(
        f"{base_url}/signup",
        json=signup_payload,
        timeout=10
    )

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
def test_additional_field(base_url,signup_payload):

    payload = {
        **signup_payload,
        "age": 25
    }

    response = requests.post(f"{base_url}/signup", json=payload,timeout=10)

    assert response.status_code == 201
    assert response.json()["user"]["email"] == signup_payload["email"]

    # Verify that the additional field is ignored
    assert "age" not in response.json()["user"]

# TC_14: Password Not Exposed in Response
def test_password_not_exposed(base_url,signup_payload):

    
    response = requests.post(f"{base_url}/signup", json=signup_payload,timeout=10)

    assert response.status_code == 201
    
    assert "password" not in response.json()["user"]


# TC_15: Special Characters in Name
def test_special_characters_in_name(base_url,signup_payload):

    payload = {
        **signup_payload,
        "name": "Abdul@123"
    
    }

    response = requests.post(f"{base_url}/signup", json=payload)

    assert response.status_code == 201
    assert response.json()["user"]["name"] == "Abdul@123"


# TC_16: Wrong HTTP Method
def test_wrong_http_method(base_url):

    response = requests.get(f"{base_url}/signup")

    assert response.status_code == 405
def test_signup_response_schema(base_url, signup_payload):

    response = requests.post(
        f"{base_url}/signup",
        json=signup_payload,
        timeout=10
    )

    assert response.status_code == 201

    schema_path = (
        Path(__file__).resolve().parent.parent
        / "schemas"
        / "signup_schema.json"
    )

    with schema_path.open(encoding="utf-8") as file:
        schema = json.load(file)

    validate(
        instance=response.json(),
        schema=schema
    )

    assert response.json()["message"] == "User registered successfully"