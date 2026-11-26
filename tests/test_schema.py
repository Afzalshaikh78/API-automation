
from jsonschema import validate, ValidationError
from tests.schemas.booking_schema import BOOKING_SCHEMA


def test_booking_response_schema(api_client):

    response = api_client.post(
        "/booking",
        {
            "firstname": "Afzal",
            "lastname": "Shaikh",
            "totalprice": 1500,
            "depositpaid": True,
            "bookingdates": {
                "checkin": "2026-12-10",
                "checkout": "2026-12-15"
            },
            "additionalneeds": "Breakfast"
        }
    )

    assert response.status_code == 200

    booking_data = response.json()["booking"]

    validate(
        instance=booking_data,
        schema=BOOKING_SCHEMA
    )
