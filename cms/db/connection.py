"""
db/connection.py
The ONLY file in this project that imports mysql.connector directly.
If you ever switch databases, this is the only file you touch.
"""

import mysql.connector
from mysql.connector import Error as MySQLError

from config import settings
from utils.exceptions import DatabaseConnectionError

_connection = None  # simple singleton so we don't open a new connection per call


def get_connection():
    """
    Returns a live MySQL connection, reusing one if already open.
    Raises DatabaseConnectionError on failure (never lets mysql.connector
    exceptions leak past this layer).
    """
    global _connection
    try:
        if _connection is None or not _connection.is_connected():
            _connection = mysql.connector.connect(
                host=settings.DB_HOST,
                port=settings.DB_PORT,
                user=settings.DB_USER,
                password=settings.DB_PASSWORD,
                database=settings.DB_NAME,
            )
        return _connection
    except MySQLError as e:
        raise DatabaseConnectionError(f"Could not connect to MySQL: {e}") from e


def close_connection():
    global _connection
    if _connection is not None and _connection.is_connected():
        _connection.close()
        _connection = None


def get_cursor(dictionary=True):
    """
    Convenience helper: returns a cursor from the shared connection.
    dictionary=True -> rows come back as dicts (matches model field names).
    """
    conn = get_connection()
    return conn.cursor(dictionary=dictionary)
