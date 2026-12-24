
import bcrypt
from getpass import getpass
from config.db import get_connection

email = "rahul_test_2026@gmail.com"

password = getpass("Enter new password: ")
confirm_password = getpass("Confirm new password: ")

if len(password) < 6:
    print("Password must be at least 6 characters.")

elif password != confirm_password:
    print("Passwords do not match.")

else:
    hashed_password = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "UPDATE users SET password_hash = %s WHERE email = %s",
            (hashed_password, email)
        )

        connection.commit()

        if cursor.rowcount == 1:
            print("Rahul password reset successfully!")
        else:
            print("Rahul account not found.")

    except Exception as e:
        connection.rollback()
        print("Error:", e)

    finally:
        cursor.close()
        connection.close()
