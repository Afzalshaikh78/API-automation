import pytest






import pytest


@pytest.mark.parametrize(
    "firstname, lastname, totalprice",
    [
        ("Afzal", "Shaikh", 1500),
        ("Rahul", "Sharma", 2000),
        ("John", "Smith", 3000),
        ("David", "Wilson", 500),
    ]
)
def test_create_booking_multiple_data(
    api_client, firstname, lastname, totalprice
):
    payload = {
        "firstname": firstname,
        "lastname": lastname,
        "totalprice": totalprice,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-10",
            "checkout": "2026-12-15"
        },
        "additionalneeds": "Breakfast"
    }

    response = api_client.post("/booking", payload)

    assert response.status_code == 200

    data = response.json()

    assert data["booking"]["firstname"] == firstname
    assert data["booking"]["lastname"] == lastname
    assert data["booking"]["totalprice"] == totalprice
    assert data["bookingid"] > 0












def test_booking_lifecycle(api_client):

    # 1. CREATE BOOKING
    booking = {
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

    create_response = api_client.post("/booking", booking)

    assert create_response.status_code == 200

    booking_id = create_response.json()["bookingid"]

    assert booking_id > 0




    # 2. RETRIEVE BOOKING
    get_response = api_client.get(f"/booking/{booking_id}")

    assert get_response.status_code == 200
    assert get_response.json()["firstname"] == "Afzal"

    # 3. GENERATE AUTH TOKEN
    auth_response = api_client.create_token(
        "admin",
        "password123"
    )

    assert auth_response.status_code == 200

    token = auth_response.json()["token"]

    headers = {
        "Cookie": f"token={token}",
        "Content-Type": "application/json"
    }

    # 4. COMPLETE UPDATE
    updated_booking = {
        "firstname": "Afzal Updated",
        "lastname": "Shaikh",
        "totalprice": 2000,
        "depositpaid": False,
        "bookingdates": {
            "checkin": "2026-12-10",
            "checkout": "2026-12-15"
        },
        "additionalneeds": "Lunch"
    }

    put_response = api_client.put(
        f"/booking/{booking_id}",
        updated_booking,
        headers
    )

    assert put_response.status_code == 200
    assert put_response.json()["firstname"] == "Afzal Updated"

    # 5. PARTIAL UPDATE
    patch_response = api_client.patch(
        f"/booking/{booking_id}",
        {"totalprice": 2500},
        headers
    )

    assert patch_response.status_code == 200
    assert patch_response.json()["totalprice"] == 2500

    # 6. DELETE BOOKING
    delete_response = api_client.delete(
        f"/booking/{booking_id}",
        headers
    )

    assert delete_response.status_code == 201

    # 7. VERIFY DELETION
    verify_response = api_client.get(f"/booking/{booking_id}")

    assert verify_response.status_code == 404
