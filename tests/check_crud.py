
from repositories.user_repository import UserRepository

repo = UserRepository()

# STEP 1: READ ALL USERS
print("ALL USERS:")

users = repo.get_all_users()

if users:
    for user in users:
        print(user)
else:
    print("No users found.")

# STEP 2: READ ONE USER
print("\nSINGLE USER:")

user = repo.get_user_by_id(1)

if user:
    print(user)
else:
    print("User not found.")

# STEP 3: VERIFY PHONE WITHOUT UPDATING
print("\nPHONE UPDATE TEST SKIPPED:")
print("Database update skipped to protect existing user data.")
