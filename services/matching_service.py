
from repositories.skill_offer_repository import SkillOfferRepository


class MatchingService:

    def __init__(self):
        self.offer_repo = SkillOfferRepository()

    def find_matching_offers(self, skill_id):

        if not isinstance(skill_id, int) or skill_id <= 0:
            raise ValueError("Invalid skill ID")

        offers = self.offer_repo.get_offers_by_skill(skill_id)

        return offers
