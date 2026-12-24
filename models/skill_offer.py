
class SkillOffer:

    def __init__(
        self, offer_id, provider_id, skill_id,
        description, experience_years,
        availability, status="active"
    ):

        if not isinstance(experience_years, int):
            raise TypeError("Experience must be an integer")

        if experience_years < 0:
            raise ValueError("Experience cannot be negative")

        if not isinstance(description, str) or not description.strip():
            raise ValueError("Description cannot be empty")

        if not isinstance(availability, str) or not availability.strip():
            raise ValueError("Availability cannot be empty")

        self.offer_id = offer_id
        self.provider_id = provider_id
        self.skill_id = skill_id
        self.description = description
        self.experience_years = experience_years
        self.availability = availability
        self.status = status

    def display_offer(self):

        print("Offer ID:", self.offer_id)
        print("Provider ID:", self.provider_id)
        print("Skill ID:", self.skill_id)
        print("Description:", self.description)
        print("Experience:", self.experience_years, "years")
        print("Availability:", self.availability)
        print("Status:", self.status)

    def deactivate_offer(self):

        self.status = "inactive"
        print("Offer deactivated successfully!")

    def activate_offer(self):

        self.status = "active"
        print("Offer activated successfully!")
