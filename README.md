# Hospital Management System

A Flask-based hospital management system with role-based authentication and dashboards.

## Features

- **User Authentication**: Secure login system using Flask-Login
- **Role-Based Access Control**: Different dashboards for different user roles
- **Supported Roles**:
  - Doctor
  - Nurse
  - Receptionist
  - Admin

## Project Structure

```
hosi/
├── app.py                 # Main Flask application
├── models.py             # Database models
├── config.py             # Application configuration
├── init_db.py            # Database initialization script
├── requirements.txt      # Python dependencies
└── templates/            # HTML templates
    ├── login.html
    ├── doctor_dashboard.html
    ├── nurse_dashboard.html
    ├── receptionist_dashboard.html
    └── admin_dashboard.html
```

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd hosi
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize the database**:
   ```bash
   python init_db.py
   ```

## Running the Application

1. **Start the Flask development server**:
   ```bash
   python app.py
   ```

2. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

## Sample Login Credentials

After running `init_db.py`, you can use these credentials to test the application:

| Role | Username | Password |
|------|----------|----------|
| Doctor | dr.smith | doctor123 |
| Nurse | nurse.jones | nurse123 |
| Receptionist | reception | reception123 |
| Admin | admin | admin123 |

## How It Works

### Authentication Flow

1. User enters username and password on the login page
2. The system queries the database to verify credentials
3. Password is verified using secure hashing (Werkzeug)
4. If successful, Flask-Login creates a session
5. User is redirected to their role-specific dashboard

### Role-Based Routing

The `/dashboard` route checks the authenticated user's role and redirects them to the appropriate dashboard:

- **Doctor** → `/dashboard/doctor`
- **Nurse** → `/dashboard/nurse`
- **Receptionist** → `/dashboard/receptionist`
- **Admin** → `/dashboard/admin`

Each role-specific route includes access control to prevent unauthorized access.

## Key Files

### app.py

The main application file containing:
- Flask app initialization
- Database setup with SQLAlchemy
- Flask-Login configuration
- Login route with database authentication
- Dashboard route with role-based redirection
- Individual dashboard routes for each role
- Logout functionality

### models.py

Database models including:
- **User Model**: Contains user authentication and role information
  - `id`: Primary key
  - `username`: Unique username
  - `email`: User email
  - `password_hash`: Securely hashed password
  - `role`: User role (doctor, nurse, receptionist, admin)
  - `is_active`: Account status

### config.py

Application configuration:
- Secret key for sessions
- Database URI (SQLite by default)
- SQLAlchemy settings

## Security Features

- **Password Hashing**: Uses Werkzeug's secure password hashing
- **Session Management**: Flask-Login handles user sessions
- **Login Required**: Protected routes require authentication
- **Role-Based Access**: Users can only access their designated dashboards

## Database

The application uses SQLite by default (`hospital.db`). The database is automatically created when you run `init_db.py`.

To use a different database, set the `DATABASE_URL` environment variable:

```bash
export DATABASE_URL="postgresql://user:password@localhost/hospital"
```

## Development

To run in development mode with debug enabled:

```bash
python app.py
```

For production deployment, use a WSGI server like Gunicorn:

```bash
pip install gunicorn
gunicorn app:app
```

## Environment Variables

- `SECRET_KEY`: Flask secret key (default: 'dev-secret-key-change-in-production')
- `DATABASE_URL`: Database connection string (default: 'sqlite:///hospital.db')

## Future Enhancements

- Patient registration and management
- Appointment scheduling
- Medical records system
- Prescription management
- Billing system
- Reporting and analytics

## License

This project is open source and available under the MIT License.