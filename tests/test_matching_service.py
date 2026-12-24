
from services.matching_service import MatchingService


def test_find_matching_offers():
    service = MatchingService()

    offers = service.find_matching_offers(1)

    assert isinstance(offers, list)

    for offer in offers:
        assert offer is not None
