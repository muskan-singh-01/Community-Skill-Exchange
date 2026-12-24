
class Skill:

    def __init__(self, skill_id, skill_name, category, description):
        self.skill_id = skill_id
        self.skill_name = skill_name
        self.category = category
        self.description = description

    def display_skill(self):
        print("Skill ID:", self.skill_id)
        print("Skill Name:", self.skill_name)
        print("Category:", self.category)
        print("Description:", self.description)

    def update_description(self, new_description):
        self.description = new_description
        print("Skill description updated successfully!")
