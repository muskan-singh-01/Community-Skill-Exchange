
from models.user import User
from models.skill import Skill
from models.skill_offer import SkillOffer
from models.skill_request import SkillRequest
from models.booking import Booking
from models.review import Review


def test_complete_skill_exchange_workflow():

    # STEP 1: Create Users
    muskan = User(
        1,
        "Muskan",
        "muskan@gmail.com",
        "9876543210"
    )

    rahul = User(
        2,
        "Rahul",
        "rahul@gmail.com",
        "9876543211"
    )

    assert muskan.user_id == 1
    assert rahul.user_id == 2

    # STEP 2: Create Skill
    python_skill = Skill(
        101,
        "Python",
        "Programming",
        "Learn Python from basics"
    )

    assert python_skill.skill_name == "Python"

    # STEP 3: Create Skill Offer
    offer = SkillOffer(
        201,
        muskan.user_id,
        python_skill.skill_id,
        "I can teach Python",
        2,
        "Evening"
    )

    assert offer.status == "active"

    # STEP 4: Create Skill Request
    request = SkillRequest(
        301,
        rahul.user_id,
        python_skill.skill_id,
        "I want to learn Python",
        "Evening"
    )

    assert request.status == "pending"

    # STEP 5: Accept Request
    request.accept_request()

    assert request.status == "accepted"

    # STEP 6: Create Booking
    booking = Booking(
        401,
        request.request_id,
        offer.offer_id,
        "2026-12-20",
        "17:00",
        "18:00"
    )

    # STEP 7: Validate Booking
    assert booking.validate_time() is True

    # STEP 8: Complete Session
    booking.complete_booking()

    assert booking.status == "completed"

    # STEP 9: Create Review
    review = Review(
        501,
        booking.booking_id,
        rahul.user_id,
        muskan.user_id,
        5,
        "Excellent Python teaching!"
    )

    # STEP 10: Validate Review
    assert review.validate_rating() is True
    assert review.rating == 5
