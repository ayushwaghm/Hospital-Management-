# CareZip HMS (Hospital Management System)

A simple Django-based Hospital Management System for managing patients and appointments.

## Features
- User registration & login
- Dashboard with counts of patients and appointments
- CRUD for patients
- CRUD for appointments (linked to patients)

## Tech Stack
- Python
- Django
- SQLite

## Setup

### 1) Install dependencies
```bash
pip install django
```

### 2) Run migrations
```bash
python manage.py migrate
```

### 3) Start the server
```bash
python manage.py runserver
```

Open:
- http://127.0.0.1:8000/

## Default Routes
- `/register/` - Register
- `/login/` - Login
- `/dashboard/` - Dashboard
- `/patients/` - Patients list
- `/patients/add/` - Add patient
- `/patients/edit/<pk>/` - Edit patient
- `/patients/delete/<pk>/` - Delete patient
- `/appointments/` - Appointments list
- `/appointments/add/` - Add appointment

## Notes
- The project includes a local SQLite database file (`db.sqlite3`). For production use, configure a proper database and remove/ignore local DB artifacts.

