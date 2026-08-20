"""
models/consultation_record.py
"""


class ConsultationRecord:
    def __init__(self, record_id, patient_id, doctor_id, visit_date, diagnosis, notes=None):
        self.record_id = record_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.visit_date = visit_date
        self.diagnosis = diagnosis
        self.notes = notes

    def __repr__(self):
        return f"<ConsultationRecord {self.record_id} patient={self.patient_id} {self.visit_date}>"
