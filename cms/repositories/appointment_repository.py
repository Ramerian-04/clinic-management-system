"""
repositories/appointment_repository.py
"""

from config.settings import TABLE_APPOINTMENTS
from db.connection import get_connection, get_cursor
from models.appointment import Appointment
from utils.exceptions import RecordNotFoundError


def _row_to_appointment(row: dict) -> Appointment:
    return Appointment(
        appointment_id=row["appointment_id"], patient_id=row["patient_id"],
        doctor_id=row["doctor_id"], appointment_date=row["appointment_date"],
        time_slot=row["time_slot"], status=row["status"], created_by=row["created_by"],
    )


def insert_appointment(a: Appointment) -> None:
    cursor = get_cursor(dictionary=False)
    query = f"""INSERT INTO {TABLE_APPOINTMENTS}
        (appointment_id, patient_id, doctor_id, appointment_date, time_slot, status, created_by)
        VALUES (%s,%s,%s,%s,%s,%s,%s)"""
    cursor.execute(query, (a.appointment_id, a.patient_id, a.doctor_id,
                            a.appointment_date, a.time_slot, a.status, a.created_by))
    get_connection().commit()
    cursor.close()


def get_appointment_by_id(appointment_id: str) -> Appointment:
    cursor = get_cursor()
    cursor.execute(f"SELECT * FROM {TABLE_APPOINTMENTS} WHERE appointment_id = %s", (appointment_id,))
    row = cursor.fetchone()
    cursor.close()
    if row is None:
        raise RecordNotFoundError(f"No appointment found with id {appointment_id}")
    return _row_to_appointment(row)


def update_appointment_status(appointment_id: str, status: str) -> None:
    cursor = get_cursor(dictionary=False)
    cursor.execute(f"UPDATE {TABLE_APPOINTMENTS} SET status = %s WHERE appointment_id = %s",
                    (status, appointment_id))
    get_connection().commit()
    cursor.close()


def reschedule_appointment(appointment_id: str, new_date, new_time) -> None:
    cursor = get_cursor(dictionary=False)
    cursor.execute(
        f"UPDATE {TABLE_APPOINTMENTS} SET appointment_date = %s, time_slot = %s WHERE appointment_id = %s",
        (new_date, new_time, appointment_id),
    )
    get_connection().commit()
    cursor.close()


def get_appointments_for_date(appointment_date) -> list[Appointment]:
    cursor = get_cursor()
    cursor.execute(f"SELECT * FROM {TABLE_APPOINTMENTS} WHERE appointment_date = %s", (appointment_date,))
    rows = cursor.fetchall()
    cursor.close()
    return [_row_to_appointment(r) for r in rows]


def get_appointments_for_doctor(doctor_id: str) -> list[Appointment]:
    cursor = get_cursor()
    cursor.execute(f"SELECT * FROM {TABLE_APPOINTMENTS} WHERE doctor_id = %s ORDER BY appointment_date", (doctor_id,))
    rows = cursor.fetchall()
    cursor.close()
    return [_row_to_appointment(r) for r in rows]
