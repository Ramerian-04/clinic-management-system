"""
utils/id_generator.py
Single shared function for generating IDs like DOC-0001, PAT-0027, etc.
Called from the service layer, AFTER validation passes, right before INSERT.

Because IDs are zero-padded to a fixed width, plain string ORDER BY DESC
gives the correct (numeric) ordering — no need to pull every row.
"""

from config.settings import ID_PAD_WIDTH
from db.connection import get_cursor


def generate_id(prefix: str, table: str, id_column: str) -> str:
    """
    Generates the next sequential ID for a given table.
    e.g. generate_id("PAT", "patients", "patient_id") -> "PAT-0001", then "PAT-0002", ...
    """
    cursor = get_cursor(dictionary=False)
    query = f"SELECT {id_column} FROM {table} ORDER BY {id_column} DESC LIMIT 1"
    cursor.execute(query)
    row = cursor.fetchone()
    cursor.close()

    if row is None:
        next_number = 1
    else:
        last_id = row[0]  # e.g. "PAT-0007"
        try:
            last_number = int(last_id.split("-")[-1])
        except (ValueError, IndexError):
            last_number = 0
        next_number = last_number + 1

    return f"{prefix}-{str(next_number).zfill(ID_PAD_WIDTH)}"
