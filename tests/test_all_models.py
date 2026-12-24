
from models.user import User
from models.skill import Skill
from models.skill_offer import SkillOffer
from models.skill_request import SkillRequest
from models.booking import Booking
from models.review import Review


def test_user():
    user = User(
        1,
        "Muskan",
        "muskan@gmail.com",
        "9876543210"
    )

    assert user.full_name == "Muskan"


def test_skill():
    skill = Skill(
        101,
        "Python",
        "Programming",
        "Python basics"
    )

    assert skill.skill_name == "Python"


def test_skill_offer():
    offer = SkillOffer(
        201, 1, 101,
        "Teaching Python",
        2,
        "Evening"
    )

    assert offer.status == "active"


def test_skill_request():
    request = SkillRequest(
        301, 2, 101,
        "Want to learn Python",
        "Evening"
    )

    request.accept_request()

    assert request.status == "accepted"


def test_booking():
    booking = Booking(
        401, 301, 201,
        "2026-12-20",
        "17:00",
        "18:00"
    )

    assert booking.validate_time() is True


def test_review():
    review = Review(
        501, 401, 2, 1,
        5,
        "Excellent teaching"
    )

    assert review.validate_rating() is True
