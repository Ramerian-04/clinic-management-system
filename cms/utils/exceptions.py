"""
utils/exceptions.py
Custom exceptions so services/repositories never let raw mysql.connector
or generic Python exceptions leak up to the CLI layer.
"""


class CMSBaseException(Exception):
    """Base class for all custom exceptions in this project."""
    pass


class DatabaseConnectionError(CMSBaseException):
    """Raised when a MySQL connection cannot be established."""
    pass


class ValidationError(CMSBaseException):
    """Raised when input data fails validation (missing/invalid fields)."""
    pass


class RecordNotFoundError(CMSBaseException):
    """Raised when a lookup by ID finds no matching row."""
    pass


class DuplicateRecordError(CMSBaseException):
    """Raised on UNIQUE constraint conflicts (e.g. duplicate username/email)."""
    pass


class UnauthorizedAccessError(CMSBaseException):
    """Raised when a Doctor tries to access a patient not assigned to them."""
    pass


class AuthenticationError(CMSBaseException):
    """Raised on invalid login credentials."""
    pass
