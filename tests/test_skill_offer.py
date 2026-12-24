
from models.skill_offer import SkillOffer


def create_offer():
    return SkillOffer(
        1,
        1,
        1,
        "I can teach Python from basics",
        2,
        "Monday to Friday"
    )


def test_offer_creation():
    offer = create_offer()

    assert offer.offer_id == 1
    assert offer.description == "I can teach Python from basics"
    assert offer.status == "active"


def test_deactivate_offer():
    offer = create_offer()

    offer.deactivate_offer()

    assert offer.status == "inactive"


def test_activate_offer():
    offer = create_offer()

    offer.deactivate_offer()
    offer.activate_offer()

    assert offer.status == "active"
