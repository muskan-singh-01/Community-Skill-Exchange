
import bcrypt
import re

from repositories.user_repository import UserRepository


class AuthService:

    def __init__(self):
        self.user_repo = UserRepository()

    def register_user(self, full_name, email, phone, password):

        # 1. Validate input
        full_name = full_name.strip()
        email = email.strip().lower()
        phone = phone.strip()

        if not full_name:
            raise ValueError("Name is required")

        if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
            raise ValueError("Invalid email address")

        if not phone.isdigit() or len(phone) != 10:
            raise ValueError("Phone must contain 10 digits")

        if len(password) < 6:
            raise ValueError("Password must be at least 6 characters")

        # 2. Check duplicate email
        existing_user = self.user_repo.get_user_by_email(email)

        if existing_user:
            raise ValueError("Email already registered")

        # 3. Hash password
        hashed_password = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        )

        # 4. Save user
        user_id = self.user_repo.create_user(
            full_name,
            email,
            phone,
            hashed_password.decode("utf-8")
        )

        return user_id

    def login_user(self, email, password):

        email = email.strip().lower()

        # 1. Find user
        user = self.user_repo.get_user_by_email(email)

        if not user:
            raise ValueError("User not found")

        # 2. Verify password
        stored_password = user[4]

        is_valid = bcrypt.checkpw(
            password.encode("utf-8"),
            stored_password.encode("utf-8")
        )

        if not is_valid:
            raise ValueError("Incorrect password")

        # 3. Return safe user details
        return {
            "user_id": user[0],
            "full_name": user[1],
            "email": user[2],
            "phone": user[3],
            "role": user[5]
        }
