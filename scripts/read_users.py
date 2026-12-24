
from config.db import get_connection


connection = get_connection()
cursor = connection.cursor()

query = """
SELECT user_id, full_name, email, phone, role, created_at
FROM users
"""

try:
    cursor.execute(query)
    users = cursor.fetchall()

    print("Registered Users:")
    for user in users:
        print(user)

finally:
    cursor.close()
    connection.close()
