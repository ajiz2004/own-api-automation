import json
import uuid

import boto3


# Local Moto CloudWatch configuration
ENDPOINT_URL = "http://127.0.0.1:5000"
REGION = "ap-south-1"

LOG_GROUP = "/myapp/signup"
LOG_STREAM = "fastapi-application"


def test_forwarded_cloudwatch_logs():

    # Step 1: Connect to Moto CloudWatch
    client = boto3.client(
        "logs",
        endpoint_url=ENDPOINT_URL,
        region_name=REGION,
        aws_access_key_id="testing",
        aws_secret_access_key="testing"
    )

    # Step 2: Retrieve forwarded logs
    response = client.filter_log_events(
        logGroupName=LOG_GROUP,
        logStreamNames=[LOG_STREAM]
    )

    events = response["events"]

    # Step 3: Verify logs exist
    assert len(events) > 0, "No CloudWatch logs found"

    # Step 4: Validate every retrieved log
    for event in events:

        log = json.loads(event["message"])

        # Verify request ID is valid UUID
        request_id = uuid.UUID(log["request_id"])

        assert request_id.version == 4

        # Verify HTTP method
        assert log["method"] in [
            "GET",
            "POST",
            "PUT",
            "PATCH",
            "DELETE"
        ]

        # Verify endpoint
        assert log["endpoint"] in [
            "/signup",
            "/login"
        ]

        # Verify HTTP status code
        assert 100 <= log["status_code"] <= 599

        # Verify processing time
        assert log["duration_ms"] >= 0

        # Verify timestamp exists
        assert log["timestamp"]

    print(
        f"\nSuccessfully validated {len(events)} "
        "CloudWatch log entries"
    )