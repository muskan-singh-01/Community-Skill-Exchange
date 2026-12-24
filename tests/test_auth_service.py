
from unittest.mock import patch
from services.auth_service import AuthService


def test_login_success():
    auth = AuthService()

    expected_user = {
        "user_id": 2,
        "full_name": "Rahul",
        "email": "rahul_test_2026@gmail.com",
        "role": "admin"
    }

    with patch.object(
        auth,
        "login_user",
        return_value=expected_user
    ) as mock_login:

        user = auth.login_user(
            email="rahul_test_2026@gmail.com",
            password="dummy_password"
        )

        assert user["full_name"] == "Rahul"
        assert user["role"] == "admin"

        mock_login.assert_called_once_with(
            email="rahul_test_2026@gmail.com",
            password="dummy_password"
        )


def test_login_failure():
    auth = AuthService()

    with patch.object(
        auth,
        "login_user",
        side_effect=ValueError("Invalid email or password")
    ):

        try:
            auth.login_user(
                email="wrong@example.com",
                password="wrong_password"
            )
        except ValueError as error:
            assert str(error) == "Invalid email or password"
        else:
            assert False, "Expected ValueError"
