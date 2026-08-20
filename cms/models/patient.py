"""
models/patient.py
"""

from models.person import Person


class Patient(Person):
    def __init__(self, patient_id, name, phone=None, email=None, dob=None, gender=None,
                 blood_group=None, address=None, emergency_contact=None, allergies=None,
                 assigned_doctor_id=None, registered_on=None, is_active=True):
        super().__init__(patient_id, name, phone=phone, email=email, address=address,
                          dob=dob, gender=gender)
        self.blood_group = blood_group
        self.emergency_contact = emergency_contact
        self.allergies = allergies
        self.assigned_doctor_id = assigned_doctor_id
        self.registered_on = registered_on
        self.is_active = is_active

    def get_role(self) -> str:
        return "Patient"
