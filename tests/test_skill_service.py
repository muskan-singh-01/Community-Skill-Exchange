
import pytest
from services.skill_service import SkillService


def test_get_all_skills():
    service = SkillService()

    skills = service.get_all_skills()

    assert isinstance(skills, list)
    assert len(skills) > 0


def test_get_skill_by_id():
    service = SkillService()

    skill = service.get_by_id(1)

    assert skill is not None


def test_get_all_active_offers():
    service = SkillService()

    offers = service.get_all_active_offers()

    assert isinstance(offers, list)


def test_skill_creation_validation():
    service = SkillService()

    invalid_offer = {
        "provider_id": 1,
        "skill_id": 1,
        "description": "   ",
        "experience_years": 2,
        "availability": "Evening"
    }

    with pytest.raises(ValueError):
        service.create(invalid_offer)
