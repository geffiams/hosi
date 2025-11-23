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
    status = db.Column(db.String(50), default='Checked In')  # Checked In, Triaged, Completed
    check_in_time = db.Column(db.DateTime, default=datetime.utcnow)
    check_out_time = db.Column(db.DateTime)

    # Relationships
    patient = db.relationship('Patient', back_populates='visits')
    vitals = db.relationship('Vitals', back_populates='visit', uselist=False)

    def __repr__(self):
        return f'<Visit {self.id} - Patient {self.patient_id} - {self.status}>'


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
