from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Patient(db.Model):
    """Patient model"""
    __tablename__ = 'patients'

    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    date_of_birth = db.Column(db.Date, nullable=False)
    phone = db.Column(db.String(20))
    email = db.Column(db.String(120))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationship
    visits = db.relationship('Visit', back_populates='patient', lazy=True)

    def __repr__(self):
        return f'<Patient {self.first_name} {self.last_name}>'

    @property
    def full_name(self):
        return f'{self.first_name} {self.last_name}'


class Visit(db.Model):
    """Visit model to track patient visits"""
    __tablename__ = 'visits'

    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    status = db.Column(db.String(50), default='Checked In')  # Checked In, Triaged, Pharmacy, Completed
    diagnosis = db.Column(db.Text)  # Doctor's diagnosis
    check_in_time = db.Column(db.DateTime, default=datetime.utcnow)
    check_out_time = db.Column(db.DateTime)

    # Relationships
    patient = db.relationship('Patient', back_populates='visits')
    vitals = db.relationship('Vitals', back_populates='visit', uselist=False)
    prescriptions = db.relationship('Prescription', back_populates='visit', lazy=True, cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Visit {self.id} - Patient {self.patient_id} - {self.status}>'

    @property
    def age(self):
        """Calculate patient age at visit time"""
        today = datetime.utcnow().date()
        dob = self.patient.date_of_birth
        return today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))


class Vitals(db.Model):
    """Vitals model to store patient vital signs"""
    __tablename__ = 'vitals'

    id = db.Column(db.Integer, primary_key=True)
    visit_id = db.Column(db.Integer, db.ForeignKey('visits.id'), nullable=False)
    blood_pressure = db.Column(db.String(20), nullable=False)  # e.g., "120/80"
    temperature = db.Column(db.Float, nullable=False)  # in Fahrenheit or Celsius
    weight = db.Column(db.Float, nullable=False)  # in kg or lbs
    recorded_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationship
    visit = db.relationship('Visit', back_populates='vitals')

    def __repr__(self):
        return f'<Vitals Visit {self.visit_id}>'


class Medicine(db.Model):
    """Medicine model for inventory"""
    __tablename__ = 'medicines'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False, unique=True)
    description = db.Column(db.Text)
    stock = db.Column(db.Integer, default=0)
    price = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationship
    prescriptions = db.relationship('Prescription', back_populates='medicine', lazy=True)

    def __repr__(self):
        return f'<Medicine {self.name}>'


class Prescription(db.Model):
    """Prescription model to link visits with medicines"""
    __tablename__ = 'prescriptions'

    id = db.Column(db.Integer, primary_key=True)
    visit_id = db.Column(db.Integer, db.ForeignKey('visits.id'), nullable=False)
    medicine_id = db.Column(db.Integer, db.ForeignKey('medicines.id'), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    dosage = db.Column(db.String(100))  # e.g., "1 tablet twice daily"
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    visit = db.relationship('Visit', back_populates='prescriptions')
    medicine = db.relationship('Medicine', back_populates='prescriptions')

    def __repr__(self):
        return f'<Prescription Visit {self.visit_id} - Medicine {self.medicine_id}>'
