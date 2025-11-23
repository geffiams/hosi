# Hosi App

A Flask web application with user authentication and Bootstrap 5 styling.

## Features

- User authentication (login/register)
- SQLite database
- Bootstrap 5 responsive design
- Flash messages for user feedback
- Modular template system

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Virtual environment (recommended)

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd hosi
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - On Linux/Mac:
     ```bash
     source venv/bin/activate
     ```
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. **Initialize the database** (only needed the first time or when resetting the database)
   ```bash
   python -c "from app import app, db; app.app_context().push(); db.create_all()"
   ```

2. **Run the Flask development server**
   ```bash
   python app.py
   ```
   Or use Flask's built-in command:
   ```bash
   flask run
   ```

3. **Access the application**
   - Open your web browser and navigate to: `http://127.0.0.1:5000`
   - For debug mode with auto-reload: `flask run --debug`

## Project Structure

```
hosi/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── templates/            # HTML templates
│   └── base.html         # Base template with Bootstrap 5
├── static/               # Static files (CSS, JS, images)
└── instance/            # Instance folder (contains database)
    └── app.db           # SQLite database (created automatically)
```

## Database Management

### Reset the database
If you need to reset the database:
```bash
rm instance/app.db
python -c "from app import app, db; app.app_context().push(); db.create_all()"
```

### Access the database directly
```bash
sqlite3 instance/app.db
```

## Configuration

The application uses the following default configuration:
- **Database**: SQLite (`instance/app.db`)
- **Secret Key**: Set in `app.py` (change for production!)
- **Debug Mode**: Enabled by default (disable for production)

## Development

### Adding new templates
1. Create HTML files in the `templates/` directory
2. Extend `base.html` for consistent styling:
   ```html
   {% extends "base.html" %}

   {% block title %}Page Title{% endblock %}

   {% block content %}
       <!-- Your content here -->
   {% endblock %}
   ```

### Adding static files
1. Create a `static/` directory in the project root
2. Add CSS, JavaScript, or image files
3. Reference them in templates:
   ```html
   <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
   ```

## Troubleshooting

### Port already in use
If port 5000 is already in use, run on a different port:
```bash
flask run --port 5001
```

### Database errors
If you encounter database errors, try resetting the database (see Database Management section).

### Import errors
Make sure you've activated the virtual environment and installed all dependencies:
```bash
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

## License

This project is open source and available under the MIT License.