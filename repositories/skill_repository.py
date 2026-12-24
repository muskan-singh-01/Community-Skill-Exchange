
from config.db import get_connection


class SkillRepository:

    def get_all_skills(self):
        connection = get_connection()
        cursor = connection.cursor()

        try:
            query = """
                SELECT skill_id, skill_name, category, description
                FROM skills
                ORDER BY skill_name
            """

            cursor.execute(query)
            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    def get_skill_by_id(self, skill_id):
        connection = get_connection()
        cursor = connection.cursor()

        try:
            query = """
                SELECT skill_id, skill_name, category, description
                FROM skills
                WHERE skill_id = %s
            """

            cursor.execute(query, (skill_id,))
            return cursor.fetchone()

        finally:
            cursor.close()
            connection.close()
