
from config.db import get_connection


class SkillOfferRepository:

    # GET ALL ACTIVE OFFERS
    def get_all_active_offers(self):

        connection = get_connection()
        cursor = connection.cursor()

        try:

            query = """
                SELECT
                    so.offer_id,
                    u.full_name,
                    s.skill_name,
                    so.description,
                    so.experience_years,
                    so.availability
                FROM skill_offers so
                JOIN users u
                    ON so.provider_id = u.user_id
                JOIN skills s
                    ON so.skill_id = s.skill_id
                WHERE so.status = 'active'
            """

            cursor.execute(query)

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    # GET OFFERS BY PROVIDER
    def get_offers_by_provider(self, provider_id):

        connection = get_connection()
        cursor = connection.cursor()

        try:

            query = """
                SELECT
                    offer_id,
                    skill_id,
                    description,
                    experience_years,
                    availability,
                    status
                FROM skill_offers
                WHERE provider_id = %s
            """

            cursor.execute(query, (provider_id,))

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    # GET OFFERS BY SKILL
    def get_offers_by_skill(self, skill_id):

        connection = get_connection()
        cursor = connection.cursor()

        try:

            query = """
                SELECT
                    so.offer_id,
                    u.full_name,
                    s.skill_name,
                    so.description,
                    so.experience_years,
                    so.availability
                FROM skill_offers so
                JOIN users u
                    ON so.provider_id = u.user_id
                JOIN skills s
                    ON so.skill_id = s.skill_id
                WHERE so.skill_id = %s
                AND so.status = 'active'
            """

            cursor.execute(query, (skill_id,))

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    # CREATE NEW OFFER
    def create_offer(
        self,
        provider_id,
        skill_id,
        description,
        experience_years=0,
        availability=""
    ):

        connection = get_connection()
        cursor = connection.cursor()

        try:

            query = """
                INSERT INTO skill_offers
                (
                    provider_id,
                    skill_id,
                    description,
                    experience_years,
                    availability
                )
                VALUES (%s, %s, %s, %s, %s)
            """

            values = (
                provider_id,
                skill_id,
                description,
                experience_years,
                availability
            )

            cursor.execute(query, values)

            connection.commit()

            return cursor.lastrowid

        except Exception:

            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()
