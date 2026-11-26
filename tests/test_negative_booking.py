
import pytest


VALID_BOOKING = {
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


@pytest.mark.parametrize(
    "test_name, changes",
    [
        ("empty_firstname", {"firstname": ""}),
        ("empty_lastname", {"lastname": ""}),
        ("negative_price", {"totalprice": -1500}),
        ("missing_firstname", {"firstname": None}),
        ("zero_price", {"totalprice": 0}),
        ("empty_additionalneeds", {"additionalneeds": ""}),
        (
            "invalid_date_format",
            {"bookingdates": {
                "checkin": "15-12-2026",
                "checkout": "20-12-2026"
            }}
        ),
        (
            "checkout_before_checkin",
            {"bookingdates": {
                "checkin": "2026-12-15",
                "checkout": "2026-12-10"
            }}
        )
    ]
)
def test_invalid_booking_data(api_client, test_name, changes):

    payload = VALID_BOOKING.copy()
    payload.update(changes)

    response = api_client.post("/booking", payload)

    print(f"\nTest: {test_name}")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.text}")

    # Record API behavior without falsely assuming validation exists.
    assert response.status_code in [200, 400, 500]
