
from repositories.skill_request_repository import SkillRequestRepository

repo = SkillRequestRepository()

# STEP 1: Display all existing requests
print("ALL SKILL REQUESTS:")

requests = repo.get_all_requests()

if requests:
    for request in requests:
        print(request)
else:
    print("No requests found.")

# STEP 2: Display requests by Muskan
print("\nREQUESTS BY MUSKAN:")

user_requests = repo.get_requests_by_user(1)

if user_requests:
    for request in user_requests:
        print(request)
else:
    print("No requests found for Muskan.")
