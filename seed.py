"""
Seed script to populate the database with sample data
"""
from app import app
from models import db, Medicine

def seed_medicines():
    """Add sample medicines to the database"""
    medicines = [
        {
            'name': 'Paracetamol 500mg',
            'description': 'Pain reliever and fever reducer',
            'stock': 500,
            'price': 2.50
        },
        {
            'name': 'Amoxicillin 250mg',
            'description': 'Antibiotic for bacterial infections',
            'stock': 300,
            'price': 8.00
        },
        {
            'name': 'Ibuprofen 400mg',
            'description': 'Anti-inflammatory and pain reliever',
            'stock': 400,
            'price': 3.50
        },
        {
            'name': 'Cetirizine 10mg',
            'description': 'Antihistamine for allergies',
            'stock': 250,
            'price': 4.00
        },
        {
            'name': 'Omeprazole 20mg',
            'description': 'Reduces stomach acid production',
            'stock': 200,
            'price': 6.00
        },
        {
            'name': 'Metformin 500mg',
            'description': 'Medication for type 2 diabetes',
            'stock': 350,
            'price': 5.50
        },
        {
            'name': 'Amlodipine 5mg',
            'description': 'Blood pressure medication',
            'stock': 280,
            'price': 7.00
        },
        {
            'name': 'Azithromycin 250mg',
            'description': 'Antibiotic for respiratory infections',
            'stock': 150,
            'price': 12.00
        },
        {
            'name': 'Salbutamol Inhaler',
            'description': 'Bronchodilator for asthma',
            'stock': 100,
            'price': 15.00
        },
        {
            'name': 'Ciprofloxacin 500mg',
            'description': 'Antibiotic for various infections',
            'stock': 180,
            'price': 10.00
        }
    ]

    with app.app_context():
        # Create all tables if they don't exist
        db.create_all()
        print('Database tables created/verified.')

        # Check if medicines already exist
        existing_count = Medicine.query.count()
        if existing_count > 0:
            print(f'Database already contains {existing_count} medicines. Skipping seed.')
            return

        # Add medicines
        for med_data in medicines:
            medicine = Medicine(**med_data)
            db.session.add(medicine)

        db.session.commit()
        print(f'Successfully added {len(medicines)} medicines to the database!')


if __name__ == '__main__':
    seed_medicines()
