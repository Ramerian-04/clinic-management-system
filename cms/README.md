# Clinic Management System (CMS) — Phase 1

A terminal-based, Python OOP + MySQL clinic management system covering two
staff roles: **Doctor** and **Receptionist**. Built with a layered
architecture (models → repositories → services → cli) so Admin, Pharmacist,
and Lab Technician roles can be added later without rewriting existing code.

## Requirements

- Python 3.10+
- MySQL Server (running locally or reachable)
- `pip install -r requirements.txt`

## Setup

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure DB credentials**
   Edit `config/settings.py` and set `DB_HOST`, `DB_USER`, `DB_PASSWORD` to
   match your MySQL setup. (`DB_NAME` defaults to `clinic_db` and is created
   automatically by schema.sql.)

3. **Create the database and tables**
   ```bash
   mysql -u root -p < database/schema.sql
   ```
   This creates the `clinic_db` database and all 10 tables. Safe to re-run
   (`CREATE TABLE IF NOT EXISTS`).

4. **Seed test logins (optional but recommended)**
   ```bash
   mysql -u root -p clinic_db < seed_data.sql
   ```
   This gives you:
   - Doctor login: `dr.anu` / `doctor123`
   - Receptionist login: `recep.meera` / `recep123`
   - Two sample patients already assigned to the seeded doctor.

5. **Run the app**
   ```bash
   python main.py
   ```

## Project layout

```
cms/
├── main.py                 # entry point
├── config/settings.py      # DB credentials + constants (no logic)
├── db/connection.py        # the ONLY file that imports mysql.connector
├── database/schema.sql     # CREATE DATABASE + all CREATE TABLE statements
├── seed_data.sql           # sample doctor/receptionist/patient logins
├── models/                 # plain data classes (Person, Staff, Doctor, ...)
├── repositories/           # raw SQL per entity, no business logic
├── services/                # business rules (ownership checks, billing calc, auth)
├── cli/                    # console menus (I/O only, calls services)
└── utils/                  # exceptions, id_generator, validators, logger
```

## Design notes

- **Ownership rule**: a Doctor can only view/prescribe/order-tests for
  patients where `patient.assigned_doctor_id == doctor.id`. Enforced in
  `services/doctor_service.py`, not the CLI — so it can't be bypassed.
- **IDs**: auto-generated as `PREFIX-0001`, `PREFIX-0002`, ... via
  `utils/id_generator.py`, called from the service layer *after*
  validation passes and *right before* the INSERT.
- **Soft deletes only**: patients/staff are never hard-deleted
  (`is_active = FALSE`).
- **Passwords**: stored as SHA-256 hashes (`services/auth_service.py`),
  never plaintext.
- **Deferred to Phase 2** (see plan): Admin role, Pharmacist role +
  medicines catalog, Lab Technician role (splitting `lab_tests` into
  order + result tables). Nothing here needs to be rewritten to add them —
  only new tables/models/repositories/services/menus.

## Known limitation (by design, Phase 1)

Medicine and lab test prices are flat placeholder rates in
`ReceptionistService.generate_bill()` since there's no price catalog yet.
This is intentional — see plan §1 and §8.
