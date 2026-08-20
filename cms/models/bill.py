"""
models/bill.py
"""


class Bill:
    def __init__(self, bill_id, patient_id, bill_date, total_amount=0.0,
                 payment_status="UNPAID", generated_by=None):
        self.bill_id = bill_id
        self.patient_id = patient_id
        self.bill_date = bill_date
        self.total_amount = total_amount
        self.payment_status = payment_status
        self.generated_by = generated_by
        self.items: list["BillItem"] = []

    def __repr__(self):
        return f"<Bill {self.bill_id} patient={self.patient_id} total={self.total_amount} status={self.payment_status}>"


class BillItem:
    def __init__(self, bill_item_id, bill_id, description, amount):
        self.bill_item_id = bill_item_id
        self.bill_id = bill_id
        self.description = description
        self.amount = amount

    def __repr__(self):
        return f"<BillItem {self.bill_item_id} {self.description} {self.amount}>"
