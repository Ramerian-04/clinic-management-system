"""
models/lab_test.py
Order + result combined for Phase 1 (see plan section 1 — split into
lab_tests / lab_test_results once a dedicated Lab Technician role exists).
"""


class LabTest:
    def __init__(self, test_id, patient_id, doctor_id, test_type, ordered_date,
                 status="ORDERED", result_data=None, remarks=None, result_date=None):
        self.test_id = test_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.test_type = test_type
        self.ordered_date = ordered_date
        self.status = status
        self.result_data = result_data
        self.remarks = remarks
        self.result_date = result_date

    def __repr__(self):
        return f"<LabTest {self.test_id} {self.test_type} status={self.status}>"
