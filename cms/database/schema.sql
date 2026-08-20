-- ============================================================
-- Clinic Management System — Phase 1 Schema
-- Run this ONCE before starting the app:
--   mysql -u root -p < database/schema.sql
-- ============================================================

CREATE DATABASE IF NOT EXISTS clinic_db;
USE clinic_db;

-- 1. Doctors
CREATE TABLE IF NOT EXISTS doctors (
    doctor_id         VARCHAR(15) PRIMARY KEY,
    name              VARCHAR(100) NOT NULL,
    phone             VARCHAR(15),
    email             VARCHAR(100) UNIQUE,
    username          VARCHAR(50) UNIQUE NOT NULL,
    password_hash     VARCHAR(255) NOT NULL,
    specialization    VARCHAR(100),
    qualification     VARCHAR(100),
    license_number    VARCHAR(50),
    consultation_fee  DECIMAL(10,2),
    date_joined       DATE,
    is_active         BOOLEAN DEFAULT TRUE
) ENGINE=InnoDB;

-- 2. Receptionists
CREATE TABLE IF NOT EXISTS receptionists (
    receptionist_id   VARCHAR(15) PRIMARY KEY,
    name              VARCHAR(100) NOT NULL,
    phone             VARCHAR(15),
    email             VARCHAR(100) UNIQUE,
    username          VARCHAR(50) UNIQUE NOT NULL,
    password_hash     VARCHAR(255) NOT NULL,
    shift_timing      VARCHAR(50),
    date_joined       DATE,
    is_active         BOOLEAN DEFAULT TRUE
) ENGINE=InnoDB;

-- 3. Patients
CREATE TABLE IF NOT EXISTS patients (
    patient_id           VARCHAR(15) PRIMARY KEY,
    name                 VARCHAR(100) NOT NULL,
    phone                VARCHAR(15),
    email                VARCHAR(100),
    dob                  DATE,
    gender               ENUM('M','F','Other'),
    blood_group          VARCHAR(5),
    address              TEXT,
    emergency_contact    VARCHAR(15),
    allergies            TEXT,
    assigned_doctor_id   VARCHAR(15),
    registered_on        DATE,
    is_active            BOOLEAN DEFAULT TRUE,
    FOREIGN KEY (assigned_doctor_id) REFERENCES doctors(doctor_id)
) ENGINE=InnoDB;

-- 4. Appointments
CREATE TABLE IF NOT EXISTS appointments (
    appointment_id     VARCHAR(15) PRIMARY KEY,
    patient_id         VARCHAR(15) NOT NULL,
    doctor_id          VARCHAR(15) NOT NULL,
    appointment_date   DATE,
    time_slot          VARCHAR(20),
    status             ENUM('SCHEDULED','COMPLETED','CANCELLED') DEFAULT 'SCHEDULED',
    created_by         VARCHAR(15),
    FOREIGN KEY (patient_id) REFERENCES patients(patient_id),
    FOREIGN KEY (doctor_id) REFERENCES doctors(doctor_id),
    FOREIGN KEY (created_by) REFERENCES receptionists(receptionist_id)
) ENGINE=InnoDB;

-- 5. Consultation Records
CREATE TABLE IF NOT EXISTS consultation_records (
    record_id     VARCHAR(15) PRIMARY KEY,
    patient_id    VARCHAR(15) NOT NULL,
    doctor_id     VARCHAR(15) NOT NULL,
    visit_date    DATE,
    diagnosis     TEXT,
    notes         TEXT,
    FOREIGN KEY (patient_id) REFERENCES patients(patient_id),
    FOREIGN KEY (doctor_id) REFERENCES doctors(doctor_id)
) ENGINE=InnoDB;

-- 6. Prescriptions
CREATE TABLE IF NOT EXISTS prescriptions (
    prescription_id   VARCHAR(15) PRIMARY KEY,
    patient_id        VARCHAR(15) NOT NULL,
    doctor_id         VARCHAR(15) NOT NULL,
    date_issued       DATE,
    status            ENUM('PENDING','DISPENSED') DEFAULT 'PENDING',
    FOREIGN KEY (patient_id) REFERENCES patients(patient_id),
    FOREIGN KEY (doctor_id) REFERENCES doctors(doctor_id)
) ENGINE=InnoDB;

-- 7. Prescription Items (medicine stored as text — no catalog yet, Phase 2 will
--    add a medicines table and swap medicine_name -> medicine_id)
CREATE TABLE IF NOT EXISTS prescription_items (
    item_id          VARCHAR(15) PRIMARY KEY,
    prescription_id  VARCHAR(15) NOT NULL,
    medicine_name    VARCHAR(150) NOT NULL,
    dosage           VARCHAR(50),
    duration_days    INT,
    instructions     TEXT,
    FOREIGN KEY (prescription_id) REFERENCES prescriptions(prescription_id)
) ENGINE=InnoDB;

-- 8. Lab Tests (order + result combined — Phase 2 will split into order table
--    + lab_test_results table once a Lab Technician role exists)
CREATE TABLE IF NOT EXISTS lab_tests (
    test_id        VARCHAR(15) PRIMARY KEY,
    patient_id     VARCHAR(15) NOT NULL,
    doctor_id      VARCHAR(15) NOT NULL,
    test_type      VARCHAR(100),
    ordered_date   DATE,
    status         ENUM('ORDERED','COMPLETED') DEFAULT 'ORDERED',
    result_data    TEXT,
    remarks        TEXT,
    result_date    DATE,
    FOREIGN KEY (patient_id) REFERENCES patients(patient_id),
    FOREIGN KEY (doctor_id) REFERENCES doctors(doctor_id)
) ENGINE=InnoDB;

-- 9. Bills
CREATE TABLE IF NOT EXISTS bills (
    bill_id          VARCHAR(15) PRIMARY KEY,
    patient_id       VARCHAR(15) NOT NULL,
    bill_date        DATE,
    total_amount     DECIMAL(10,2),
    payment_status   ENUM('UNPAID','PAID','PARTIAL') DEFAULT 'UNPAID',
    generated_by     VARCHAR(15),
    FOREIGN KEY (patient_id) REFERENCES patients(patient_id),
    FOREIGN KEY (generated_by) REFERENCES receptionists(receptionist_id)
) ENGINE=InnoDB;

-- 10. Bill Items
CREATE TABLE IF NOT EXISTS bill_items (
    bill_item_id   VARCHAR(15) PRIMARY KEY,
    bill_id        VARCHAR(15) NOT NULL,
    description    VARCHAR(200),
    amount         DECIMAL(10,2),
    FOREIGN KEY (bill_id) REFERENCES bills(bill_id)
) ENGINE=InnoDB;
