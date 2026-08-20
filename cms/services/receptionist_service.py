"""
services/receptionist_service.py
Business rules for everything a Receptionist can do.
"""

from datetime import date

from models.patient import Patient
from models.appointment import Appointment
from models.bill import Bill, BillItem

from repositories import patient_repository, appointment_repository
from repositories import doctor_repository, lab_repository, billing_repository
from repositories import prescription_repository

from utils.id_generator import generate_id
from utils.validators import (
    validate_required_fields, validate_phone, validate_email, validate_gender
)
from utils.exceptions import ValidationError
from config import settings


class ReceptionistService:
    def __init__(self, receptionist):
        self.receptionist = receptionist

    # ---------- Patient CRUD ----------
    def register_patient(self, patient_data: dict) -> Patient:
        # Validate FIRST, generate ID only after validation passes (rule #2)
        validate_required_fields(patient_data, ["name", "phone", "gender"])
        validate_phone(patient_data.get("phone"))
        validate_email(patient_data.get("email"))
        validate_gender(patient_data.get("gender"))

        patient_id = generate_id(settings.ID_PREFIX_PATIENT, settings.TABLE_PATIENTS, "patient_id")
        patient = Patient(
            patient_id=patient_id,
            name=patient_data["name"],
            phone=patient_data.get("phone"),
            email=patient_data.get("email"),
            dob=patient_data.get("dob"),
            gender=patient_data.get("gender"),
            blood_group=patient_data.get("blood_group"),
            address=patient_data.get("address"),
            emergency_contact=patient_data.get("emergency_contact"),
            allergies=patient_data.get("allergies"),
            assigned_doctor_id=patient_data.get("assigned_doctor_id"),
            registered_on=date.today(),
        )
        patient_repository.insert_patient(patient)
        return patient

    def update_patient(self, patient_id: str, updates: dict) -> Patient:
        if "phone" in updates:
            validate_phone(updates["phone"])
        if "email" in updates:
            validate_email(updates["email"])
        if "gender" in updates:
            validate_gender(updates["gender"])
        patient_repository.update_patient(patient_id, updates)
        return patient_repository.get_patient_by_id(patient_id)

    def get_patient(self, patient_id: str) -> Patient:
        return patient_repository.get_patient_by_id(patient_id)

    def delete_patient(self, patient_id: str) -> bool:
        patient_repository.soft_delete_patient(patient_id)  # never a hard delete (rule #3)
        return True

    def search_patients(self, **filters) -> list[Patient]:
        return patient_repository.search_patients(**filters)

    # ---------- Doctor assignment ----------
    def assign_doctor(self, patient_id: str, doctor_id: str) -> None:
        doctor_repository.get_doctor_by_id(doctor_id)  # raises RecordNotFoundError if invalid
        patient_repository.update_patient(patient_id, {"assigned_doctor_id": doctor_id})

    def list_doctors(self, specialization: str = None):
        return doctor_repository.list_doctors(specialization)

    # ---------- Appointments ----------
    def book_appointment(self, patient_id: str, doctor_id: str, appointment_date, time_slot) -> Appointment:
        patient_repository.get_patient_by_id(patient_id)
        doctor_repository.get_doctor_by_id(doctor_id)
        appointment_id = generate_id(settings.ID_PREFIX_APPOINTMENT, settings.TABLE_APPOINTMENTS,
                                      "appointment_id")
        appointment = Appointment(appointment_id, patient_id, doctor_id, appointment_date,
                                   time_slot, status="SCHEDULED", created_by=self.receptionist.id)
        appointment_repository.insert_appointment(appointment)
        return appointment

    def cancel_appointment(self, appointment_id: str) -> None:
        appointment_repository.update_appointment_status(appointment_id, "CANCELLED")

    def reschedule_appointment(self, appointment_id: str, new_date, new_time) -> Appointment:
        appointment_repository.reschedule_appointment(appointment_id, new_date, new_time)
        return appointment_repository.get_appointment_by_id(appointment_id)

    def get_todays_appointments(self) -> list[Appointment]:
        return appointment_repository.get_appointments_for_date(date.today())

    def get_doctor_schedule(self, doctor_id: str) -> list[Appointment]:
        return appointment_repository.get_appointments_for_doctor(doctor_id)

    # ---------- Lab (stand-in for Lab Technician role until Phase 2) ----------
    def record_lab_result(self, test_id: str, result_data: str, remarks: str = "") -> None:
        lab_repository.record_result(test_id, result_data, remarks, date.today())

    # ---------- Billing ----------
    def generate_bill(self, patient_id: str, appointment_id: str = None) -> Bill:
        patient = patient_repository.get_patient_by_id(patient_id)
        bill_id = generate_id(settings.ID_PREFIX_BILL, settings.TABLE_BILLS, "bill_id")
        bill = Bill(bill_id, patient.id, date.today(), total_amount=0.0,
                    payment_status="UNPAID", generated_by=self.receptionist.id)
        billing_repository.insert_bill(bill)

        total = 0.0

        # consultation fee, if the assigned doctor has one set
        if patient.assigned_doctor_id:
            doctor = doctor_repository.get_doctor_by_id(patient.assigned_doctor_id)
            if doctor.consultation_fee:
                fee = float(doctor.consultation_fee)
                self._add_bill_item(bill, "Consultation fee", fee)
                total += fee

        # lab test charges — flat placeholder rate per completed test (no price catalog yet)
        LAB_TEST_FLAT_RATE = 300.0
        for test in lab_repository.get_lab_tests_for_patient(patient.id):
            if test.status == "COMPLETED":
                self._add_bill_item(bill, f"Lab test: {test.test_type}", LAB_TEST_FLAT_RATE)
                total += LAB_TEST_FLAT_RATE

        # prescription placeholder charge per item (no medicine price catalog yet, see plan §1)
        MEDICINE_FLAT_RATE = 50.0
        for prescription in prescription_repository.get_prescriptions_for_patient(patient.id):
            for item in prescription.items:
                self._add_bill_item(bill, f"Medicine: {item.medicine_name}", MEDICINE_FLAT_RATE)
                total += MEDICINE_FLAT_RATE

        billing_repository.update_bill_total(bill_id, total)  # rule #5: computed, never typed in
        bill.total_amount = total
        return bill

    def _add_bill_item(self, bill: Bill, description: str, amount: float) -> None:
        item_id = generate_id(settings.ID_PREFIX_BILL_ITEM, settings.TABLE_BILL_ITEMS, "bill_item_id")
        item = BillItem(item_id, bill.bill_id, description, amount)
        billing_repository.insert_bill_item(item)
        bill.items.append(item)

    def record_payment(self, bill_id: str, amount: float, mode: str = "CASH") -> None:
        bill = billing_repository.get_bill_by_id(bill_id)
        if amount >= bill.total_amount:
            billing_repository.update_payment_status(bill_id, "PAID")
        elif amount > 0:
            billing_repository.update_payment_status(bill_id, "PARTIAL")
        else:
            raise ValidationError("Payment amount must be greater than zero.")

    def print_receipt(self, bill_id: str) -> str:
        bill = billing_repository.get_bill_by_id(bill_id)
        lines = [f"=== Receipt: {bill.bill_id} ===", f"Patient: {bill.patient_id}",
                 f"Date: {bill.bill_date}", ""]
        for item in bill.items:
            lines.append(f"  {item.description:<35} {item.amount:>10.2f}")
        lines.append("-" * 48)
        lines.append(f"  {'TOTAL':<35} {bill.total_amount:>10.2f}")
        lines.append(f"  Status: {bill.payment_status}")
        return "\n".join(lines)
