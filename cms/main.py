"""
main.py
Entry point. Run this after schema.sql and seed_data.sql have been applied.

    python main.py
"""

from cli.main_menu import run
from utils.exceptions import CMSBaseException

if __name__ == "__main__":
    try:
        run()
    except CMSBaseException as e:
        print(f"Fatal error: {e}")
    except KeyboardInterrupt:
        print("\nInterrupted. Goodbye.")
