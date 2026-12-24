
from config.db import get_connection


class ReviewRepository:

    def get_booking_details(self, booking_id):
        connection = get_connection()
        cursor = connection.cursor()

        try:
            query = """
                SELECT
                    b.booking_id,
                    sr.requester_id,
                    so.provider_id,
                    b.status
                FROM bookings b
                JOIN skill_requests sr
                    ON b.request_id = sr.request_id
                JOIN skill_offers so
                    ON b.offer_id = so.offer_id
                WHERE b.booking_id = %s
            """

            cursor.execute(query, (booking_id,))
            return cursor.fetchone()

        finally:
            cursor.close()
            connection.close()

    def create_review(self, booking_id, reviewer_id, reviewee_id,
                      rating, comment):
        connection = get_connection()
        cursor = connection.cursor()

        try:
            query = """
                INSERT INTO reviews
                (booking_id, reviewer_id, reviewee_id, rating, comment)
                VALUES (%s, %s, %s, %s, %s)
            """

            cursor.execute(
                query,
                (booking_id, reviewer_id, reviewee_id, rating, comment)
            )

            connection.commit()
            return cursor.lastrowid

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()

    def get_review_by_booking_and_reviewer(self, booking_id, reviewer_id):
        connection = get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                SELECT review_id
                FROM reviews
                WHERE booking_id = %s AND reviewer_id = %s
                """,
                (booking_id, reviewer_id)
            )

            return cursor.fetchone()

        finally:
            cursor.close()
            connection.close()

    # Reviews given by the logged-in user
    def get_reviews_given_by_user(self, user_id):
        connection = get_connection()
        cursor = connection.cursor()

        try:
            query = """
                SELECT
                    r.review_id,
                    r.booking_id,
                    reviewer.full_name AS reviewer_name,
                    reviewee.full_name AS reviewee_name,
                    r.rating,
                    r.comment
                FROM reviews r
                JOIN users reviewer
                    ON r.reviewer_id = reviewer.user_id
                JOIN users reviewee
                    ON r.reviewee_id = reviewee.user_id
                WHERE r.reviewer_id = %s
                ORDER BY r.review_id DESC
            """

            cursor.execute(query, (user_id,))
            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    # Reviews received by the logged-in user
    def get_reviews_received_by_user(self, user_id):
        connection = get_connection()
        cursor = connection.cursor()

        try:
            query = """
                SELECT
                    r.review_id,
                    r.booking_id,
                    reviewer.full_name AS reviewer_name,
                    reviewee.full_name AS reviewee_name,
                    r.rating,
                    r.comment
                FROM reviews r
                JOIN users reviewer
                    ON r.reviewer_id = reviewer.user_id
                JOIN users reviewee
                    ON r.reviewee_id = reviewee.user_id
                WHERE r.reviewee_id = %s
                ORDER BY r.review_id DESC
            """

            cursor.execute(query, (user_id,))
            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    # Average rating is calculated from received reviews
    def get_average_rating(self, user_id):
        connection = get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                SELECT AVG(rating), COUNT(*)
                FROM reviews
                WHERE reviewee_id = %s
                """,
                (user_id,)
            )

            return cursor.fetchone()

        finally:
            cursor.close()
            connection.close()
