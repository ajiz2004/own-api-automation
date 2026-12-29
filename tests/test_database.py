import sqlite3
import requests

from pathlib import Path
from contextlib import closing
from passlib.context import CryptContext


# Locate SQLite database
DB_PATH = Path(__file__).resolve().parents[2] / "api_development" / "users.db"

# Password verification
pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


# TC_DB01: Verify registered user exists in database
def test_user_saved_in_database(base_url, signup_payload):

    # Register user using API
    response = requests.post(
        f"{base_url}/signup",
        json=signup_payload,
        timeout=10
    )

    assert response.status_code == 201

    # Verify the expected database exists
    assert DB_PATH.is_file(), f"Database not found: {DB_PATH}"

    # Connect to SQLite database
    with closing(sqlite3.connect(DB_PATH)) as connection:

        connection.row_factory = sqlite3.Row

        user = connection.execute(
            """
            SELECT id, name, email
            FROM users
            WHERE email = ?
            """,
            (signup_payload["email"],)
        ).fetchone()

    # Validate database record
    assert user is not None

    assert user["id"] == response.json()["user"]["id"]

    assert user["name"] == signup_payload["name"]

    assert user["email"] == signup_payload["email"]


# TC_DB02: Verify password is hashed in database
def test_password_hash_in_database(base_url, signup_payload):

    # Register user using API
    response = requests.post(
        f"{base_url}/signup",
        json=signup_payload,
        timeout=10
    )

    assert response.status_code == 201

    assert DB_PATH.is_file(), f"Database not found: {DB_PATH}"

    # Retrieve stored password
    with closing(sqlite3.connect(DB_PATH)) as connection:

        result = connection.execute(
            """
            SELECT password
            FROM users
            WHERE email = ?
            """,
            (signup_payload["email"],)
        ).fetchone()

    assert result is not None

    stored_password = result[0]

    # Password must not be stored as plaintext
    assert stored_password != signup_payload["password"]

    # Verify stored hash matches original password
    assert pwd_context.verify(
        signup_payload["password"],
        stored_password
    )