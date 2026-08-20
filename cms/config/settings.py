"""
config/settings.py
Plain constants only — no logic, no DB driver imports here.
Edit DB_* values to match your local MySQL setup.
"""

# ---------------- Database connection ----------------
import os

from dotenv import load_dotenv

load_dotenv()  # reads .env in the project root, if present

# ---------------- Database connection ----------------
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_NAME = os.getenv("DB_NAME", "clinic_db")


# ---------------- ID prefixes ----------------
ID_PREFIX_DOCTOR = "DOC"
ID_PREFIX_RECEPTIONIST = "REC"
ID_PREFIX_PATIENT = "PAT"
ID_PREFIX_APPOINTMENT = "APT"
ID_PREFIX_RECORD = "CON"          # consultation record
ID_PREFIX_PRESCRIPTION = "PRE"
ID_PREFIX_PRESCRIPTION_ITEM = "PIT"
ID_PREFIX_LAB_TEST = "LAB"
ID_PREFIX_BILL = "BIL"
ID_PREFIX_BILL_ITEM = "BIT"

ID_PAD_WIDTH = 4   # DOC-0001, PAT-0027, etc.

# ---------------- Table names (single source of truth) ----------------
TABLE_DOCTORS = "doctors"
TABLE_RECEPTIONISTS = "receptionists"
TABLE_PATIENTS = "patients"
TABLE_APPOINTMENTS = "appointments"
TABLE_CONSULTATION_RECORDS = "consultation_records"
TABLE_PRESCRIPTIONS = "prescriptions"
TABLE_PRESCRIPTION_ITEMS = "prescription_items"
TABLE_LAB_TESTS = "lab_tests"
TABLE_BILLS = "bills"
TABLE_BILL_ITEMS = "bill_items"

# ---------------- Formats ----------------
DATE_FORMAT = "%Y-%m-%d"

# ---------------- Misc ----------------
APP_NAME = "Clinic Management System"
