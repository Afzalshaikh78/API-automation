# RESTful Booker API Test Automation Framework

A Python-based API testing project demonstrating manual API testing, automated functional testing, negative testing, response schema validation, and CI/CD integration.

## Project Overview

This project tests the [Restful Booker API](https://restful-booker.herokuapp.com/apidoc/index.html), a public REST API used for practicing API testing.

The project combines Postman and Python-based automation to validate API functionality, authentication, CRUD operations, response structures, and error handling.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Automation programming |
| Requests | HTTP API requests |
| Pytest | Test execution and assertions |
| Postman | Manual API testing and collection automation |
| JSON Schema | Response structure validation |
| Pytest HTML | Test execution reports |
| Git & GitHub | Version control |
| GitHub Actions | CI/CD automation |

## Features

- Manual API testing using Postman.
- GET, POST, PUT, PATCH and DELETE operations.
- Booking creation and retrieval.
- Authentication and token-based authorization checks.
- Positive and negative test scenarios.
- Parametrized data-driven testing with Pytest.
- JSON Schema response validation.
- Reusable API client and Pytest fixtures.
- HTML test execution reports.
- Automated CI execution using GitHub Actions.

## Project Structure

```text
API-automation/
│
├── .github/
│   └── workflows/
│       └── api-tests.yml
│
├── config/
│   └── config.py
│
├── tests/
│   ├── schemas/
│   │   └── booking_schema.py
│   ├── test_booking.py
│   ├── test_schema.py
│   └── test_negative_booking.py
│
├── reports/
├── api_client.py
├── conftest.py
├── requirements.txt
├── pytest.ini
├── .gitignore
└── README.md
```

*Adjust filenames in this tree if your actual repository differs.*

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/Afzalshaikh78/API-automation.git
cd API-automation
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the automated tests

```bash
pytest -v
```

### 5. Generate an HTML report

```bash
mkdir reports
pytest -v --html=reports/report.html --self-contained-html
```

Open `reports/report.html` in a browser.

## CI/CD Integration

GitHub Actions automatically executes the test suite when code is pushed to the main branch or a pull request targets main.

The workflow:
1. Checks out the repository.
2. Sets up Python.
3. Installs project dependencies.
4. Executes Pytest.
5. Generates an HTML report.
6. Uploads the report as a workflow artifact.

## Testing Scope

| Module | Testing coverage |
|---|---|
| Health Check | API availability |
| Booking | Create and retrieve bookings |
| Booking Updates | PUT and PATCH |
| Booking Deletion | DELETE and deletion verification |
| Authentication | Valid, missing and invalid tokens |
| Negative Testing | Empty fields, invalid dates, negative prices and invalid payloads |
| Schema Validation | Response fields and data types |

## Test Results

Test execution reports are generated locally and uploaded as artifacts through GitHub Actions.

See the repository's **Actions** tab for workflow execution history and downloadable reports.

## Important Notes

- Restful Booker is a public practice API, not a production application.
- Its demo implementation may accept invalid booking payloads.
- Negative test observations are documented as potential validation gaps against the test expectations, not confirmed production defects.
- Public API availability and response times may affect test execution.

## Author

Afzal Shaikh

API Testing | Python | Pytest | Postman | Requests | GitHub Actions