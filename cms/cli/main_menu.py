"""
cli/main_menu.py
Login prompt + role-based routing. This is what main.py calls.
"""

import getpass

from services.auth_service import login
from utils.exceptions import AuthenticationError, CMSBaseException
from utils.logger import get_logger
from config.settings import APP_NAME

logger = get_logger(__name__)


def run():
    print(f"\n{'=' * 50}\n{APP_NAME}\n{'=' * 50}")
    while True:
        print("\n1. Login")
        print("2. Exit")
        choice = input("Select an option: ").strip()

        if choice == "1":
            _handle_login()
        elif choice == "2":
            print("Goodbye.")
            break
        else:
            print("Invalid option. Try again.")


def _handle_login():
    username = input("Username: ").strip()
    password = getpass.getpass("Password: ")

    try:
        user, role = login(username, password)
    except AuthenticationError as e:
        print(f"Login failed: {e}")
        return
    except CMSBaseException as e:
        print(f"Error: {e}")
        return

    print(f"\nWelcome, {user.name} ({role})")
    logger.info(f"{role} '{user.username}' logged in.")

    if role == "Doctor":
        from cli.doctor_menu import show_doctor_menu
        show_doctor_menu(user)
    elif role == "Receptionist":
        from cli.receptionist_menu import show_receptionist_menu
        show_receptionist_menu(user)
