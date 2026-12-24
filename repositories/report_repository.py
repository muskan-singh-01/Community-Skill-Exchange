
from config.db import get_connection


class ReportRepository:

    # TOTAL USERS
    def get_user_report(self):
        connection = get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute("""
                SELECT
                    role,
                    COUNT(*) AS total
                FROM users
                GROUP BY role
            """)

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    # TOTAL SKILLS
    def get_total_skills(self):
        connection = get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute("SELECT COUNT(*) FROM skills")
            return cursor.fetchone()[0]

        finally:
            cursor.close()
            connection.close()

    # SKILL OFFER REPORT
    def get_offer_report(self):
        connection = get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute("""
                SELECT
                    s.skill_name,
                    COUNT(so.offer_id) AS total_offers
                FROM skills s
                LEFT JOIN skill_offers so
                    ON s.skill_id = so.skill_id
                    AND so.status = 'active'
                GROUP BY s.skill_id, s.skill_name
                ORDER BY total_offers DESC
            """)

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    # BOOKING STATUS REPORT
    def get_booking_status_report(self):
        connection = get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute("""
                SELECT status, COUNT(*)
                FROM bookings
                GROUP BY status
            """)

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    # MONTHLY BOOKING REPORT
    def get_monthly_booking_report(self):
        connection = get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute("""
                SELECT
                    DATE_FORMAT(session_date, '%Y-%m') AS booking_month,
                    COUNT(*) AS total_bookings
                FROM bookings
                GROUP BY DATE_FORMAT(session_date, '%Y-%m')
                ORDER BY booking_month
            """)

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()
