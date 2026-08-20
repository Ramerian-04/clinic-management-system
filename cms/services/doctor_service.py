"""
services/doctor_service.py
Business rules for everything a Doctor can do. All patient-facing methods
enforce the ownership rule: a doctor may only act on patients where
patient.assigned_doctor_id == doctor.id. This is enforced HERE, not hidden
in the CLI menu, so it can never be bypassed by another entry point.
"""

from datetime import date

from models.patient import Patient
from models.consultation_record import ConsultationRecord
from models.prescription import Prescription, PrescriptionItem
from models.lab_test import LabTest

from repositories import patient_repository, consultation_repository
from repositories import prescription_repository, lab_repository

from utils.id_generator import generate_id
from utils.exceptions import UnauthorizedAccessError, ValidationError
from config import settings


class DoctorService:
    def __init__(self, doctor):
        self.doctor = doctor

    # ---------- ownership ----------
    def _assert_owns(self, patient: Patient) -> None:
        if patient.assigned_doctor_id != self.doctor.id:
            raise UnauthorizedAccessError(
                f"Doctor {self.doctor.id} is not assigned to patient {patient.id}."
            )

    def get_my_patients(self) -> list[Patient]:
        return patient_repository.get_patients_by_doctor(self.doctor.id)

    def view_patient(self, patient_id: str) -> Patient:
        patient = patient_repository.get_patient_by_id(patient_id)
        self._assert_owns(patient)
        return patient

    # ---------- lab tests ----------
    def order_lab_test(self, patient_id: str, test_type: str) -> LabTest:
        patient = self.view_patient(patient_id)  # also enforces ownership
        if not test_type:
            raise ValidationError("test_type is required.")
        test_id = generate_id(settings.ID_PREFIX_LAB_TEST, settings.TABLE_LAB_TESTS, "test_id")
        test = LabTest(test_id, patient.id, self.doctor.id, test_type, date.today())
        lab_repository.insert_lab_test(test)
        return test

    def view_lab_results(self, patient_id: str) -> list[LabTest]:
        patient = self.view_patient(patient_id)
        return lab_repository.get_lab_tests_for_patient(patient.id)

    # ---------- prescriptions ----------
    def prescribe_medicine(self, patient_id: str, items: list[dict]) -> Prescription:
        """
        items: list of dicts like
          {"medicine_name": "Paracetamol", "dosage": "500mg", "duration_days": 5, "instructions": "After food"}
        """
        patient = self.view_patient(patient_id)
        if not items:
            raise ValidationError("A prescription needs at least one medicine item.")

        prescription_id = generate_id(settings.ID_PREFIX_PRESCRIPTION, settings.TABLE_PRESCRIPTIONS,
                                       "prescription_id")
        prescription = Prescription(prescription_id, patient.id, self.doctor.id, date.today())
        prescription_repository.insert_prescription(prescription)

        for raw in items:
            if not raw.get("medicine_name"):
                raise ValidationError("Each prescription item needs a medicine_name.")
            item_id = generate_id(settings.ID_PREFIX_PRESCRIPTION_ITEM,
                                   settings.TABLE_PRESCRIPTION_ITEMS, "item_id")
            item = PrescriptionItem(
                item_id, prescription_id, raw["medicine_name"],
                dosage=raw.get("dosage"), duration_days=raw.get("duration_days"),
                instructions=raw.get("instructions"),
            )
            prescription_repository.insert_prescription_item(item)
            prescription.items.append(item)

        return prescription

    # ---------- consultation ----------
    def add_consultation_note(self, patient_id: str, diagnosis: str, notes: str = "") -> ConsultationRecord:
        patient = self.view_patient(patient_id)
        if not diagnosis:
            raise ValidationError("diagnosis is required.")
        record_id = generate_id(settings.ID_PREFIX_RECORD, settings.TABLE_CONSULTATION_RECORDS, "record_id")
        record = ConsultationRecord(record_id, patient.id, self.doctor.id, date.today(), diagnosis, notes)
        consultation_repository.insert_consultation_record(record)
        return record

    # ---------- summary ----------
    def print_patient_summary(self, patient_id: str) -> str:
        patient = self.view_patient(patient_id)
        records = consultation_repository.get_records_for_patient(patient.id)
        prescriptions = prescription_repository.get_prescriptions_for_patient(patient.id)
        lab_tests = lab_repository.get_lab_tests_for_patient(patient.id)

        lines = [f"=== Patient Summary: {patient.name} ({patient.id}) ===", ""]

        lines.append("-- Consultation History --")
        for r in records:
            lines.append(f"[{r.visit_date}] Diagnosis: {r.diagnosis} | Notes: {r.notes or '-'}")
        if not records:
            lines.append("(none)")

        lines.append("")
        lines.append("-- Prescriptions --")
        for p in prescriptions:
            lines.append(f"[{p.date_issued}] Prescription {p.prescription_id} ({p.status})")
            for item in p.items:
                lines.append(f"   - {item.medicine_name} | {item.dosage} | {item.duration_days} days | {item.instructions or '-'}")
        if not prescriptions:
            lines.append("(none)")

        lines.append("")
        lines.append("-- Lab Tests --")
        for t in lab_tests:
            lines.append(f"[{t.ordered_date}] {t.test_type} - {t.status}"
                         + (f" | Result: {t.result_data}" if t.result_data else ""))
        if not lab_tests:
            lines.append("(none)")

        return "\n".join(lines)
