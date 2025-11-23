from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime
from models import db, Patient, Visit, Vitals, Medicine, Prescription

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hospital.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize database
db.init_app(app)


@app.route('/')
def index():
    """Redirect to reception"""
    return redirect(url_for('reception'))


@app.route('/reception', methods=['GET', 'POST'])
def reception():
    """Reception view - add patients and start visits"""
    if request.method == 'POST':
        # Add new patient
        first_name = request.form.get('first_name')
        last_name = request.form.get('last_name')
        dob_str = request.form.get('date_of_birth')
        phone = request.form.get('phone')
        email = request.form.get('email')

        try:
            dob = datetime.strptime(dob_str, '%Y-%m-%d').date()
            patient = Patient(
                first_name=first_name,
                last_name=last_name,
                date_of_birth=dob,
                phone=phone,
                email=email
            )
            db.session.add(patient)
            db.session.commit()
            flash(f'Patient {patient.full_name} added successfully!', 'success')
        except Exception as e:
            flash(f'Error adding patient: {str(e)}', 'error')
            db.session.rollback()

        return redirect(url_for('reception'))

    # Get all patients and active visits
    patients = Patient.query.order_by(Patient.last_name).all()
    active_visits = Visit.query.filter(
        Visit.status.in_(['Checked In', 'Triaged'])
    ).order_by(Visit.check_in_time.desc()).all()

    return render_template('reception.html', patients=patients, active_visits=active_visits)


@app.route('/start-visit/<int:patient_id>', methods=['POST'])
def start_visit(patient_id):
    """Start a new visit for a patient"""
    try:
        patient = Patient.query.get_or_404(patient_id)

        # Check if patient already has an active visit
        active_visit = Visit.query.filter_by(
            patient_id=patient_id,
            status='Checked In'
        ).first()

        if active_visit:
            flash(f'Patient {patient.full_name} already has an active visit!', 'warning')
        else:
            visit = Visit(patient_id=patient_id, status='Checked In')
            db.session.add(visit)
            db.session.commit()
            flash(f'Visit started for {patient.full_name}', 'success')
    except Exception as e:
        flash(f'Error starting visit: {str(e)}', 'error')
        db.session.rollback()

    return redirect(url_for('reception'))


@app.route('/triage', methods=['GET'])
def triage():
    """Nurse/Triage view - list checked-in patients"""
    checked_in_visits = Visit.query.filter_by(
        status='Checked In'
    ).order_by(Visit.check_in_time).all()

    return render_template('triage.html', visits=checked_in_visits)


@app.route('/add-vitals/<int:visit_id>', methods=['GET', 'POST'])
def add_vitals(visit_id):
    """Add vitals for a patient and update status to Triaged"""
    visit = Visit.query.get_or_404(visit_id)

    if request.method == 'POST':
        blood_pressure = request.form.get('blood_pressure')
        temperature = request.form.get('temperature')
        weight = request.form.get('weight')

        try:
            vitals = Vitals(
                visit_id=visit_id,
                blood_pressure=blood_pressure,
                temperature=float(temperature),
                weight=float(weight)
            )
            db.session.add(vitals)

            # Update visit status to Triaged
            visit.status = 'Triaged'

            db.session.commit()
            flash(f'Vitals recorded for {visit.patient.full_name}. Status updated to Triaged.', 'success')
            return redirect(url_for('triage'))
        except Exception as e:
            flash(f'Error recording vitals: {str(e)}', 'error')
            db.session.rollback()

    return render_template('add_vitals.html', visit=visit)


@app.route('/doctor', methods=['GET'])
def doctor():
    """Doctor view - list triaged patients"""
    triaged_visits = Visit.query.filter_by(
        status='Triaged'
    ).order_by(Visit.check_in_time).all()

    return render_template('doctor.html', visits=triaged_visits)


@app.route('/doctor/patient/<int:visit_id>', methods=['GET', 'POST'])
def doctor_patient(visit_id):
    """View patient details and add diagnosis/prescriptions"""
    visit = Visit.query.get_or_404(visit_id)

    if request.method == 'POST':
        diagnosis = request.form.get('diagnosis')
        medicine_ids = request.form.getlist('medicine_id[]')
        quantities = request.form.getlist('quantity[]')
        dosages = request.form.getlist('dosage[]')

        try:
            # Save diagnosis
            visit.diagnosis = diagnosis

            # Save prescriptions
            for i in range(len(medicine_ids)):
                if medicine_ids[i] and quantities[i]:  # Only save if medicine and quantity are provided
                    prescription = Prescription(
                        visit_id=visit_id,
                        medicine_id=int(medicine_ids[i]),
                        quantity=int(quantities[i]),
                        dosage=dosages[i] if i < len(dosages) else None
                    )
                    db.session.add(prescription)

            # Update visit status to Pharmacy
            visit.status = 'Pharmacy'

            db.session.commit()
            flash(f'Prescription saved for {visit.patient.full_name}. Status updated to Pharmacy.', 'success')
            return redirect(url_for('doctor'))
        except Exception as e:
            flash(f'Error saving prescription: {str(e)}', 'error')
            db.session.rollback()

    # Get all medicines for dropdown
    medicines = Medicine.query.order_by(Medicine.name).all()

    return render_template('doctor_patient.html', visit=visit, medicines=medicines)


@app.cli.command()
def init_db():
    """Initialize the database"""
    db.create_all()
    print('Database initialized!')


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
