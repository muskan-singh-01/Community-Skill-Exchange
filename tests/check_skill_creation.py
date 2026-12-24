
from services.skill_service import SkillService

service = SkillService()

print("SKILL CREATION TEST")

# Display existing active offers
print("\nALL ACTIVE OFFERS:")

offers = service.get_all_active_offers()

if offers:
    for offer in offers:
        print(offer)
else:
    print("No active offers found.")

print("\nCREATE OPERATION:")
print("Skipped to avoid inserting duplicate skill offers.")

print("\nSKILL SERVICE TEST COMPLETED!")
