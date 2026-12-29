import pytest
import uuid
import requests
@pytest.fixture
def base_url():
    return "http://127.0.0.1:8000"


@pytest.fixture
def signup_payload():
    unique_id = uuid.uuid4().hex

    return {
        "name": "Test User",
        "email": f"test_{unique_id}@example.com",
        "password": "Test@12345"
    }
@pytest.fixture
def registered_user(base_url, signup_payload):

    response = requests.post(
        f"{base_url}/signup",
        json=signup_payload,
        timeout=10
    )

    assert response.status_code == 201

    return signup_payload