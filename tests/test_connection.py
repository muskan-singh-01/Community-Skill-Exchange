
from config.db import get_connection


def test_mysql_connection():
    connection = None

    try:
        connection = get_connection()

        assert connection is not None
        assert connection.is_connected()

    finally:
        if connection is not None and connection.is_connected():
            connection.close()
