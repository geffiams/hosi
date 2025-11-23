from flask import Flask, jsonify
from models import db, User, Patient, Visit, Medicine, Vitals, Prescription, Bill

def create_app():
    """Create and configure Flask application"""
    app = Flask(__name__)

    # Database configuration
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hospital.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'your-secret-key-here-change-in-production'

    # Initialize database
    db.init_app(app)

    # Sample route to verify setup
    @app.route('/')
    def index():
        return jsonify({
            'message': 'Hospital Management System API',
            'status': 'running',
            'endpoints': {
                'users': '/api/users',
                'patients': '/api/patients',
                'medicines': '/api/medicines',
                'visits': '/api/visits'
            }
        })

    # Sample route to get all users
    @app.route('/api/users')
    def get_users():
        users = User.query.all()
        return jsonify([{
            'id': user.id,
            'username': user.username,
            'role': user.role,
            'name': f"{user.first_name} {user.last_name}"
        } for user in users])

    # Sample route to get all medicines
    @app.route('/api/medicines')
    def get_medicines():
        medicines = Medicine.query.all()
        return jsonify([{
            'id': med.id,
            'name': med.name,
            'stock': med.stock,
            'price': med.price,
            'unit': med.unit
        } for med in medicines])

    return app


if __name__ == '__main__':
    app = create_app()

    # Create tables if they don't exist
    with app.app_context():
        db.create_all()

    # Run the application
    app.run(debug=True, host='0.0.0.0', port=5000)
