"""
repositories/consultation_repository.py
"""

from db.connection import get_cursor, get_connection
from models.consultation_record import ConsultationRecord
from config.settings import TABLE_CONSULTATION_RECORDS


def _row_to_record(row: dict) -> ConsultationRecord:
    return ConsultationRecord(
        record_id=row["record_id"], patient_id=row["patient_id"], doctor_id=row["doctor_id"],
        visit_date=row["visit_date"], diagnosis=row["diagnosis"], notes=row["notes"],
    )


def insert_consultation_record(rec: ConsultationRecord) -> None:
    cursor = get_cursor(dictionary=False)
    query = f"""INSERT INTO {TABLE_CONSULTATION_RECORDS}
        (record_id, patient_id, doctor_id, visit_date, diagnosis, notes)
        VALUES (%s,%s,%s,%s,%s,%s)"""
    cursor.execute(query, (rec.record_id, rec.patient_id, rec.doctor_id,
                            rec.visit_date, rec.diagnosis, rec.notes))
    get_connection().commit()
    cursor.close()


def get_records_for_patient(patient_id: str) -> list[ConsultationRecord]:
    cursor = get_cursor()
    cursor.execute(
        f"SELECT * FROM {TABLE_CONSULTATION_RECORDS} WHERE patient_id = %s ORDER BY visit_date DESC",
        (patient_id,),
    )
    rows = cursor.fetchall()
    cursor.close()
    return [_row_to_record(r) for r in rows]
