from models.user import User


class Admin(User):

    def __init__(self, user_id, full_name, email, phone):
        super().__init__(
            user_id,
            full_name,
            email,
            phone,
            role="admin"
        )

    def manage_users(self):
        print("Admin can manage all users.")

    def display_info(self):
        print("----- ADMIN DETAILS -----")
        super().display_info()