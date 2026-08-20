"""
repositories/lab_repository.py
"""

from config.settings import TABLE_LAB_TESTS
from db.connection import get_connection, get_cursor
from models.lab_test import LabTest
from utils.exceptions import RecordNotFoundError


def _row_to_lab_test(row: dict) -> LabTest:
    return LabTest(
        test_id=row["test_id"], patient_id=row["patient_id"], doctor_id=row["doctor_id"],
        test_type=row["test_type"], ordered_date=row["ordered_date"], status=row["status"],
        result_data=row["result_data"], remarks=row["remarks"], result_date=row["result_date"],
    )


def insert_lab_test(t: LabTest) -> None:
    cursor = get_cursor(dictionary=False)
    cursor.execute(
        f"""INSERT INTO {TABLE_LAB_TESTS}
            (test_id, patient_id, doctor_id, test_type, ordered_date, status)
            VALUES (%s,%s,%s,%s,%s,%s)""",
        (t.test_id, t.patient_id, t.doctor_id, t.test_type, t.ordered_date, t.status),
    )
    get_connection().commit()
    cursor.close()


def get_lab_test_by_id(test_id: str) -> LabTest:
    cursor = get_cursor()
    cursor.execute(f"SELECT * FROM {TABLE_LAB_TESTS} WHERE test_id = %s", (test_id,))
    row = cursor.fetchone()
    cursor.close()
    if row is None:
        raise RecordNotFoundError(f"No lab test found with id {test_id}")
    return _row_to_lab_test(row)


def get_lab_tests_for_patient(patient_id: str) -> list[LabTest]:
    cursor = get_cursor()
    cursor.execute(f"SELECT * FROM {TABLE_LAB_TESTS} WHERE patient_id = %s ORDER BY ordered_date DESC",
                    (patient_id,))
    rows = cursor.fetchall()
    cursor.close()
    return [_row_to_lab_test(r) for r in rows]


def record_result(test_id: str, result_data: str, remarks: str, result_date) -> None:
    cursor = get_cursor(dictionary=False)
    cursor.execute(
        f"""UPDATE {TABLE_LAB_TESTS}
            SET result_data = %s, remarks = %s, result_date = %s, status = 'COMPLETED'
            WHERE test_id = %s""",
        (result_data, remarks, result_date, test_id),
    )
    get_connection().commit()
    cursor.close()
