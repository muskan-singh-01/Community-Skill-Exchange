
from repositories.user_repository import UserRepository


class AdminService:

    def __init__(self):
        self.user_repo = UserRepository()

    def update_user_role(self, admin_id, user_id, new_role):

        # 1. Validate admin ID
        if not isinstance(admin_id, int) or admin_id <= 0:
            raise ValueError("Invalid admin ID")

        # 2. Validate target user ID
        if not isinstance(user_id, int) or user_id <= 0:
            raise ValueError("Invalid user ID")

        # 3. Validate role
        new_role = str(new_role).strip().lower()

        if new_role not in ["admin", "resident"]:
            raise ValueError("Invalid role")

        # 4. Check whether logged-in user is an admin
        admin = self.user_repo.get_user_by_id(admin_id)

        if not admin:
            raise ValueError("Admin account not found")

        if str(admin[4]).lower() != "admin":
            raise PermissionError("Only admins can change user roles")

        # 5. Prevent changing own role
        if admin_id == user_id:
            raise ValueError("You cannot change your own role")

        # 6. Check target user
        target_user = self.user_repo.get_user_by_id(user_id)

        if not target_user:
            raise ValueError("Target user not found")

        # 7. Check existing role
        if str(target_user[4]).lower() == new_role:
            raise ValueError(f"User already has {new_role} role")

        # 8. Update role
        result = self.user_repo.update_user_role(
            user_id,
            new_role
        )

        if result == 0:
            raise ValueError("Role update failed")

        return True
