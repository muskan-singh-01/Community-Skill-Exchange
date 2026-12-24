
from config.db import get_connection


class SkillRequestRepository:

    # CREATE REQUEST
    def create_request(self, requester_id, skill_id, description, preferred_time):

        connection = get_connection()
        cursor = connection.cursor()

        try:
            query = """
                INSERT INTO skill_requests
                (requester_id, skill_id, description, preferred_time)
                VALUES (%s, %s, %s, %s)
            """

            cursor.execute(
                query,
                (requester_id, skill_id, description, preferred_time)
            )

            connection.commit()
            return cursor.lastrowid

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()

    # GET ALL REQUESTS
    def get_all_requests(self):

        connection = get_connection()
        cursor = connection.cursor()

        try:
            query = """
                SELECT
                    sr.request_id,
                    u.full_name,
                    s.skill_name,
                    sr.description,
                    sr.preferred_time,
                    sr.status
                FROM skill_requests sr
                JOIN users u ON sr.requester_id = u.user_id
                JOIN skills s ON sr.skill_id = s.skill_id
                ORDER BY sr.request_id DESC
            """

            cursor.execute(query)
            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    # GET REQUESTS BY USER
    def get_requests_by_user(self, requester_id):

        connection = get_connection()
        cursor = connection.cursor()

        try:
            query = """
                SELECT
                    sr.request_id,
                    u.full_name,
                    s.skill_name,
                    sr.description,
                    sr.preferred_time,
                    sr.status
                FROM skill_requests sr
                JOIN users u ON sr.requester_id = u.user_id
                JOIN skills s ON sr.skill_id = s.skill_id
                WHERE sr.requester_id = %s
                ORDER BY sr.request_id DESC
            """

            cursor.execute(query, (requester_id,))
            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    # GET MATCHING REQUESTS FOR TEACHER
    def get_matching_requests_for_provider(self, provider_id):

        connection = get_connection()
        cursor = connection.cursor()

        try:
            query = """
                SELECT DISTINCT
                    sr.request_id,
                    sr.requester_id,
                    u.full_name,
                    s.skill_name,
                    sr.description,
                    sr.preferred_time,
                    sr.status
                FROM skill_requests sr
                JOIN users u ON sr.requester_id = u.user_id
                JOIN skills s ON sr.skill_id = s.skill_id
                JOIN skill_offers so ON sr.skill_id = so.skill_id
                WHERE so.provider_id = %s
                AND so.status = 'active'
                AND sr.requester_id != %s
                ORDER BY sr.request_id DESC
            """

            cursor.execute(query, (provider_id, provider_id))
            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    # ACCEPT OR REJECT REQUEST
    def update_request_status(self, request_id, provider_id, status):

        connection = get_connection()
        cursor = connection.cursor()

        try:
            query = """
                UPDATE skill_requests sr
                SET sr.status = %s
                WHERE sr.request_id = %s
                AND sr.status = 'pending'
                AND sr.requester_id != %s
                AND EXISTS (
                    SELECT 1
                    FROM skill_offers so
                    WHERE so.provider_id = %s
                    AND so.skill_id = sr.skill_id
                    AND so.status = 'active'
                )
            """

            cursor.execute(
                query,
                (status, request_id, provider_id, provider_id)
            )

            connection.commit()
            return cursor.rowcount

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()
