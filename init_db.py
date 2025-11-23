"""Database initialization script with sample users"""
from app import app
from models import db, User

def init_database():
    """Initialize database and create sample users"""
    with app.app_context():
        # Create all tables
        db.create_all()
        print("Database tables created successfully!")

        # Check if users already exist
        if User.query.first() is not None:
            print("Database already contains users. Skipping sample data creation.")
            return

        # Create sample users for each role
        users = [
            {
                'username': 'dr.smith',
                'email': 'dr.smith@hospital.com',
                'password': 'doctor123',
                'role': 'doctor'
            },
            {
                'username': 'nurse.jones',
                'email': 'nurse.jones@hospital.com',
                'password': 'nurse123',
                'role': 'nurse'
            },
            {
                'username': 'reception',
                'email': 'reception@hospital.com',
                'password': 'reception123',
                'role': 'receptionist'
            },
            {
                'username': 'admin',
                'email': 'admin@hospital.com',
                'password': 'admin123',
                'role': 'admin'
            }
        ]

        # Add users to database
        for user_data in users:
            user = User(
                username=user_data['username'],
                email=user_data['email'],
                role=user_data['role']
            )
            user.set_password(user_data['password'])
            db.session.add(user)

        db.session.commit()
        print("\nSample users created successfully!")
        print("\nLogin credentials:")
        print("-" * 50)
        for user_data in users:
            print(f"Role: {user_data['role'].capitalize()}")
            print(f"  Username: {user_data['username']}")
            print(f"  Password: {user_data['password']}")
            print()

if __name__ == '__main__':
    init_database()
