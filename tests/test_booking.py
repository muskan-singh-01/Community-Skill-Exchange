
from models.booking import Booking


def create_booking():
    return Booking(
        1,
        1,
        1,
        "2026-12-20",
        "10:00",
        "11:00"
    )


def test_booking_creation():
    booking = create_booking()

    assert booking.booking_id == 1
    assert booking.status == "scheduled"


def test_validate_booking_time():
    booking = create_booking()

    assert booking.validate_time() is True


def test_complete_booking():
    booking = create_booking()

    booking.complete_booking()

    assert booking.status == "completed"
