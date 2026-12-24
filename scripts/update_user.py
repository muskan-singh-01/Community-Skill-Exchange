from config.db import get_connection

connection = get_connection()
cursor = connection.cursor()

query = """
UPDATE users
SET phone = %s
WHERE user_id = %s
"""

values = ("9999999999", 1)

cursor.execute(query, values)

connection.commit()

print("Rows updated:", cursor.rowcount)

cursor.close()
connection.close()