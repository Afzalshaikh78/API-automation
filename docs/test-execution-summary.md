# API Test Execution Summary

**Project:** RESTful Booker API Test Automation  
**Environment:** Public RESTful Booker API  
**Automation:** Python, Requests, Pytest  
**Manual Testing:** Postman  
**CI/CD:** GitHub Actions

## 1. Testing Activities

| Testing Activity | Status |
|---|---|
| API health check | Executed |
| Booking CRUD testing | Executed |
| Authentication testing | Executed |
| Negative API testing | Executed |
| Parametrized testing | Implemented |
| JSON Schema validation | Passed |
| HTML reporting | Generated |
| GitHub Actions CI/CD | Successful after dependency correction |

## 2. Confirmed Execution Evidence

| Test Activity | Observed Result |
|---|---|
| Negative API automation | 8 tests passed |
| Booking lifecycle automation | Passed |
| JSON Schema validation | Passed |
| GitHub Actions workflow | Successful after adding `requirements.txt` |
| Invalid booking payload (TC_API_011) | HTTP 200; invalid data accepted |

## 3. Defect Observations

The API accepted a booking payload containing:

- Empty first and last names.
- Negative booking price.
- Checkout date earlier than check-in.
- Empty additional needs.

**Observed response:** HTTP 200.

This was recorded as a potential validation defect against the project's proposed validation expectations. The behavior should be confirmed against an established API requirement before classifying it as a confirmed defect.

## 4. Overall Execution Metrics

| Metric | Actual |
|---|---:|
| Total tests | 14 |
| Passed | 14 |
| Failed | 0 |
| Skipped | 0 |
| Errors | 0 |
| Duration | 1 second |

## 5. Conclusion

The project demonstrates manual and automated REST API testing using Postman, Python Requests and Pytest. It includes CRUD validation, authentication checks, negative testing, JSON Schema validation, HTML reporting and continuous integration using GitHub Actions.