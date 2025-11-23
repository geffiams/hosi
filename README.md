# Hospital Management System (HOSI)

A Flask-based hospital management system with Reception and Nurse Triage modules.

## Features

### Reception Module
- Add new patients with personal information
- Start visits for existing patients
- View list of all active visits
- Automatic status tracking (Checked In → Triaged)

### Nurse Triage Module
- View list of checked-in patients
- Record patient vitals (Blood Pressure, Temperature, Weight)
- Automatic status update to "Triaged" after vitals entry
- Patient queue management

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Initialize the Database
```bash
python app.py
```

This will create the SQLite database file (`hospital.db`) automatically.

Alternatively, you can use Flask CLI:
```bash
flask --app app init-db
```

### 3. Run the Application
```bash
python app.py
```

The application will be available at `http://127.0.0.1:5000`

## Usage

### Reception Desk (`/reception`)
1. Add new patients using the form
2. Click "Start Visit" for existing patients to create a new visit
3. View active visits in the dashboard

### Nurse Triage (`/triage`)
1. View all checked-in patients
2. Click "Add Vitals" for a patient
3. Enter Blood Pressure, Temperature, and Weight
4. Submit to update patient status to "Triaged"

## Database Models

- **Patient**: Stores patient demographic information
- **Visit**: Tracks patient visits and status
- **Vitals**: Records patient vital signs during triage

## Status Flow

```
Checked In → Triaged → (Completed)
```

## Technology Stack

- Flask (Web Framework)
- SQLAlchemy (ORM)
- SQLite (Database)
- HTML/CSS (Frontend)