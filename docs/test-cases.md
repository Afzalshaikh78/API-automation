# API Test Cases

**Project:** RESTful Booker API Test Automation  
**Base URL:** https://restful-booker.herokuapp.com

## 1. Health Check and Retrieval

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| API_TC_001 | Verify API health | HTTP 201 |
| API_TC_002 | Retrieve all bookings | HTTP 200 |
| API_TC_003 | Retrieve nonexistent booking | HTTP 404 |
| API_TC_004 | Access invalid endpoint | HTTP 404 |

## 2. Booking CRUD Operations

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| API_TC_005 | Create a booking | HTTP 200 and booking ID |
| API_TC_006 | Retrieve created booking | HTTP 200 and correct details |
| API_TC_007 | Update complete booking using PUT | HTTP 200 |
| API_TC_008 | Partially update booking using PATCH | HTTP 200 |
| API_TC_009 | Delete existing booking | HTTP 201 |
| API_TC_010 | Retrieve deleted booking | HTTP 404 |

## 3. Authentication Testing

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| API_TC_011 | Authenticate with valid credentials | HTTP 200 and token |
| API_TC_012 | Update booking without token | HTTP 403 |
| API_TC_013 | Update booking with invalid token | HTTP 403 |
| API_TC_014 | Authenticate with incorrect credentials | Authentication rejected |

## 4. Negative and Boundary Testing

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| API_TC_015 | Empty first name | Validation rejection |
| API_TC_016 | Empty last name | Validation rejection |
| API_TC_017 | Negative booking price | Validation rejection |
| API_TC_018 | Invalid date format | Validation rejection |
| API_TC_019 | Checkout before check-in | Validation rejection |
| API_TC_020 | Missing required fields | Validation rejection |
| API_TC_021 | Incorrect data types | Validation rejection |
| API_TC_022 | Zero booking price | Behavior evaluated against requirements |

## 5. Automated Response Validation

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| API_TC_023 | Validate booking response JSON structure | Schema validation passes |
| API_TC_024 | Validate required response fields | All required fields exist |
| API_TC_025 | Validate response data types | Data types match schema |
| API_TC_026 | Create bookings using multiple datasets | Each valid dataset passes |

## Execution Notes

- Record actual HTTP status codes and response behavior for every executed test.
- Mark tests as PASS only when actual results match expected results.
- Mark unexpected API acceptance as FAIL against the defined validation requirement.
- Mark unexecuted tests as NOT EXECUTED.
- Keep potential defects separate from confirmed requirement violations.