import json
import time
from pathlib import Path

import boto3
import requests
from moto import mock_aws


# Location of FastAPI application logs
LOG_PATH = (
    Path(__file__).resolve().parents[2]
    / "api_development"
    / "application.log"
)


@mock_aws
def test_signup_cloudwatch_log(base_url, signup_payload):

    # Step 1: Send a real signup API request
    response = requests.post(
        f"{base_url}/signup",
        json=signup_payload,
        timeout=10
    )

    assert response.status_code == 201

    # Step 2: Capture request ID from response
    request_id = response.headers["X-Request-ID"]

    # Step 3: Read the actual application log
    assert LOG_PATH.is_file()

    with LOG_PATH.open("r", encoding="utf-8") as file:
        logs = [
            json.loads(line)
            for line in file
            if line.strip()
        ]

    matching_logs = [
        log for log in logs
        if log["request_id"] == request_id
    ]

    assert len(matching_logs) == 1

    actual_api_log = matching_logs[0]

    # Step 4: Create simulated CloudWatch client
    client = boto3.client(
        "logs",
        region_name="ap-south-1"
    )

    log_group = "/myapp/signup"
    log_stream = "signup-integration-tests"

    client.create_log_group(
        logGroupName=log_group
    )

    client.create_log_stream(
        logGroupName=log_group,
        logStreamName=log_stream
    )

    # Step 5: Upload actual API log to simulated CloudWatch
    client.put_log_events(
        logGroupName=log_group,
        logStreamName=log_stream,
        logEvents=[
            {
                "timestamp": int(time.time() * 1000),
                "message": json.dumps(actual_api_log)
            }
        ]
    )

    # Step 6: Retrieve log using Boto3
    cloudwatch_response = client.filter_log_events(
        logGroupName=log_group,
        filterPattern=request_id
    )

    assert len(cloudwatch_response["events"]) == 1

    # Step 7: Read retrieved log
    cloudwatch_log = json.loads(
        cloudwatch_response["events"][0]["message"]
    )

    # Step 8: Validate log information
    assert cloudwatch_log["request_id"] == request_id
    assert cloudwatch_log["method"] == "POST"
    assert cloudwatch_log["endpoint"] == "/signup"
    assert cloudwatch_log["status_code"] == response.status_code
    assert cloudwatch_log["duration_ms"] >= 0
    assert cloudwatch_log["timestamp"]