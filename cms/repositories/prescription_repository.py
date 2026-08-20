"""
repositories/prescription_repository.py
"""

from db.connection import get_cursor, get_connection
from models.prescription import Prescription, PrescriptionItem
from config.settings import TABLE_PRESCRIPTIONS, TABLE_PRESCRIPTION_ITEMS


def insert_prescription(p: Prescription) -> None:
    cursor = get_cursor(dictionary=False)
    cursor.execute(
        f"""INSERT INTO {TABLE_PRESCRIPTIONS}
            (prescription_id, patient_id, doctor_id, date_issued, status)
            VALUES (%s,%s,%s,%s,%s)""",
        (p.prescription_id, p.patient_id, p.doctor_id, p.date_issued, p.status),
    )
    get_connection().commit()
    cursor.close()


def insert_prescription_item(item: PrescriptionItem) -> None:
    cursor = get_cursor(dictionary=False)
    cursor.execute(
        f"""INSERT INTO {TABLE_PRESCRIPTION_ITEMS}
            (item_id, prescription_id, medicine_name, dosage, duration_days, instructions)
            VALUES (%s,%s,%s,%s,%s,%s)""",
        (item.item_id, item.prescription_id, item.medicine_name, item.dosage,
         item.duration_days, item.instructions),
    )
    get_connection().commit()
    cursor.close()


def get_prescriptions_for_patient(patient_id: str) -> list[Prescription]:
    cursor = get_cursor()
    cursor.execute(
        f"SELECT * FROM {TABLE_PRESCRIPTIONS} WHERE patient_id = %s ORDER BY date_issued DESC",
        (patient_id,),
    )
    rows = cursor.fetchall()
    prescriptions = [
        Prescription(r["prescription_id"], r["patient_id"], r["doctor_id"], r["date_issued"], r["status"])
        for r in rows
    ]
    for pres in prescriptions:
        pres.items = get_items_for_prescription(pres.prescription_id)
    cursor.close()
    return prescriptions


def get_items_for_prescription(prescription_id: str) -> list[PrescriptionItem]:
    cursor = get_cursor()
    cursor.execute(f"SELECT * FROM {TABLE_PRESCRIPTION_ITEMS} WHERE prescription_id = %s",
                    (prescription_id,))
    rows = cursor.fetchall()
    cursor.close()
    return [
        PrescriptionItem(r["item_id"], r["prescription_id"], r["medicine_name"],
                          r["dosage"], r["duration_days"], r["instructions"])
        for r in rows
    ]
