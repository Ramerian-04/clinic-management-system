"""
utils/validators.py
Field-level validation helpers. Services call these BEFORE generating an ID
or writing to the DB (per rule: "ID generated only after validation passes").
"""

import re
from datetime import datetime

from config.settings import DATE_FORMAT
from utils.exceptions import ValidationError

PHONE_REGEX = re.compile(r"^\+?\d{7,15}$")
EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def validate_required_fields(data: dict, required: list[str]) -> None:
    missing = [field for field in required if not data.get(field)]
    if missing:
        raise ValidationError(f"Missing required field(s): {', '.join(missing)}")


def validate_phone(phone: str) -> None:
    if phone and not PHONE_REGEX.match(phone):
        raise ValidationError(f"Invalid phone number: {phone}")


def validate_email(email: str) -> None:
    if email and not EMAIL_REGEX.match(email):
        raise ValidationError(f"Invalid email address: {email}")


def validate_date(date_str: str) -> None:
    try:
        datetime.strptime(date_str, DATE_FORMAT)
    except (ValueError, TypeError):
        raise ValidationError(f"Invalid date '{date_str}', expected format {DATE_FORMAT}")


def validate_gender(gender: str) -> None:
    if gender not in ("M", "F", "Other"):
        raise ValidationError("Gender must be one of: M, F, Other")
