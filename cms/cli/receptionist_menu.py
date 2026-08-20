"""
cli/receptionist_menu.py
Console menu for a logged-in Receptionist. Pure I/O — all logic lives in
services/receptionist_service.py.
"""

from services.receptionist_service import ReceptionistService
from utils.exceptions import CMSBaseException


def show_receptionist_menu(receptionist):
    service = ReceptionistService(receptionist)

    MENU = """
--- Receptionist Menu ({name}) ---
1. Register new patient
2. Update patient
3. View patient
4. Search patients
5. Delete (deactivate) patient
6. Assign doctor to patient
7. List doctors
8. Book appointment
9. Cancel appointment
10. Reschedule appointment
11. Today's appointments
12. View doctor's schedule
13. Record lab result
14. Generate bill
15. Record payment
16. Print receipt
17. Logout
"""
    while True:
        print(MENU.format(name=receptionist.name))
        choice = input("Select an option: ").strip()
        try:
            if choice == "1":
                _register_patient(service)
            elif choice == "2":
                _update_patient(service)
            elif choice == "3":
                _view_patient(service)
            elif choice == "4":
                _search_patients(service)
            elif choice == "5":
                _delete_patient(service)
            elif choice == "6":
                _assign_doctor(service)
            elif choice == "7":
                _list_doctors(service)
            elif choice == "8":
                _book_appointment(service)
            elif choice == "9":
                _cancel_appointment(service)
            elif choice == "10":
                _reschedule_appointment(service)
            elif choice == "11":
                _todays_appointments(service)
            elif choice == "12":
                _doctor_schedule(service)
            elif choice == "13":
                _record_lab_result(service)
            elif choice == "14":
                _generate_bill(service)
            elif choice == "15":
                _record_payment(service)
            elif choice == "16":
                _print_receipt(service)
            elif choice == "17":
                print("Logged out.")
                break
            else:
                print("Invalid option.")
        except CMSBaseException as e:
            print(f"Error: {e}")


def _register_patient(service):
    data = {
        "name": input("Name: ").strip(),
        "phone": input("Phone: ").strip(),
        "email": input("Email (optional): ").strip() or None,
        "dob": input("DOB (YYYY-MM-DD, optional): ").strip() or None,
        "gender": input("Gender (M/F/Other): ").strip(),
        "blood_group": input("Blood group (optional): ").strip() or None,
        "address": input("Address (optional): ").strip() or None,
        "emergency_contact": input("Emergency contact (optional): ").strip() or None,
        "allergies": input("Allergies (optional): ").strip() or None,
        "assigned_doctor_id": input("Assigned doctor ID (optional): ").strip() or None,
    }
    patient = service.register_patient(data)
    print(f"Patient registered: {patient.id}")


def _update_patient(service):
    pid = input("Patient ID: ").strip()
    print("Leave blank to skip a field.")
    updates = {}
    for field in ["name", "phone", "email", "address", "blood_group", "allergies"]:
        value = input(f"{field}: ").strip()
        if value:
            updates[field] = value
    patient = service.update_patient(pid, updates)
    print(f"Patient {patient.id} updated.")


def _view_patient(service):
    pid = input("Patient ID: ").strip()
    p = service.get_patient(pid)
    print(f"{p.id} | {p.name} | {p.phone} | {p.email} | Doctor: {p.assigned_doctor_id}")


def _search_patients(service):
    name = input("Search by name (blank to skip): ").strip()
    filters = {"name": name} if name else {}
    results = service.search_patients(**filters)
    if not results:
        print("No matches.")
        return
    for p in results:
        print(f"  {p.id} | {p.name} | {p.phone}")


def _delete_patient(service):
    pid = input("Patient ID to deactivate: ").strip()
    service.delete_patient(pid)
    print(f"Patient {pid} deactivated.")


def _assign_doctor(service):
    pid = input("Patient ID: ").strip()
    did = input("Doctor ID: ").strip()
    service.assign_doctor(pid, did)
    print(f"Doctor {did} assigned to patient {pid}.")


def _list_doctors(service):
    spec = input("Filter by specialization (blank for all): ").strip() or None
    for d in service.list_doctors(spec):
        print(f"  {d.id} | {d.name} | {d.specialization} | Fee: {d.consultation_fee}")


def _book_appointment(service):
    pid = input("Patient ID: ").strip()
    did = input("Doctor ID: ").strip()
    date_str = input("Appointment date (YYYY-MM-DD): ").strip()
    time_slot = input("Time slot (e.g. 10:00 AM): ").strip()
    appt = service.book_appointment(pid, did, date_str, time_slot)
    print(f"Appointment booked: {appt.appointment_id}")


def _cancel_appointment(service):
    aid = input("Appointment ID: ").strip()
    service.cancel_appointment(aid)
    print(f"Appointment {aid} cancelled.")


def _reschedule_appointment(service):
    aid = input("Appointment ID: ").strip()
    new_date = input("New date (YYYY-MM-DD): ").strip()
    new_time = input("New time slot: ").strip()
    appt = service.reschedule_appointment(aid, new_date, new_time)
    print(f"Appointment {appt.appointment_id} rescheduled to {appt.appointment_date} {appt.time_slot}")


def _todays_appointments(service):
    appts = service.get_todays_appointments()
    if not appts:
        print("No appointments today.")
        return
    for a in appts:
        print(f"  {a.appointment_id} | Patient {a.patient_id} | Doctor {a.doctor_id} | {a.time_slot} | {a.status}")


def _doctor_schedule(service):
    did = input("Doctor ID: ").strip()
    appts = service.get_doctor_schedule(did)
    if not appts:
        print("No appointments for this doctor.")
        return
    for a in appts:
        print(f"  {a.appointment_id} | {a.appointment_date} {a.time_slot} | Patient {a.patient_id} | {a.status}")


def _record_lab_result(service):
    tid = input("Lab test ID: ").strip()
    result = input("Result data: ").strip()
    remarks = input("Remarks (optional): ").strip()
    service.record_lab_result(tid, result, remarks)
    print(f"Result recorded for lab test {tid}.")


def _generate_bill(service):
    pid = input("Patient ID: ").strip()
    bill = service.generate_bill(pid)
    print(f"Bill generated: {bill.bill_id} | Total: {bill.total_amount:.2f}")


def _record_payment(service):
    bid = input("Bill ID: ").strip()
    amount = float(input("Amount paid: ").strip())
    mode = input("Payment mode (CASH/CARD/UPI): ").strip() or "CASH"
    service.record_payment(bid, amount, mode)
    print(f"Payment recorded for bill {bid}.")


def _print_receipt(service):
    bid = input("Bill ID: ").strip()
    print(service.print_receipt(bid))
