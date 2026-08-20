"""
cli/doctor_menu.py
Console menu for a logged-in Doctor. Pure I/O — all logic lives in
services/doctor_service.py.
"""

from services.doctor_service import DoctorService
from utils.exceptions import CMSBaseException


def show_doctor_menu(doctor):
    service = DoctorService(doctor)

    MENU = """
--- Doctor Menu ({name}) ---
1. View my patients
2. View a patient (full detail)
3. Order a lab test
4. View lab results for a patient
5. Prescribe medicine
6. Add consultation note
7. Print patient summary
8. Logout
"""
    while True:
        print(MENU.format(name=doctor.name))
        choice = input("Select an option: ").strip()
        try:
            if choice == "1":
                _view_my_patients(service)
            elif choice == "2":
                _view_patient(service)
            elif choice == "3":
                _order_lab_test(service)
            elif choice == "4":
                _view_lab_results(service)
            elif choice == "5":
                _prescribe_medicine(service)
            elif choice == "6":
                _add_consultation_note(service)
            elif choice == "7":
                _print_summary(service)
            elif choice == "8":
                print("Logged out.")
                break
            else:
                print("Invalid option.")
        except CMSBaseException as e:
            print(f"Error: {e}")


def _view_my_patients(service):
    patients = service.get_my_patients()
    if not patients:
        print("No patients assigned to you yet.")
        return
    for p in patients:
        print(f"  {p.id} | {p.name} | {p.phone} | DOB: {p.dob}")


def _view_patient(service):
    pid = input("Patient ID: ").strip()
    p = service.view_patient(pid)
    print(f"\n{p.id} | {p.name} | {p.phone} | {p.email}")
    print(f"DOB: {p.dob} | Gender: {p.gender} | Blood group: {p.blood_group}")
    print(f"Allergies: {p.allergies or '-'} | Emergency contact: {p.emergency_contact}")


def _order_lab_test(service):
    pid = input("Patient ID: ").strip()
    test_type = input("Test type (e.g. Blood Test, X-Ray): ").strip()
    test = service.order_lab_test(pid, test_type)
    print(f"Lab test ordered: {test.test_id} ({test.test_type})")


def _view_lab_results(service):
    pid = input("Patient ID: ").strip()
    tests = service.view_lab_results(pid)
    if not tests:
        print("No lab tests found for this patient.")
        return
    for t in tests:
        result = f" | Result: {t.result_data}" if t.result_data else ""
        print(f"  {t.test_id} | {t.test_type} | {t.status}{result}")


def _prescribe_medicine(service):
    pid = input("Patient ID: ").strip()
    items = []
    print("Enter medicines (leave name blank to finish):")
    while True:
        name = input("  Medicine name: ").strip()
        if not name:
            break
        dosage = input("  Dosage (e.g. 500mg): ").strip()
        duration = input("  Duration (days): ").strip()
        instructions = input("  Instructions: ").strip()
        items.append({
            "medicine_name": name,
            "dosage": dosage,
            "duration_days": int(duration) if duration.isdigit() else None,
            "instructions": instructions,
        })
    prescription = service.prescribe_medicine(pid, items)
    print(f"Prescription created: {prescription.prescription_id} ({len(prescription.items)} item(s))")


def _add_consultation_note(service):
    pid = input("Patient ID: ").strip()
    diagnosis = input("Diagnosis: ").strip()
    notes = input("Notes: ").strip()
    record = service.add_consultation_note(pid, diagnosis, notes)
    print(f"Consultation note added: {record.record_id}")


def _print_summary(service):
    pid = input("Patient ID: ").strip()
    print(service.print_patient_summary(pid))
