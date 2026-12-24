
import pytest
from models.review import Review


def create_review():
    return Review(
        1,
        1,
        2,
        1,
        5,
        "Teaching was excellent!"
    )


def test_review_creation():
    review = create_review()

    assert review.rating == 5
    assert review.comment == "Teaching was excellent!"


def test_valid_rating():
    review = create_review()

    assert review.validate_rating() is True


def test_invalid_rating():
    review = create_review()
    review.rating = 6

    assert review.validate_rating() is False


def test_update_comment():
    review = create_review()

    review.update_comment("Very helpful Python session!")

    assert review.comment == "Very helpful Python session!"
