"""
models/person.py
Base abstractions shared by every human entity in the system.
"""

from abc import ABC, abstractmethod


class Person(ABC):
    """Abstract base for anyone in the system (staff or patient)."""

    def __init__(self, id_, name, phone=None, email=None, address=None, dob=None, gender=None):
        self.id = id_
        self.name = name
        self.phone = phone
        self.email = email
        self.address = address
        self.dob = dob
        self.gender = gender

    @abstractmethod
    def get_role(self) -> str:
        """Returns a human-readable role name, e.g. 'Doctor', 'Patient'."""
        raise NotImplementedError

    def __repr__(self):
        return f"<{self.__class__.__name__} id={self.id} name={self.name!r}>"


class Staff(Person, ABC):
    """Abstract base for any employee (Doctor, Receptionist, ...)."""

    def __init__(self, id_, name, username, password_hash, phone=None, email=None,
                 date_joined=None, is_active=True):
        super().__init__(id_, name, phone=phone, email=email)
        self.username = username
        self.password_hash = password_hash
        self.date_joined = date_joined
        self.is_active = is_active

    @abstractmethod
    def dashboard_menu(self):
        """Each staff subtype defines its own console menu entry point."""
        raise NotImplementedError
