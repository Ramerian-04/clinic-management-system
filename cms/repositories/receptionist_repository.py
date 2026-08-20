"""
repositories/receptionist_repository.py
"""

from db.connection import get_cursor, get_connection
from models.receptionist import Receptionist
from utils.exceptions import RecordNotFoundError
from config.settings import TABLE_RECEPTIONISTS


def _row_to_receptionist(row: dict) -> Receptionist:
    return Receptionist(
        receptionist_id=row["receptionist_id"], name=row["name"], username=row["username"],
        password_hash=row["password_hash"], phone=row["phone"], email=row["email"],
        shift_timing=row["shift_timing"], date_joined=row["date_joined"],
        is_active=bool(row["is_active"]),
    )


def insert_receptionist(r: Receptionist) -> None:
    cursor = get_cursor(dictionary=False)
    query = f"""INSERT INTO {TABLE_RECEPTIONISTS}
        (receptionist_id, name, phone, email, username, password_hash, shift_timing,
         date_joined, is_active)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)"""
    cursor.execute(query, (
        r.id, r.name, r.phone, r.email, r.username, r.password_hash,
        r.shift_timing, r.date_joined, r.is_active,
    ))
    get_connection().commit()
    cursor.close()


def get_receptionist_by_id(receptionist_id: str) -> Receptionist:
    cursor = get_cursor()
    cursor.execute(f"SELECT * FROM {TABLE_RECEPTIONISTS} WHERE receptionist_id = %s", (receptionist_id,))
    row = cursor.fetchone()
    cursor.close()
    if row is None:
        raise RecordNotFoundError(f"No receptionist found with id {receptionist_id}")
    return _row_to_receptionist(row)


def get_receptionist_by_username(username: str) -> Receptionist | None:
    cursor = get_cursor()
    cursor.execute(f"SELECT * FROM {TABLE_RECEPTIONISTS} WHERE username = %s", (username,))
    row = cursor.fetchone()
    cursor.close()
    return _row_to_receptionist(row) if row else None
