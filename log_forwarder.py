import json
import time
from pathlib import Path

import boto3
from botocore.exceptions import ClientError


# FastAPI application log location
LOG_PATH = (
    Path(__file__).resolve().parent.parent
    / "api_development"
    / "application.log"
)

# Remember the last processed position
OFFSET_PATH = Path(__file__).resolve().parent / ".log_offset"

# Local Moto CloudWatch configuration
ENDPOINT_URL = "http://127.0.0.1:5000"
REGION = "ap-south-1"

LOG_GROUP = "/myapp/signup"
LOG_STREAM = "fastapi-application"


def get_client():
    return boto3.client(
        "logs",
        endpoint_url=ENDPOINT_URL,
        region_name=REGION,
        aws_access_key_id="testing",
        aws_secret_access_key="testing"
    )


def ensure_log_resources(client):

    try:
        client.create_log_group(
            logGroupName=LOG_GROUP
        )
    except client.exceptions.ResourceAlreadyExistsException:
        pass

    try:
        client.create_log_stream(
            logGroupName=LOG_GROUP,
            logStreamName=LOG_STREAM
        )
    except client.exceptions.ResourceAlreadyExistsException:
        pass


def forward_logs():

    if not LOG_PATH.is_file():
        print(f"Log file not found: {LOG_PATH}")
        return

    client = get_client()
    ensure_log_resources(client)

    offset = 0

    if OFFSET_PATH.exists():
        offset = int(OFFSET_PATH.read_text().strip())

    with LOG_PATH.open("r", encoding="utf-8") as file:

        file.seek(offset)

        new_lines = file.readlines()

        new_offset = file.tell()

    events = []

    for line in new_lines:

        if not line.strip():
            continue

        log = json.loads(line)

        events.append({
            "timestamp": int(time.time() * 1000),
            "message": json.dumps(log)
        })

    if not events:
        print("No new logs to forward.")
        return

    # CloudWatch expects events ordered by timestamp
    events.sort(key=lambda event: event["timestamp"])

    client.put_log_events(
        logGroupName=LOG_GROUP,
        logStreamName=LOG_STREAM,
        logEvents=events
    )

    # Save offset only after successful upload
    OFFSET_PATH.write_text(str(new_offset))

    print(f"Forwarded {len(events)} log entries to Moto CloudWatch.")


if __name__ == "__main__":
    forward_logs()