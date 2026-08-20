"""
models/appointment.py
"""


class Appointment:
    def __init__(self, appointment_id, patient_id, doctor_id, appointment_date, time_slot,
                 status="SCHEDULED", created_by=None):
        self.appointment_id = appointment_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.appointment_date = appointment_date
        self.time_slot = time_slot
        self.status = status
        self.created_by = created_by

    def __repr__(self):
        return (f"<Appointment {self.appointment_id} patient={self.patient_id} "
                f"doctor={self.doctor_id} {self.appointment_date} {self.time_slot} "
                f"status={self.status}>")
