"""
repositories/doctor_repository.py
Raw SQL only. No business logic, no validation — that's the service layer's job.
"""

from db.connection import get_cursor, get_connection
from models.doctor import Doctor
from utils.exceptions import RecordNotFoundError
from config.settings import TABLE_DOCTORS


def _row_to_doctor(row: dict) -> Doctor:
    return Doctor(
        doctor_id=row["doctor_id"], name=row["name"], username=row["username"],
        password_hash=row["password_hash"], phone=row["phone"], email=row["email"],
        specialization=row["specialization"], qualification=row["qualification"],
        license_number=row["license_number"], consultation_fee=row["consultation_fee"],
        date_joined=row["date_joined"], is_active=bool(row["is_active"]),
    )


def insert_doctor(doctor: Doctor) -> None:
    cursor = get_cursor(dictionary=False)
    query = f"""INSERT INTO {TABLE_DOCTORS}
        (doctor_id, name, phone, email, username, password_hash, specialization,
         qualification, license_number, consultation_fee, date_joined, is_active)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"""
    cursor.execute(query, (
        doctor.id, doctor.name, doctor.phone, doctor.email, doctor.username,
        doctor.password_hash, doctor.specialization, doctor.qualification,
        doctor.license_number, doctor.consultation_fee, doctor.date_joined, doctor.is_active,
    ))
    get_connection().commit()
    cursor.close()


def get_doctor_by_id(doctor_id: str) -> Doctor:
    cursor = get_cursor()
    cursor.execute(f"SELECT * FROM {TABLE_DOCTORS} WHERE doctor_id = %s", (doctor_id,))
    row = cursor.fetchone()
    cursor.close()
    if row is None:
        raise RecordNotFoundError(f"No doctor found with id {doctor_id}")
    return _row_to_doctor(row)


def get_doctor_by_username(username: str) -> Doctor | None:
    cursor = get_cursor()
    cursor.execute(f"SELECT * FROM {TABLE_DOCTORS} WHERE username = %s", (username,))
    row = cursor.fetchone()
    cursor.close()
    return _row_to_doctor(row) if row else None


def list_doctors(specialization: str = None) -> list[Doctor]:
    cursor = get_cursor()
    if specialization:
        cursor.execute(f"SELECT * FROM {TABLE_DOCTORS} WHERE specialization = %s AND is_active = TRUE",
                        (specialization,))
    else:
        cursor.execute(f"SELECT * FROM {TABLE_DOCTORS} WHERE is_active = TRUE")
    rows = cursor.fetchall()
    cursor.close()
    return [_row_to_doctor(r) for r in rows]
