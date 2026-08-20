-- ============================================================
-- Sample staff logins for testing (no Admin module yet)
-- Run AFTER schema.sql:
--   mysql -u root -p clinic_db < seed_data.sql
--
-- Login credentials created below:
--   Doctor:       username=dr.anu       password=doctor123
--   Receptionist: username=recep.meera  password=recep123
-- (password_hash values are sha256 of the plaintext above, matching
--  utils/auth_service.hash_password)
-- ============================================================

USE clinic_db;

INSERT INTO doctors
    (doctor_id, name, phone, email, username, password_hash, specialization,
     qualification, license_number, consultation_fee, date_joined, is_active)
VALUES
    ('DOC-0001', 'Dr. Anu Krishnan', '9876543210', 'anu.k@clinic.com', 'dr.anu',
     'f348d5628621f3d8f59c8cabda0f8eb0aa7e0514a90be7571020b1336f26c113',
     'General Medicine', 'MBBS, MD', 'KL-MED-1234', 500.00, CURDATE(), TRUE);

INSERT INTO receptionists
    (receptionist_id, name, phone, email, username, password_hash, shift_timing,
     date_joined, is_active)
VALUES
    ('REC-0001', 'Meera Nair', '9876500000', 'meera.n@clinic.com', 'recep.meera',
     '5d37ed314cf2b5c8462b52b12cd512e2ac4a180e75598da4f12bfb0dea6d0a67',
     'Morning (9AM-5PM)', CURDATE(), TRUE);

-- A couple of sample patients so you have something to work with immediately
INSERT INTO patients
    (patient_id, name, phone, email, dob, gender, blood_group, address,
     emergency_contact, allergies, assigned_doctor_id, registered_on, is_active)
VALUES
    ('PAT-0001', 'Ravi Kumar', '9998887770', 'ravi.k@example.com', '1990-05-14', 'M',
     'O+', 'Kollam, Kerala', '9998887771', 'None', 'DOC-0001', CURDATE(), TRUE),
    ('PAT-0002', 'Divya Menon', '9998887772', 'divya.m@example.com', '1995-11-02', 'F',
     'B+', 'Trivandrum, Kerala', '9998887773', 'Penicillin', 'DOC-0001', CURDATE(), TRUE);
