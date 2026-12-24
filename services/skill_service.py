
from services.base_service import BaseService

from repositories.skill_repository import SkillRepository
from repositories.skill_offer_repository import SkillOfferRepository
from repositories.skill_request_repository import SkillRequestRepository


class SkillService(BaseService):

    def __init__(self):
        self.skill_repo = SkillRepository()
        self.offer_repo = SkillOfferRepository()
        self.request_repo = SkillRequestRepository()

    # CREATE SKILL OFFER
    def create(self, data):

        description = data.get("description", "").strip()

        if not description:
            raise ValueError("Description is required")

        experience = data.get("experience_years", 0)

        if experience < 0:
            raise ValueError("Experience cannot be negative")

        return self.offer_repo.create_offer(
            data["provider_id"],
            data["skill_id"],
            description,
            experience,
            data.get("availability", "")
        )

    # GET SKILL BY ID
    def get_by_id(self, record_id):
        return self.skill_repo.get_skill_by_id(record_id)

    # GET ALL SKILLS
    def get_all_skills(self):
        return self.skill_repo.get_all_skills()

    # GET ALL ACTIVE OFFERS
    def get_all_active_offers(self):
        return self.offer_repo.get_all_active_offers()

    # CREATE SKILL REQUEST
    def create_request(self, data):

        description = data.get("description", "").strip()
        preferred_time = data.get("preferred_time", "").strip()

        if not description:
            raise ValueError("Description is required")

        if not preferred_time:
            raise ValueError("Preferred time is required")

        return self.request_repo.create_request(
            data["requester_id"],
            data["skill_id"],
            description,
            preferred_time
        )

    # GET ALL REQUESTS
    def get_all_requests(self):
        return self.request_repo.get_all_requests()

    # GET REQUESTS BY USER
    def get_requests_by_user(self, requester_id):

        if type(requester_id) is not int or requester_id <= 0:
            raise ValueError("Invalid user ID")

        return self.request_repo.get_requests_by_user(requester_id)

    # GET REQUESTS FOR TEACHER
    def get_matching_requests_for_provider(self, provider_id):

        if type(provider_id) is not int or provider_id <= 0:
            raise ValueError("Invalid provider ID")

        return self.request_repo.get_matching_requests_for_provider(
            provider_id
        )

    # ACCEPT OR REJECT REQUEST
    def update_request_status(self, request_id, provider_id, status):

        if type(request_id) is not int or request_id <= 0:
            raise ValueError("Invalid request ID")

        if type(provider_id) is not int or provider_id <= 0:
            raise ValueError("Invalid provider ID")

        if status not in ["accepted", "rejected"]:
            raise ValueError("Invalid request status")

        updated_rows = self.request_repo.update_request_status(
            request_id,
            provider_id,
            status
        )

        if updated_rows == 0:
            raise ValueError(
                "Request not found, already processed, or you are not an eligible teacher."
            )

        return True
