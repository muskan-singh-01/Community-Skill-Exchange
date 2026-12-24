
class Review:

    def __init__(
        self,
        review_id,
        booking_id,
        reviewer_id,
        reviewee_id,
        rating,
        comment
    ):

        if not isinstance(rating, int):
            raise TypeError("Rating must be an integer")

        if not 1 <= rating <= 5:
            raise ValueError("Rating must be between 1 and 5")

        if not comment.strip():
            raise ValueError("Comment cannot be empty")

        self.review_id = review_id
        self.booking_id = booking_id
        self.reviewer_id = reviewer_id
        self.reviewee_id = reviewee_id
        self.rating = rating
        self.comment = comment

    def validate_rating(self):
        return 1 <= self.rating <= 5

    def display_review(self):
        print("Review ID:", self.review_id)
        print("Booking ID:", self.booking_id)
        print("Reviewer ID:", self.reviewer_id)
        print("Reviewee ID:", self.reviewee_id)
        print("Rating:", self.rating, "/ 5")
        print("Comment:", self.comment)

    def update_comment(self, new_comment):
        if not new_comment.strip():
            raise ValueError("Comment cannot be empty")

        self.comment = new_comment
        print("Review updated successfully!")
