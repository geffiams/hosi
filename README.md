# Hospital Management System - Pharmacy & Billing

A Flask-based web application for managing hospital pharmacy and billing operations.

## Features

### Pharmacy Module
- View all patients with status 'Pharmacy'
- Display prescribed medicines with dosage information
- Check stock availability for each medicine
- Dispense medicines with automatic stock deduction
- Validates sufficient stock before dispensing
- Updates patient status to 'Billing' after successful dispensing

### Billing Module
- View all patients with status 'Billing'
- Calculate total bill: Consultation Fee + Sum of Medicine Prices
- Display detailed bill breakdown
- Mark payments as completed
- Updates patient status to 'Completed' after payment

## Project Structure

```
hosi/
├── app.py                  # Main Flask application with routes
├── models.py              # Database models (Patient, Medicine, Consultation, Prescription)
├── templates/
│   ├── base.html         # Base template with navigation and styling
│   ├── index.html        # Home page
│   ├── pharmacy.html     # Pharmacy dispensing page
│   └── billing.html      # Billing and payment page
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## Database Models

### Patient
- id, name, age, gender, phone
- status: Registration → Consultation → Pharmacy → Billing → Completed
- Relationships: consultations, prescriptions

### Medicine
- id, name, description, price, stock
- Relationships: prescriptions

### Consultation
- id, patient_id, doctor_name, diagnosis, consultation_fee
- Linked to Patient

### Prescription
- id, patient_id, medicine_id, quantity, dosage, dispensed
- Links Patient to Medicine

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd hosi
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the application:
```bash
python app.py
```

5. Open your browser and navigate to:
```
http://localhost:5000
```

6. Initialize the database with sample data:
```
http://localhost:5000/init_db
```

## Usage

### Pharmacy Workflow

1. Navigate to the **Pharmacy** page
2. View patients waiting for medicine dispensing
3. Check prescribed medicines and stock availability
4. Click **Dispense Medicines** button (enabled only if stock is sufficient)
5. System will:
   - Deduct medicine quantities from stock
   - Mark prescriptions as dispensed
   - Update patient status to 'Billing'

### Billing Workflow

1. Navigate to the **Billing** page
2. View patients ready for payment
3. Review the bill summary:
   - Consultation fee
   - Individual medicine costs
   - Total amount
4. Click **Mark as Paid** button
5. System will update patient status to 'Completed'

## Sample Data

The `/init_db` route creates sample data including:
- 3 patients in different statuses
- 5 medicines with various stock levels
- Consultations with fees
- Prescriptions linking patients to medicines

## API Endpoints

- `GET /` - Home page
- `GET /pharmacy` - View pharmacy queue
- `POST /pharmacy/dispense/<patient_id>` - Dispense medicines
- `GET /billing` - View billing queue
- `POST /billing/mark_paid/<patient_id>` - Process payment
- `GET /init_db` - Initialize database with sample data

## Technologies Used

- **Flask** - Web framework
- **Flask-SQLAlchemy** - ORM for database operations
- **SQLite** - Database
- **HTML/CSS** - Frontend templates

## Development

The application uses SQLite for simplicity. For production, configure a different database in `app.py`:

```python
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://user:pass@localhost/dbname'
```

## License

MIT
