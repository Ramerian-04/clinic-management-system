"""
models/receptionist.py
Pure data model. Behaviour lives in services/receptionist_service.py.
"""

from models.person import Staff


class Receptionist(Staff):
    def __init__(self, receptionist_id, name, username, password_hash, phone=None, email=None,
                 shift_timing=None, date_joined=None, is_active=True):
        super().__init__(receptionist_id, name, username, password_hash, phone=phone, email=email,
                          date_joined=date_joined, is_active=is_active)
        self.shift_timing = shift_timing

    def get_role(self) -> str:
        return "Receptionist"

    def dashboard_menu(self):
        from cli.receptionist_menu import show_receptionist_menu
        show_receptionist_menu(self)
