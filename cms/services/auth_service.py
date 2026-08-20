"""
services/auth_service.py
Login + password hashing + role routing.
"""

import hashlib

from repositories import doctor_repository, receptionist_repository
from utils.exceptions import AuthenticationError


def hash_password(plain_password: str) -> str:
    return hashlib.sha256(plain_password.encode("utf-8")).hexdigest()


def verify_password(plain_password: str, password_hash: str) -> bool:
    return hash_password(plain_password) == password_hash


def login(username: str, password: str):
    """
    Tries doctors first, then receptionists.
    Returns a (user, role_str) tuple. Raises AuthenticationError if no match.
    """
    doctor = doctor_repository.get_doctor_by_username(username)
    if doctor and doctor.is_active and verify_password(password, doctor.password_hash):
        return doctor, "Doctor"

    receptionist = receptionist_repository.get_receptionist_by_username(username)
    if receptionist and receptionist.is_active and verify_password(password, receptionist.password_hash):
        return receptionist, "Receptionist"

    raise AuthenticationError("Invalid username or password.")
