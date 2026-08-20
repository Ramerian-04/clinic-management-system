"""
models/doctor.py
Doctor is a pure data model — it does NOT talk to the database directly.
All behaviour (get_my_patients, prescribe_medicine, etc.) lives in
services/doctor_service.py, which is instantiated per logged-in doctor.
This keeps models dumb and testable, and services swappable.
"""

from models.person import Staff


class Doctor(Staff):
    def __init__(self, doctor_id, name, username, password_hash, phone=None, email=None,
                 specialization=None, qualification=None, license_number=None,
                 consultation_fee=None, date_joined=None, is_active=True):
        super().__init__(doctor_id, name, username, password_hash, phone=phone, email=email,
                          date_joined=date_joined, is_active=is_active)
        self.specialization = specialization
        self.qualification = qualification
        self.license_number = license_number
        self.consultation_fee = consultation_fee

    def get_role(self) -> str:
        return "Doctor"

    def dashboard_menu(self):
        # Actual menu rendering lives in cli/doctor_menu.py — this is a hook
        # kept for interface completeness (Staff requires it).
        from cli.doctor_menu import show_doctor_menu
        show_doctor_menu(self)
