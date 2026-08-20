"""
repositories/billing_repository.py
"""

from db.connection import get_cursor, get_connection
from models.bill import Bill, BillItem
from utils.exceptions import RecordNotFoundError
from config.settings import TABLE_BILLS, TABLE_BILL_ITEMS


def insert_bill(b: Bill) -> None:
    cursor = get_cursor(dictionary=False)
    cursor.execute(
        f"""INSERT INTO {TABLE_BILLS}
            (bill_id, patient_id, bill_date, total_amount, payment_status, generated_by)
            VALUES (%s,%s,%s,%s,%s,%s)""",
        (b.bill_id, b.patient_id, b.bill_date, b.total_amount, b.payment_status, b.generated_by),
    )
    get_connection().commit()
    cursor.close()


def insert_bill_item(item: BillItem) -> None:
    cursor = get_cursor(dictionary=False)
    cursor.execute(
        f"""INSERT INTO {TABLE_BILL_ITEMS} (bill_item_id, bill_id, description, amount)
            VALUES (%s,%s,%s,%s)""",
        (item.bill_item_id, item.bill_id, item.description, item.amount),
    )
    get_connection().commit()
    cursor.close()


def update_bill_total(bill_id: str, total_amount: float) -> None:
    cursor = get_cursor(dictionary=False)
    cursor.execute(f"UPDATE {TABLE_BILLS} SET total_amount = %s WHERE bill_id = %s",
                    (total_amount, bill_id))
    get_connection().commit()
    cursor.close()


def update_payment_status(bill_id: str, status: str) -> None:
    cursor = get_cursor(dictionary=False)
    cursor.execute(f"UPDATE {TABLE_BILLS} SET payment_status = %s WHERE bill_id = %s",
                    (status, bill_id))
    get_connection().commit()
    cursor.close()


def get_bill_by_id(bill_id: str) -> Bill:
    cursor = get_cursor()
    cursor.execute(f"SELECT * FROM {TABLE_BILLS} WHERE bill_id = %s", (bill_id,))
    row = cursor.fetchone()
    if row is None:
        cursor.close()
        raise RecordNotFoundError(f"No bill found with id {bill_id}")
    bill = Bill(row["bill_id"], row["patient_id"], row["bill_date"],
                float(row["total_amount"] or 0), row["payment_status"], row["generated_by"])
    cursor.execute(f"SELECT * FROM {TABLE_BILL_ITEMS} WHERE bill_id = %s", (bill_id,))
    item_rows = cursor.fetchall()
    cursor.close()
    bill.items = [BillItem(r["bill_item_id"], r["bill_id"], r["description"], float(r["amount"]))
                  for r in item_rows]
    return bill
