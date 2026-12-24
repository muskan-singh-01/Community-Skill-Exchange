
from models.admin import Admin


def test_admin_creation():
    admin = Admin(
        1,
        "Muskan",
        "muskan@gmail.com",
        "9876543210"
    )

    assert admin.full_name == "Muskan"
    assert admin.email == "muskan@gmail.com"
    assert admin.role == "admin"


def test_admin_methods(capsys):
    admin = Admin(
        1,
        "Muskan",
        "muskan@gmail.com",
        "9876543210"
    )

    admin.display_info()
    admin.manage_users()

    captured = capsys.readouterr()

    assert "Muskan" in captured.out
    assert "admin" in captured.out.lower()
    assert len(captured.out) > 0
