
class User:

    def __init__(
        self, user_id, full_name, email, phone,
        role="resident"
    ):

        if not isinstance(full_name, str):
            raise TypeError("Name must be a string")

        if not full_name.strip():
            raise ValueError("Name cannot be empty")

        if not isinstance(email, str):
            raise TypeError("Email must be a string")

        if "@" not in email:
            raise ValueError("Invalid email")

        self.user_id = user_id
        self.full_name = full_name
        self.email = email
        self.phone = phone
        self.role = role

    @property
    def phone(self):
        return self._phone

    @phone.setter
    def phone(self, value):

        if not isinstance(value, str):
            raise TypeError("Phone must be a string")

        if len(value) != 10 or not value.isdigit():
            raise ValueError("Phone must contain 10 digits")

        self._phone = value

    def display_info(self):
        print("Name:", self.full_name)
        print("Email:", self.email)
        print("Phone:", self.phone)
        print("Role:", self.role)
