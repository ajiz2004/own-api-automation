import requests
import uuid
import pytest
import json
from pathlib import Path
from jsonschema import validate

# TC_00: Login with Dynamically Registered User
def test_login_with_registered_user(base_url, registered_user):

    payload = {
        "email": registered_user["email"],
        "password": registered_user["password"]
    }

    response = requests.post(
        f"{base_url}/login",
        json=payload,
        timeout=10
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Login successful"
    assert response.json()["user"]["email"] == registered_user["email"]
    assert "password" not in response.json()["user"]


# TC_01: Successful Login
def test_successful_login(base_url, registered_user):

    payload = {
        "email": registered_user["email"],
        "password": registered_user["password"]
    }

    response = requests.post(
        f"{base_url}/login",
        json=payload,
        timeout=10
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Login successful"
    assert response.json()["user"]["email"] == registered_user["email"]


# TC_02: Login with Incorrect Password
def test_incorrect_password(base_url, registered_user):

    payload = {
        "email": registered_user["email"],
        "password": "Wrong@123"
    }

    response = requests.post(
        f"{base_url}/login",
        json=payload,
        timeout=10
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password"


# TC_03: Login with Unregistered Email
def test_unregistered_email(base_url):

    unique_email = f"unknown_{uuid.uuid4().hex}@example.com"

    payload = {
        "email": unique_email,
        "password": "Test@12345"
    }

    response = requests.post(
        f"{base_url}/login",
        json=payload,
        timeout=10
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password"


# TC_04: Login Using Uppercase Email
def test_uppercase_email(base_url, registered_user):

    payload = {
        "email": registered_user["email"].upper(),
        "password": registered_user["password"]
    }

    response = requests.post(
        f"{base_url}/login",
        json=payload,
        timeout=10
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Login successful"
    assert response.json()["user"]["email"] == registered_user["email"]


# TC_05 to TC_08: Login Input Validation
@pytest.mark.parametrize(
    "payload",
    [
        {"password": "Test@12345"},
        {"email": "test@example.com"},
        {
            "email": "invalid-email",
            "password": "Test@12345"
        },
        {
            "email": "test@example.com",
            "password": ""
        }
    ],
    ids=[
        "missing_email",
        "missing_password",
        "invalid_email",
        "empty_password"
    ]
)
def test_login_validation(base_url, payload):

    response = requests.post(
        f"{base_url}/login",
        json=payload,
        timeout=10
    )

    assert response.status_code == 422


# TC_09: Verify Password Is Not Exposed
def test_password_not_exposed(base_url, registered_user):

    payload = {
        "email": registered_user["email"],
        "password": registered_user["password"]
    }

    response = requests.post(
        f"{base_url}/login",
        json=payload,
        timeout=10
    )

    assert response.status_code == 200

    response_body = response.json()

    assert "password" not in response_body["user"]
    assert response_body["user"]["email"] == registered_user["email"]


# TC_10: Verify Incorrect Password Does Not Authenticate
def test_incorrect_password_authentication(base_url, registered_user):

    payload = {
        "email": registered_user["email"],
        "password": "Wrong@123"
    }

    response = requests.post(
        f"{base_url}/login",
        json=payload,
        timeout=10
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password"

def test_login_response_schema(base_url, registered_user):

    payload = {
        "email": registered_user["email"],
        "password": registered_user["password"]
    }

    response = requests.post(
        f"{base_url}/login",
        json=payload,
        timeout=10
    )

    assert response.status_code == 200

    schema_path = (
        Path(__file__).resolve().parent.parent
        / "schemas"
        / "login_schema.json"
    )

    with schema_path.open(encoding="utf-8") as file:
        schema = json.load(file)

    validate(
        instance=response.json(),
        schema=schema
    )