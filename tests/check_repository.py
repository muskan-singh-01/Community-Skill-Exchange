
from repositories.user_repository import UserRepository

repo = UserRepository()

print("CHECKING USER REPOSITORY:")

user = repo.get_user_by_id(1)

if user:
    print("User found!")
    print("User Details:", user)
    print("Repository read operation working.")
else:
    print("User not found!")

print("\nUPDATE OPERATION:")
print("Skipped to protect existing database records.")
