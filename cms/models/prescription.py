"""
models/prescription.py
"""


class Prescription:
    def __init__(self, prescription_id, patient_id, doctor_id, date_issued, status="PENDING"):
        self.prescription_id = prescription_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.date_issued = date_issued
        self.status = status
        self.items: list["PrescriptionItem"] = []

    def __repr__(self):
        return f"<Prescription {self.prescription_id} patient={self.patient_id} items={len(self.items)}>"


class PrescriptionItem:
    def __init__(self, item_id, prescription_id, medicine_name, dosage=None,
                 duration_days=None, instructions=None):
        self.item_id = item_id
        self.prescription_id = prescription_id
        self.medicine_name = medicine_name
        self.dosage = dosage
        self.duration_days = duration_days
        self.instructions = instructions

    def __repr__(self):
        return f"<PrescriptionItem {self.item_id} {self.medicine_name} {self.dosage}>"
