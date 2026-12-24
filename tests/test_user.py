
import pytest
from models.user import User


def test_user_creation():
    user = User(
        1,
        "Muskan",
        "muskan@example.com",
        "9876543210"
    )

    assert user.full_name == "Muskan"
    assert user.email == "muskan@example.com"
    assert user.phone == "9876543210"
    assert user.role == "resident"


def test_invalid_phone_update():
    user = User(
        1,
        "Muskan",
        "muskan@example.com",
        "9876543210"
    )

    with pytest.raises(ValueError, match="Phone must contain 10 digits"):
        user.phone = "12345"


def test_phone_remains_unchanged_after_invalid_update():
    user = User(
        1,
        "Muskan",
        "muskan@example.com",
        "9876543210"
    )

    with pytest.raises(ValueError):
        user.phone = "12345"

    assert user.phone == "9876543210"
