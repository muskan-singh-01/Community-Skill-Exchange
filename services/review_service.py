
from repositories.review_repository import ReviewRepository


class ReviewService:

    def __init__(self):
        self.review_repo = ReviewRepository()

    def submit_review(self, booking_id, reviewer_id, rating, comment=""):

        # Validate booking ID
        if (
            not isinstance(booking_id, int)
            or isinstance(booking_id, bool)
            or booking_id <= 0
        ):
            raise ValueError("Invalid booking ID.")

        # Validate reviewer ID
        if (
            not isinstance(reviewer_id, int)
            or isinstance(reviewer_id, bool)
            or reviewer_id <= 0
        ):
            raise ValueError("Invalid reviewer ID.")

        # Validate rating
        if (
            not isinstance(rating, int)
            or isinstance(rating, bool)
            or rating < 1
            or rating > 5
        ):
            raise ValueError("Rating must be between 1 and 5.")

        # Validate comment
        if comment is None:
            comment = ""

        if not isinstance(comment, str):
            raise ValueError("Comment must be text.")

        # Get booking details
        booking = self.review_repo.get_booking_details(booking_id)

        if not booking:
            raise ValueError("Booking not found.")

        booking_id, learner_id, teacher_id, status = booking

        # Only completed bookings can be reviewed
        if status.lower() != "completed":
            raise ValueError("Only completed bookings can be reviewed.")

        # Identify reviewee
        if reviewer_id == learner_id:
            reviewee_id = teacher_id

        elif reviewer_id == teacher_id:
            reviewee_id = learner_id

        else:
            raise ValueError(
                "You are not a participant of this booking."
            )

        # Check duplicate review
        existing_review = (
            self.review_repo.get_review_by_booking_and_reviewer(
                booking_id,
                reviewer_id
            )
        )

        if existing_review:
            raise ValueError(
                "You have already reviewed this booking."
            )

        return self.review_repo.create_review(
            booking_id,
            reviewer_id,
            reviewee_id,
            rating,
            comment.strip()
        )

    def get_reviews_given_by_user(self, user_id):
        return self.review_repo.get_reviews_given_by_user(user_id)

    def get_reviews_received_by_user(self, user_id):
        return self.review_repo.get_reviews_received_by_user(user_id)

    def get_average_rating(self, user_id):
        return self.review_repo.get_average_rating(user_id)
