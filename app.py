from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from config import Config
from models import db, User

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)

# Initialize database
db.init_app(app)

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message = 'Please log in to access this page.'

@login_manager.user_loader
def load_user(user_id):
    """Load user by ID for Flask-Login"""
    return User.query.get(int(user_id))

@app.route('/')
def index():
    """Home page"""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login route with database authentication"""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        # Validate input
        if not username or not password:
            flash('Please provide both username and password.', 'error')
            return render_template('login.html')

        # Query user from database
        user = User.query.filter_by(username=username).first()

        # Check if user exists and password is correct
        if user and user.check_password(password):
            if user.is_active:
                login_user(user)
                flash(f'Welcome back, {user.username}!', 'success')

                # Redirect to next page or dashboard
                next_page = request.args.get('next')
                return redirect(next_page) if next_page else redirect(url_for('dashboard'))
            else:
                flash('Your account has been deactivated. Please contact an administrator.', 'error')
        else:
            flash('Invalid username or password.', 'error')

    return render_template('login.html')

@app.route('/dashboard')
@login_required
def dashboard():
    """Dashboard route with role-based redirection"""
    role = current_user.role.lower()

    # Redirect users to their specific dashboard based on role
    if role == 'doctor':
        return redirect(url_for('doctor_dashboard'))
    elif role == 'receptionist':
        return redirect(url_for('receptionist_dashboard'))
    elif role == 'admin':
        return redirect(url_for('admin_dashboard'))
    elif role == 'nurse':
        return redirect(url_for('nurse_dashboard'))
    else:
        flash('Unknown role. Please contact an administrator.', 'error')
        return redirect(url_for('logout'))

@app.route('/dashboard/doctor')
@login_required
def doctor_dashboard():
    """Doctor dashboard view"""
    if current_user.role.lower() != 'doctor':
        flash('Access denied. You do not have permission to view this page.', 'error')
        return redirect(url_for('dashboard'))
    return render_template('doctor_dashboard.html', user=current_user)

@app.route('/dashboard/receptionist')
@login_required
def receptionist_dashboard():
    """Receptionist dashboard view"""
    if current_user.role.lower() != 'receptionist':
        flash('Access denied. You do not have permission to view this page.', 'error')
        return redirect(url_for('dashboard'))
    return render_template('receptionist_dashboard.html', user=current_user)

@app.route('/dashboard/admin')
@login_required
def admin_dashboard():
    """Admin dashboard view"""
    if current_user.role.lower() != 'admin':
        flash('Access denied. You do not have permission to view this page.', 'error')
        return redirect(url_for('dashboard'))
    return render_template('admin_dashboard.html', user=current_user)

@app.route('/dashboard/nurse')
@login_required
def nurse_dashboard():
    """Nurse dashboard view"""
    if current_user.role.lower() != 'nurse':
        flash('Access denied. You do not have permission to view this page.', 'error')
        return redirect(url_for('dashboard'))
    return render_template('nurse_dashboard.html', user=current_user)

@app.route('/logout')
@login_required
def logout():
    """Logout route"""
    logout_user()
    flash('You have been logged out successfully.', 'info')
    return redirect(url_for('login'))

# Database initialization
@app.before_request
def create_tables():
    """Create database tables before first request"""
    if not hasattr(app, 'db_initialized'):
        with app.app_context():
            db.create_all()
        app.db_initialized = True

if __name__ == '__main__':
    app.run(debug=True)
