import json
import subprocess
import sys
from pathlib import Path

import boto3
import requests


# Project root
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Moto CloudWatch configuration
ENDPOINT_URL = "http://127.0.0.1:5000"
REGION = "ap-south-1"

LOG_GROUP = "/myapp/signup"
LOG_STREAM = "fastapi-application"


def test_signup_cloudwatch_end_to_end(base_url, signup_payload):

    # Step 1: Send a real signup API request
    response = requests.post(
        f"{base_url}/signup",
        json=signup_payload,
        timeout=10
    )

    # Verify successful signup
    assert response.status_code == 201

    # Step 2: Capture request ID from API response
    request_id = response.headers["X-Request-ID"]

    assert request_id

    # Step 3: Run the separate log forwarder
    result = subprocess.run(
        [sys.executable, "log_forwarder.py"],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
        timeout=30
    )

    # Verify forwarder executed successfully
    assert result.returncode == 0, result.stderr

    # Step 4: Connect to Moto CloudWatch
    client = boto3.client(
        "logs",
        endpoint_url=ENDPOINT_URL,
        region_name=REGION,
        aws_access_key_id="testing",
        aws_secret_access_key="testing"
    )

    # Step 5: Retrieve CloudWatch logs
    matching_logs = []
    next_token = None

    while True:

        params = {
            "logGroupName": LOG_GROUP,
            "logStreamNames": [LOG_STREAM]
        }

        if next_token:
            params["nextToken"] = next_token

        cloudwatch_response = client.filter_log_events(
            **params
        )

        # Step 6: Find the exact request ID
        for event in cloudwatch_response.get("events", []):

            log = json.loads(event["message"])

            if log.get("request_id") == request_id:
                matching_logs.append(log)

        new_token = cloudwatch_response.get("nextToken")

        if not new_token or new_token == next_token:
            break

        next_token = new_token

    # Step 7: Verify exactly one matching log exists
    assert len(matching_logs) == 1, (
        f"Expected 1 log for request ID {request_id}, "
        f"but found {len(matching_logs)}"
    )

    # Step 8: Select the matching log
    cloudwatch_log = matching_logs[0]

    # Step 9: Validate log against actual API response
    assert cloudwatch_log["request_id"] == request_id

    assert cloudwatch_log["method"] == "POST"

    assert cloudwatch_log["endpoint"] == "/signup"

    assert cloudwatch_log["status_code"] == response.status_code

    assert cloudwatch_log["duration_ms"] >= 0

    assert cloudwatch_log["timestamp"]

    print(
        f"\nSuccessfully validated CloudWatch log "
        f"for request ID: {request_id}"
    )