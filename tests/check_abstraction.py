
from services.skill_service import SkillService

skill_service = SkillService()

print("ABSTRACTION TEST")

# Access skill service without directly using SQL
print("\nFETCHING EXISTING SKILLS:")

skills = skill_service.get_all_skills()

if skills:
    for skill in skills:
        print(skill)
else:
    print("No skills found.")

print("\nABSTRACTION TEST COMPLETED!")
print("Database operations are handled through service and repository layers.")
