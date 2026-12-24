
from config.db import get_connection


class UserRepository:

    # CREATE
    def create_user(self, full_name, email, phone, password_hash):

        connection = None
        cursor = None

        try:
            connection = get_connection()
            cursor = connection.cursor()

            query = """
                INSERT INTO users
                (full_name, email, phone, password_hash)
                VALUES (%s, %s, %s, %s)
            """

            values = (full_name, email, phone, password_hash)

            cursor.execute(query, values)
            connection.commit()

            return cursor.lastrowid

        except Exception:
            if connection and connection.is_connected():
                connection.rollback()
            raise

        finally:
            if cursor:
                cursor.close()
            if connection and connection.is_connected():
                connection.close()

    # READ ALL USERS
    def get_all_users(self):

        connection = get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute("""
                SELECT user_id, full_name, email, phone, role
                FROM users
                ORDER BY user_id
            """)

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    # READ ONE USER
    def get_user_by_id(self, user_id):

        connection = get_connection()
        cursor = connection.cursor()

        try:
            query = """
                SELECT user_id, full_name, email, phone, role
                FROM users
                WHERE user_id = %s
            """

            cursor.execute(query, (user_id,))
            return cursor.fetchone()

        finally:
            cursor.close()
            connection.close()

    # READ USER BY EMAIL
    def get_user_by_email(self, email):

        connection = get_connection()
        cursor = connection.cursor()

        try:
            query = """
                SELECT
                    user_id,
                    full_name,
                    email,
                    phone,
                    password_hash,
                    role
                FROM users
                WHERE email = %s
            """

            cursor.execute(query, (email,))
            return cursor.fetchone()

        finally:
            cursor.close()
            connection.close()

    # UPDATE PHONE
    def update_phone(self, user_id, new_phone):

        connection = get_connection()
        cursor = connection.cursor()

        try:
            query = """
                UPDATE users
                SET phone = %s
                WHERE user_id = %s
            """

            cursor.execute(query, (new_phone, user_id))
            connection.commit()

            return cursor.rowcount

        finally:
            cursor.close()
            connection.close()

    # UPDATE USER ROLE
    def update_user_role(self, user_id, new_role):

        connection = None
        cursor = None

        try:
            connection = get_connection()
            cursor = connection.cursor()

            query = """
                UPDATE users
                SET role = %s
                WHERE user_id = %s
            """

            cursor.execute(query, (new_role, user_id))
            connection.commit()

            return cursor.rowcount

        except Exception:
            if connection and connection.is_connected():
                connection.rollback()
            raise

        finally:
            if cursor:
                cursor.close()
            if connection and connection.is_connected():
                connection.close()

    # DELETE USER
    def delete_user(self, user_id):

        connection = get_connection()
        cursor = connection.cursor()

        try:
            query = """
                DELETE FROM users
                WHERE user_id = %s
            """

            cursor.execute(query, (user_id,))
            connection.commit()

            return cursor.rowcount

        finally:
            cursor.close()
            connection.close()
