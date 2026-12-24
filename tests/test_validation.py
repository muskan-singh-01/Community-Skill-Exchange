
import pytest
from models.user import User


def test_empty_name_validation():
    with pytest.raises(ValueError, match="Name cannot be empty"):
        User(
            1,
            "",
            "muskan@gmail.com",
            "9876543210"
        )


def test_non_string_name_validation():
    with pytest.raises(TypeError, match="Name must be a string"):
        User(
            1,
            123,
            "muskan@gmail.com",
            "9876543210"
        )


def test_invalid_email_validation():
    with pytest.raises(ValueError, match="Invalid email"):
        User(
            1,
            "Muskan",
            "invalid-email",
            "9876543210"
        )
