from flask import Flask
from models import db, User, Medicine
from datetime import date

def create_app():
    """Create and configure Flask app"""
    app = Flask(__name__)

    # Configure database
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hospital.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Initialize database
    db.init_app(app)

    return app


def seed_users():
    """Seed default users for each role"""
    print("Seeding users...")

    users_data = [
        {
            'username': 'admin',
            'email': 'admin@hospital.com',
            'password': 'admin123',
            'role': 'admin',
            'first_name': 'Admin',
            'last_name': 'User'
        },
        {
            'username': 'dr_smith',
            'email': 'dr.smith@hospital.com',
            'password': 'doctor123',
            'role': 'doctor',
            'first_name': 'John',
            'last_name': 'Smith'
        },
        {
            'username': 'nurse_jane',
            'email': 'jane@hospital.com',
            'password': 'nurse123',
            'role': 'nurse',
            'first_name': 'Jane',
            'last_name': 'Doe'
        },
        {
            'username': 'receptionist',
            'email': 'reception@hospital.com',
            'password': 'reception123',
            'role': 'receptionist',
            'first_name': 'Mary',
            'last_name': 'Johnson'
        }
    ]

    for user_data in users_data:
        # Check if user already exists
        existing_user = User.query.filter_by(username=user_data['username']).first()
        if existing_user:
            print(f"  User '{user_data['username']}' already exists, skipping...")
            continue

        user = User(
            username=user_data['username'],
            email=user_data['email'],
            role=user_data['role'],
            first_name=user_data['first_name'],
            last_name=user_data['last_name']
        )
        user.set_password(user_data['password'])
        db.session.add(user)
        print(f"  Created user: {user_data['username']} ({user_data['role']})")

    db.session.commit()
    print("Users seeded successfully!\n")


def seed_medicines():
    """Seed sample medicines"""
    print("Seeding medicines...")

    medicines_data = [
        {
            'name': 'Paracetamol 500mg',
            'description': 'Pain relief and fever reducer',
            'stock': 500,
            'price': 0.50,
            'unit': 'tablet',
            'manufacturer': 'GenericPharma',
            'expiry_date': date(2025, 12, 31)
        },
        {
            'name': 'Amoxicillin 500mg',
            'description': 'Antibiotic for bacterial infections',
            'stock': 300,
            'price': 1.25,
            'unit': 'capsule',
            'manufacturer': 'AntibioLab',
            'expiry_date': date(2025, 10, 15)
        },
        {
            'name': 'Ibuprofen 400mg',
            'description': 'Anti-inflammatory and pain relief',
            'stock': 450,
            'price': 0.75,
            'unit': 'tablet',
            'manufacturer': 'GenericPharma',
            'expiry_date': date(2026, 3, 20)
        },
        {
            'name': 'Cetirizine 10mg',
            'description': 'Antihistamine for allergies',
            'stock': 200,
            'price': 0.60,
            'unit': 'tablet',
            'manufacturer': 'AllergyRelief Inc',
            'expiry_date': date(2025, 8, 30)
        },
        {
            'name': 'Omeprazole 20mg',
            'description': 'Proton pump inhibitor for acid reflux',
            'stock': 250,
            'price': 1.50,
            'unit': 'capsule',
            'manufacturer': 'DigestiveHealth Co',
            'expiry_date': date(2025, 11, 10)
        }
    ]

    for med_data in medicines_data:
        # Check if medicine already exists
        existing_medicine = Medicine.query.filter_by(name=med_data['name']).first()
        if existing_medicine:
            print(f"  Medicine '{med_data['name']}' already exists, skipping...")
            continue

        medicine = Medicine(**med_data)
        db.session.add(medicine)
        print(f"  Created medicine: {med_data['name']} - Stock: {med_data['stock']}, Price: ${med_data['price']}")

    db.session.commit()
    print("Medicines seeded successfully!\n")


def seed_database():
    """Main function to seed all data"""
    app = create_app()

    with app.app_context():
        print("\n" + "="*60)
        print("DATABASE SEEDING SCRIPT")
        print("="*60 + "\n")

        # Create all tables
        print("Creating database tables...")
        db.create_all()
        print("Tables created successfully!\n")

        # Seed users
        seed_users()

        # Seed medicines
        seed_medicines()

        print("="*60)
        print("SEEDING COMPLETED SUCCESSFULLY!")
        print("="*60)
        print("\nDefault User Credentials:")
        print("-" * 60)
        print("Admin      - Username: admin         | Password: admin123")
        print("Doctor     - Username: dr_smith      | Password: doctor123")
        print("Nurse      - Username: nurse_jane    | Password: nurse123")
        print("Reception  - Username: receptionist  | Password: reception123")
        print("-" * 60)
        print("\nDatabase file: hospital.db")
        print("="*60 + "\n")


if __name__ == '__main__':
    seed_database()
