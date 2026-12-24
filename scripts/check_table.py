from config.db import get_connection


connection = get_connection()
cursor = connection.cursor()

cursor.execute("SHOW TABLES")

tables = cursor.fetchall()

print("Database tables:")

for table in tables:
    print(table[0])

cursor.close()
connection.close()