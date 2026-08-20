"""
repositories/patient_repository.py
"""

from db.connection import get_cursor, get_connection
from models.patient import Patient
from utils.exceptions import RecordNotFoundError
from config.settings import TABLE_PATIENTS


def _row_to_patient(row: dict) -> Patient:
    return Patient(
        patient_id=row["patient_id"], name=row["name"], phone=row["phone"], email=row["email"],
        dob=row["dob"], gender=row["gender"], blood_group=row["blood_group"],
        address=row["address"], emergency_contact=row["emergency_contact"],
        allergies=row["allergies"], assigned_doctor_id=row["assigned_doctor_id"],
        registered_on=row["registered_on"], is_active=bool(row["is_active"]),
    )


def insert_patient(p: Patient) -> None:
    cursor = get_cursor(dictionary=False)
    query = f"""INSERT INTO {TABLE_PATIENTS}
        (patient_id, name, phone, email, dob, gender, blood_group, address,
         emergency_contact, allergies, assigned_doctor_id, registered_on, is_active)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"""
    cursor.execute(query, (
        p.id, p.name, p.phone, p.email, p.dob, p.gender, p.blood_group, p.address,
        p.emergency_contact, p.allergies, p.assigned_doctor_id, p.registered_on, p.is_active,
    ))
    get_connection().commit()
    cursor.close()


def get_patient_by_id(patient_id: str) -> Patient:
    cursor = get_cursor()
    cursor.execute(f"SELECT * FROM {TABLE_PATIENTS} WHERE patient_id = %s", (patient_id,))
    row = cursor.fetchone()
    cursor.close()
    if row is None:
        raise RecordNotFoundError(f"No patient found with id {patient_id}")
    return _row_to_patient(row)


def update_patient(patient_id: str, updates: dict) -> None:
    if not updates:
        return
    set_clause = ", ".join(f"{col} = %s" for col in updates.keys())
    values = list(updates.values()) + [patient_id]
    cursor = get_cursor(dictionary=False)
    cursor.execute(f"UPDATE {TABLE_PATIENTS} SET {set_clause} WHERE patient_id = %s", values)
    get_connection().commit()
    cursor.close()


def soft_delete_patient(patient_id: str) -> None:
    cursor = get_cursor(dictionary=False)
    cursor.execute(f"UPDATE {TABLE_PATIENTS} SET is_active = FALSE WHERE patient_id = %s", (patient_id,))
    get_connection().commit()
    cursor.close()


def search_patients(**filters) -> list[Patient]:
    cursor = get_cursor()
    base = f"SELECT * FROM {TABLE_PATIENTS} WHERE is_active = TRUE"
    params = []
    for col, val in filters.items():
        base += f" AND {col} LIKE %s"
        params.append(f"%{val}%")
    cursor.execute(base, params)
    rows = cursor.fetchall()
    cursor.close()
    return [_row_to_patient(r) for r in rows]


def get_patients_by_doctor(doctor_id: str) -> list[Patient]:
    cursor = get_cursor()
    cursor.execute(
        f"SELECT * FROM {TABLE_PATIENTS} WHERE assigned_doctor_id = %s AND is_active = TRUE",
        (doctor_id,),
    )
    rows = cursor.fetchall()
    cursor.close()
    return [_row_to_patient(r) for r in rows]
