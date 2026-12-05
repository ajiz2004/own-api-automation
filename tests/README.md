# Sign Up API – Pytest Automation

## Overview
An API automation project built using Python, Pytest, and Requests to validate the Sign Up API.

The project focuses on automating positive and negative API test scenarios and verifying response status codes and response data.

## Tech Stack
- Python 3.11
- Pytest
- Requests

## Project Structure

```text
own_api_automation/
│
├── tests/
│   └── test_signup.py
│
├── conftest.py
│
└── requirements.txt
```

## Test Coverage

A total of 16 test scenarios are automated.

| Test Case | Scenario |
|---|---|
| TC_01 | Successful user registration |
| TC_02 | Duplicate email registration |
| TC_03 | Invalid email |
| TC_04 | Missing name |
| TC_05 | Missing email |
| TC_06 | Missing password |
| TC_07 | Empty name |
| TC_08 | Name below minimum length |
| TC_09 | Name above maximum length |
| TC_10 | Password below minimum length |
| TC_11 | Empty email |
| TC_12 | Empty password |
| TC_13 | Additional field validation |
| TC_14 | Password not exposed in response |
| TC_15 | Special characters in name |
| TC_16 | Wrong HTTP method |

## Setup Instructions

Clone the repository and navigate to the project directory.

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Tests

**Step 1:** Start the FastAPI application from the separate API development project:

```bash
python -m uvicorn main:app --reload
```

**Step 2:** Keep the API server running.

**Step 3:** Open a separate terminal in this automation project and execute:

```bash
python -m pytest tests/test_signup.py -v
```

## Test Results

All 16 automated test scenarios passed successfully during the initial execution.

## Key Concepts Practiced
- HTTP POST and GET requests
- Positive and negative test scenarios
- Status code validation
- Response body validation
- JSON request payloads
- Duplicate data validation
- API input validation
- Pytest assertions
- Pytest fixtures
- API automation using Requests

## Purpose
To develop practical API testing skills using Pytest and build a reusable foundation for future API automation projects.
