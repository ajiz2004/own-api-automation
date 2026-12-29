# Python Pytest API Automation Framework

A Python-based backend API automation framework developed using Pytest, Requests, SQLite, Boto3, and Moto.

The framework validates user authentication APIs, database records, application logs, and simulated AWS CloudWatch logs.

## Project Overview

This project automates testing of a custom FastAPI backend implementing user registration and login functionality.

The framework includes:

- API functional testing
- Positive and negative testing
- JSON schema validation
- Database validation
- Application log validation
- Request ID correlation
- Mocked AWS CloudWatch testing
- End-to-end log verification

## Technologies Used

- Python 3.11
- Pytest
- Requests
- JSON Schema
- SQLite
- Boto3
- Moto
- FastAPI

## Test Coverage

| Component | Test Cases |
|---|---:|
| Signup API | 17 |
| Login API | 12 |
| SQLite Database | 2 |
| Application Logging | 1 |
| Mocked CloudWatch | 1 |
| API + Mocked CloudWatch | 1 |
| Forwarded Log Validation | 1 |
| CloudWatch E2E Simulation | 1 |
| **Total** | **36** |

All 36 tests passed in the final local regression run.

## Project Structure

```text
own_api_automation/
|
|-- conftest.py
|-- log_forwarder.py
|
|-- schemas/
|   |-- signup_schema.json
|   |-- login_schema.json
|
|-- tests/
|   |-- test_signup.py
|   |-- test_login.py
|   |-- test_database.py
|   |-- test_logging.py
|   |-- test_cloudwatch_mock.py
|   |-- test_cloudwatch_integration.py
|   |-- test_cloudwatch_validation.py
|   |-- test_cloudwatch_e2e.py
|
|-- .gitignore
|-- README.md
```

## API Automation

The framework validates:

- HTTP status codes
- API response messages
- Response JSON structure
- Required fields
- Invalid input handling
- Duplicate registration
- Authentication failures

Pytest fixtures generate reusable test data.

Parametrization supports multiple test scenarios.

## Database Validation

SQLite database tests verify:

- Successful user registration creates a database record.
- User information is stored correctly.
- Passwords are stored as hashes rather than plaintext.

## Application Log Validation

The FastAPI backend generates structured JSON logs.

The logging tests:

1. Send an API request.
2. Capture the response request ID.
3. Read the corresponding application log.
4. Find the matching request ID.
5. Validate the logged request information.

## Mocked AWS CloudWatch Integration

Moto simulates AWS CloudWatch Logs locally.

Boto3 communicates with the simulated CloudWatch service.

The framework supports:

- Creating simulated log groups
- Creating log streams
- Uploading log events
- Retrieving log events
- Validating log information

No real AWS account is required for the simulated tests.

## Log Forwarding

The `log_forwarder.py` script:

1. Reads FastAPI application logs.
2. Identifies new log entries using a saved file offset.
3. Uploads them to the local Moto server.
4. Saves the updated offset after successful upload.

The forwarder is run manually or triggered by the end-to-end test.

## End-to-End CloudWatch Validation

The end-to-end test performs:

1. Send a real signup API request.
2. Capture the response request ID.
3. Execute the log forwarder.
4. Retrieve the matching log from Moto.
5. Validate the request ID, endpoint, HTTP method, and status code.

This verifies the local simulated logging pipeline.

## Installation

Install the required libraries:

```bash
python -m pip install pytest requests jsonschema boto3 "moto[logs]"
```

The FastAPI backend must be installed and running separately.

## Running Tests

Start the FastAPI backend:

```bash
python -m uvicorn main:app --reload
```

Run this command from the backend project directory.

Start Moto in another terminal:

```bash
moto_server -H 127.0.0.1 -p 5000
```

If the Moto executable is unavailable, use:

```bash
python -m moto.server -H 127.0.0.1 -p 5000
```

Run the automation tests from the automation project directory:

```bash
python -m pytest tests/ -v
```

Generate an HTML test report:

```bash
python -m pytest tests/ -v --html=report.html --self-contained-html
```

Some tests require the backend and Moto server to be running.

Database and local logging tests expect the backend and automation repositories to be located in sibling directories.

## Important Notes

- AWS CloudWatch is simulated using Moto.
- No real AWS deployment is included.
- Application logs are stored locally before forwarding.
- The log forwarder does not continuously monitor files.
- Generated databases, application logs, and local offset files are excluded from Git.

## Backend Repository

https://github.com/ajiz2004/own-api-development

## Project Objective

This project demonstrates practical backend API automation using Python and Pytest.

It focuses on API validation, database verification, structured logging, request correlation, and simulated cloud log testing.