from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from models import db, Patient, Medicine, Consultation, Prescription
from datetime import datetime
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hospital.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your-secret-key-here'

db.init_app(app)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/pharmacy')
def pharmacy():
    """Display all patients with status 'Pharmacy'"""
    patients = Patient.query.filter_by(status='Pharmacy').all()

    # Get prescriptions for each patient with medicine details
    patient_data = []
    for patient in patients:
        prescriptions = Prescription.query.filter_by(
            patient_id=patient.id,
            dispensed=False
        ).all()

        prescription_details = []
        for prescription in prescriptions:
            medicine = Medicine.query.get(prescription.medicine_id)
            prescription_details.append({
                'id': prescription.id,
                'medicine_name': medicine.name,
                'quantity': prescription.quantity,
                'dosage': prescription.dosage,
                'stock': medicine.stock,
                'sufficient_stock': medicine.stock >= prescription.quantity
            })

        patient_data.append({
            'patient': patient,
            'prescriptions': prescription_details
        })

    return render_template('pharmacy.html', patient_data=patient_data)


@app.route('/pharmacy/dispense/<int:patient_id>', methods=['POST'])
def dispense_medicine(patient_id):
    """Dispense medicine to patient and update status to Billing"""
    try:
        patient = Patient.query.get_or_404(patient_id)

        if patient.status != 'Pharmacy':
            flash('Patient is not in Pharmacy status', 'error')
            return redirect(url_for('pharmacy'))

        # Get all undispensed prescriptions for this patient
        prescriptions = Prescription.query.filter_by(
            patient_id=patient_id,
            dispensed=False
        ).all()

        if not prescriptions:
            flash('No prescriptions found for this patient', 'error')
            return redirect(url_for('pharmacy'))

        # Check stock for all medicines first
        insufficient_stock = []
        for prescription in prescriptions:
            medicine = Medicine.query.get(prescription.medicine_id)
            if medicine.stock < prescription.quantity:
                insufficient_stock.append({
                    'name': medicine.name,
                    'required': prescription.quantity,
                    'available': medicine.stock
                })

        if insufficient_stock:
            error_msg = 'Insufficient stock for: '
            error_msg += ', '.join([
                f"{item['name']} (need {item['required']}, have {item['available']})"
                for item in insufficient_stock
            ])
            flash(error_msg, 'error')
            return redirect(url_for('pharmacy'))

        # Deduct stock and mark as dispensed
        for prescription in prescriptions:
            medicine = Medicine.query.get(prescription.medicine_id)
            medicine.stock -= prescription.quantity
            prescription.dispensed = True

        # Update patient status to Billing
        patient.status = 'Billing'
        patient.updated_at = datetime.utcnow()

        db.session.commit()
        flash(f'Medicine dispensed successfully for {patient.name}. Patient moved to Billing.', 'success')

    except Exception as e:
        db.session.rollback()
        flash(f'Error dispensing medicine: {str(e)}', 'error')

    return redirect(url_for('pharmacy'))


@app.route('/billing')
def billing():
    """Display all patients with status 'Billing'"""
    patients = Patient.query.filter_by(status='Billing').all()

    patient_data = []
    for patient in patients:
        # Get consultation fee
        consultation = Consultation.query.filter_by(patient_id=patient.id).first()
        consultation_fee = consultation.consultation_fee if consultation else 0.0

        # Get dispensed prescriptions and calculate medicine costs
        prescriptions = Prescription.query.filter_by(
            patient_id=patient.id,
            dispensed=True
        ).all()

        medicine_details = []
        medicine_total = 0.0

        for prescription in prescriptions:
            medicine = Medicine.query.get(prescription.medicine_id)
            item_total = medicine.price * prescription.quantity
            medicine_total += item_total

            medicine_details.append({
                'medicine_name': medicine.name,
                'quantity': prescription.quantity,
                'unit_price': medicine.price,
                'total': item_total
            })

        total_bill = consultation_fee + medicine_total

        patient_data.append({
            'patient': patient,
            'consultation_fee': consultation_fee,
            'medicines': medicine_details,
            'medicine_total': medicine_total,
            'total_bill': total_bill
        })

    return render_template('billing.html', patient_data=patient_data)


@app.route('/billing/mark_paid/<int:patient_id>', methods=['POST'])
def mark_as_paid(patient_id):
    """Mark patient as paid and update status to Completed"""
    try:
        patient = Patient.query.get_or_404(patient_id)

        if patient.status != 'Billing':
            flash('Patient is not in Billing status', 'error')
            return redirect(url_for('billing'))

        # Update patient status to Completed
        patient.status = 'Completed'
        patient.updated_at = datetime.utcnow()

        db.session.commit()
        flash(f'Payment recorded successfully for {patient.name}. Patient status set to Completed.', 'success')

    except Exception as e:
        db.session.rollback()
        flash(f'Error processing payment: {str(e)}', 'error')

    return redirect(url_for('billing'))


@app.route('/init_db')
def init_db():
    """Initialize the database with sample data"""
    db.create_all()

    # Check if data already exists
    if Patient.query.first() is not None:
        return 'Database already initialized'

    # Add sample medicines
    medicines = [
        Medicine(name='Paracetamol', description='Pain reliever and fever reducer', price=5.0, stock=100),
        Medicine(name='Amoxicillin', description='Antibiotic', price=15.0, stock=50),
        Medicine(name='Ibuprofen', description='Anti-inflammatory drug', price=8.0, stock=75),
        Medicine(name='Omeprazole', description='Proton pump inhibitor', price=12.0, stock=60),
        Medicine(name='Cetirizine', description='Antihistamine', price=6.0, stock=80),
    ]

    for medicine in medicines:
        db.session.add(medicine)

    # Add sample patients
    patients = [
        Patient(name='John Doe', age=35, gender='Male', phone='1234567890', status='Pharmacy'),
        Patient(name='Jane Smith', age=28, gender='Female', phone='0987654321', status='Billing'),
        Patient(name='Bob Johnson', age=45, gender='Male', phone='5551234567', status='Pharmacy'),
    ]

    for patient in patients:
        db.session.add(patient)

    db.session.commit()

    # Add consultations
    consultations = [
        Consultation(patient_id=1, doctor_name='Dr. Smith', diagnosis='Fever and headache', consultation_fee=50.0),
        Consultation(patient_id=2, doctor_name='Dr. Jones', diagnosis='Allergic reaction', consultation_fee=50.0),
        Consultation(patient_id=3, doctor_name='Dr. Brown', diagnosis='Stomach pain', consultation_fee=50.0),
    ]

    for consultation in consultations:
        db.session.add(consultation)

    # Add prescriptions
    prescriptions = [
        Prescription(patient_id=1, medicine_id=1, quantity=10, dosage='500mg twice daily'),
        Prescription(patient_id=1, medicine_id=3, quantity=5, dosage='200mg as needed'),
        Prescription(patient_id=2, medicine_id=5, quantity=7, dosage='10mg once daily', dispensed=True),
        Prescription(patient_id=3, medicine_id=4, quantity=14, dosage='20mg before meals'),
        Prescription(patient_id=3, medicine_id=2, quantity=21, dosage='500mg three times daily'),
    ]

    for prescription in prescriptions:
        db.session.add(prescription)

    db.session.commit()

    return 'Database initialized successfully with sample data'


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
