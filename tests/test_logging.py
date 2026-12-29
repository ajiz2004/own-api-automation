import requests
import json
from pathlib import Path


# Location of application.log in backend project
LOG_PATH = (
    Path(__file__).resolve().parents[2]
    / "api_development"
    / "application.log"
)


# TC_LOG01: Verify signup API logs
def test_signup_log_validation(base_url, signup_payload):

    # Step 1: Send signup request
    response = requests.post(
        f"{base_url}/signup",
        json=signup_payload,
        timeout=10
    )

    assert response.status_code == 201

    # Step 2: Capture request ID
    request_id = response.headers["X-Request-ID"]

    assert request_id

    # Step 3: Verify log file exists
    assert LOG_PATH.is_file(), f"Log file not found: {LOG_PATH}"

    # Step 4: Read application logs
    with LOG_PATH.open("r", encoding="utf-8") as file:
        logs = [
            json.loads(line)
            for line in file
            if line.strip()
        ]

    # Step 5: Find matching request ID
    matching_logs = [
        log for log in logs
        if log["request_id"] == request_id
    ]

    assert len(matching_logs) == 1

    # Step 6: Validate log details
    log_entry = matching_logs[0]

    assert log_entry["method"] == "POST"
    assert log_entry["endpoint"] == "/signup"
    assert log_entry["status_code"] == 201
    assert log_entry["duration_ms"] >= 0
    assert log_entry["timestamp"]