
from repositories.skill_offer_repository import SkillOfferRepository


def test_get_all_active_offers():
    repo = SkillOfferRepository()

    offers = repo.get_all_active_offers()

    assert isinstance(offers, list)

    for offer in offers:
        assert offer is not None


def test_get_offers_by_provider():
    repo = SkillOfferRepository()

    provider_offers = repo.get_offers_by_provider(1)

    assert isinstance(provider_offers, list)

    for offer in provider_offers:
        assert offer is not None
