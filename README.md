# Hospital Management System - Database Models

A comprehensive Flask-SQLAlchemy database schema for a hospital management system.

## Models Overview

### User Model
- **Fields**: username, email, password_hash, role, first_name, last_name
- **Roles**: admin, doctor, nurse, receptionist
- **Features**: Password hashing with werkzeug security

### Patient Model
- **Fields**: first_name, last_name, date_of_birth, gender, phone, email, address
- **Emergency Contact**: name and phone
- **Relationships**: Has many visits

### Visit Model
- **Fields**: patient_id, doctor_id, status, chief_complaint, notes, diagnosis
- **Status Options**: 'Checked In', 'Triaged', 'Doctor Seen', 'Completed'
- **Relationships**: Belongs to patient and doctor, has vitals, prescriptions, and bill

### Vitals Model
- **Fields**: blood_pressure, heart_rate, temperature, respiratory_rate, oxygen_saturation, weight, height
- **Relationships**: Belongs to one visit

### Medicine Model
- **Fields**: name, description, stock, price, unit, manufacturer, expiry_date
- **Features**: Inventory tracking with stock levels

### Prescription Model
- **Fields**: visit_id, medicine_id, quantity, dosage, duration, instructions, dispensed
- **Relationships**: Belongs to visit and medicine

### Bill Model
- **Fields**: visit_id, consultation_fee, medicine_cost, lab_tests_cost, other_charges
- **Features**: Auto-calculation of total, payment status tracking
- **Payment Status**: 'Pending', 'Partial', 'Paid'

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Seed the Database

Run the seed script to create tables and populate initial data:

```bash
python seed.py
```

This will create:
- **1 user per role** (4 users total)
- **5 sample medicines** with inventory

### 3. Run the Application

```bash
python app.py
```

The API will be available at `http://localhost:5000`

## Default User Credentials

| Role | Username | Password |
|------|----------|----------|
| Admin | admin | admin123 |
| Doctor | dr_smith | doctor123 |
| Nurse | nurse_jane | nurse123 |
| Receptionist | receptionist | reception123 |

## Sample Medicines

1. Paracetamol 500mg - Stock: 500, Price: $0.50
2. Amoxicillin 500mg - Stock: 300, Price: $1.25
3. Ibuprofen 400mg - Stock: 450, Price: $0.75
4. Cetirizine 10mg - Stock: 200, Price: $0.60
5. Omeprazole 20mg - Stock: 250, Price: $1.50

## API Endpoints (Sample)

- `GET /` - API information
- `GET /api/users` - List all users
- `GET /api/medicines` - List all medicines

## Database Schema Highlights

### Relationships
- **One-to-Many**: Patient → Visits, Visit → Prescriptions
- **One-to-One**: Visit → Vitals, Visit → Bill
- **Many-to-One**: Visit → Doctor (User), Prescription → Medicine

### Cascade Deletes
- Deleting a patient removes all their visits
- Deleting a visit removes associated vitals, prescriptions, and bills

## Usage Example

```python
from flask import Flask
from models import db, Patient, Visit, Medicine
from datetime import date

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hospital.db'
db.init_app(app)

with app.app_context():
    # Create a new patient
    patient = Patient(
        first_name='John',
        last_name='Doe',
        date_of_birth=date(1990, 1, 1),
        phone='555-0123'
    )
    db.session.add(patient)
    db.session.commit()

    # Create a visit for the patient
    visit = Visit(
        patient_id=patient.id,
        status='Checked In',
        chief_complaint='Fever and headache'
    )
    db.session.add(visit)
    db.session.commit()
```

## Notes

- All timestamps are in UTC
- Passwords are hashed using werkzeug.security
- The database file is `hospital.db` (SQLite)
- Change the SECRET_KEY in production environments
