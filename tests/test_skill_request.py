
from models.skill_request import SkillRequest


def create_request():
    return SkillRequest(
        1,
        1,
        2,
        "I want to learn Excel from basics",
        "Morning"
    )


def test_initial_request():
    request = create_request()

    assert request.status == "pending"


def test_accept_request():
    request = create_request()

    request.accept_request()

    assert request.status == "accepted"


def test_reject_accepted_request():
    request = create_request()

    request.accept_request()
    request.reject_request()

    # Accepted request should not become rejected
    assert request.status == "accepted"


def test_cancel_request():
    request = create_request()

    request.cancel_request()

    assert request.status == "cancelled"
