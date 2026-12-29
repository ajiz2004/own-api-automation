import json
import time
import uuid

import boto3
from moto import mock_aws


@mock_aws
def test_cloudwatch_signup_log():

    # Step 1: Connect to simulated CloudWatch
    client = boto3.client(
        "logs",
        region_name="ap-south-1"
    )

    # Step 2: Create log group
    log_group = "/myapp/signup"

    client.create_log_group(
        logGroupName=log_group
    )

    # Step 3: Create log stream
    log_stream = "signup-api-tests"

    client.create_log_stream(
        logGroupName=log_group,
        logStreamName=log_stream
    )

    # Step 4: Prepare sample signup log
    request_id = uuid.uuid4().hex

    log_entry = {
        "request_id": request_id,
        "method": "POST",
        "endpoint": "/signup",
        "status_code": 201
    }

    # Step 5: Store log in simulated CloudWatch
    client.put_log_events(
        logGroupName=log_group,
        logStreamName=log_stream,
        logEvents=[
            {
                "timestamp": int(time.time() * 1000),
                "message": json.dumps(log_entry)
            }
        ]
    )

    # Step 6: Retrieve matching log
    response = client.filter_log_events(
        logGroupName=log_group,
        filterPattern=request_id
    )

    # Step 7: Verify log exists
    assert len(response["events"]) == 1

    # Step 8: Convert log message into Python dictionary
    actual_log = json.loads(
        response["events"][0]["message"]
    )

    # Step 9: Validate log information
    assert actual_log["request_id"] == request_id
    assert actual_log["method"] == "POST"
    assert actual_log["endpoint"] == "/signup"
    assert actual_log["status_code"] == 201