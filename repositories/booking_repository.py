
from config.db import get_connection


class BookingRepository:

    def create_booking(self, request_id, offer_id, session_date, start_time, end_time):
        connection = get_connection()
        cursor = connection.cursor()
        try:
            query = """
                INSERT INTO bookings
                (request_id, offer_id, session_date, start_time, end_time)
                VALUES (%s, %s, %s, %s, %s)
            """
            cursor.execute(
                query,
                (request_id, offer_id, session_date, start_time, end_time)
            )
            connection.commit()
            return cursor.lastrowid
        except Exception:
            connection.rollback()
            raise
        finally:
            cursor.close()
            connection.close()

    def get_all_bookings(self):
        connection = get_connection()
        cursor = connection.cursor()
        try:
            query = """
                SELECT
                    b.booking_id,
                    learner.full_name AS learner_name,
                    provider.full_name AS provider_name,
                    s.skill_name,
                    b.session_date,
                    b.start_time,
                    b.end_time,
                    b.status
                FROM bookings b
                JOIN skill_requests sr ON b.request_id = sr.request_id
                JOIN users learner ON sr.requester_id = learner.user_id
                JOIN skill_offers so ON b.offer_id = so.offer_id
                JOIN users provider ON so.provider_id = provider.user_id
                JOIN skills s ON so.skill_id = s.skill_id
                ORDER BY b.booking_id DESC
            """
            cursor.execute(query)
            return cursor.fetchall()
        finally:
            cursor.close()
            connection.close()

    def get_request_details(self, request_id):
        connection = get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(
                """
                SELECT requester_id, skill_id, status
                FROM skill_requests
                WHERE request_id = %s
                """,
                (request_id,)
            )
            return cursor.fetchone()
        finally:
            cursor.close()
            connection.close()

    def get_offer_details(self, offer_id):
        connection = get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(
                """
                SELECT provider_id, skill_id, status
                FROM skill_offers
                WHERE offer_id = %s
                """,
                (offer_id,)
            )
            return cursor.fetchone()
        finally:
            cursor.close()
            connection.close()

    def get_active_offers_for_skill(self, skill_id, exclude_provider_id):
        connection = get_connection()
        cursor = connection.cursor()
        try:
            query = """
                SELECT
                    so.offer_id,
                    so.provider_id,
                    u.full_name,
                    s.skill_name,
                    so.description,
                    so.experience_years,
                    so.availability
                FROM skill_offers so
                JOIN users u ON so.provider_id = u.user_id
                JOIN skills s ON so.skill_id = s.skill_id
                WHERE so.skill_id = %s
                  AND so.status = 'active'
                  AND so.provider_id <> %s
                ORDER BY so.offer_id DESC
            """
            cursor.execute(query, (skill_id, exclude_provider_id))
            return cursor.fetchall()
        finally:
            cursor.close()
            connection.close()

    def get_booking_by_request_id(self, request_id):
        connection = get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(
                """
                SELECT booking_id
                FROM bookings
                WHERE request_id = %s
                LIMIT 1
                """,
                (request_id,)
            )
            return cursor.fetchone()
        finally:
            cursor.close()
            connection.close()

    def get_bookings_for_user(self, user_id):
        connection = get_connection()
        cursor = connection.cursor()
        try:
            query = """
                SELECT
                    b.booking_id,
                    learner.full_name AS learner_name,
                    provider.full_name AS provider_name,
                    s.skill_name,
                    b.session_date,
                    b.start_time,
                    b.end_time,
                    b.status
                FROM bookings b
                JOIN skill_requests sr ON b.request_id = sr.request_id
                JOIN users learner ON sr.requester_id = learner.user_id
                JOIN skill_offers so ON b.offer_id = so.offer_id
                JOIN users provider ON so.provider_id = provider.user_id
                JOIN skills s ON so.skill_id = s.skill_id
                WHERE sr.requester_id = %s OR so.provider_id = %s
                ORDER BY b.session_date DESC, b.start_time DESC
            """
            cursor.execute(query, (user_id, user_id))
            return cursor.fetchall()
        finally:
            cursor.close()
            connection.close()

    def update_booking_status(self, booking_id, status):
        connection = get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(
                """
                UPDATE bookings
                SET status = %s
                WHERE booking_id = %s
                """,
                (status, booking_id)
            )
            connection.commit()
            return cursor.rowcount
        except Exception:
            connection.rollback()
            raise
        finally:
            cursor.close()
            connection.close()

    # NEW METHOD: Booking status update ke liye details
    def get_booking_details_for_status_update(self, booking_id):
        connection = get_connection()
        cursor = connection.cursor()
        try:
            query = """
                SELECT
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
