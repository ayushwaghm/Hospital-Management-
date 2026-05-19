# Hospital Management System (CareZip HMS)

A simple Django-based **Hospital Management System** to manage **Patients** and their **Appointments**.

## Features
- User registration & login (Django built-in auth)
- Dashboard overview (patients count, appointments count, recent patients)
- Patient management (List / Add / Edit / Delete)
- Appointment management (List / Add)
- Appointments are linked to a selected patient

## Tech Stack
- Python
- Django
- SQLite

## Project Structure
- `manage.py` - Django entry point
- `foodWaala/` - Project settings, URLs
- `home/` - Application (models, views, forms, migrations)
- `templates/` - HTML templates

## Setup (Local)

### 1) Create & activate venv (recommended)
```bash
python -m venv venv
venv\Scripts\activate
```

### 2) Install dependencies
```bash
pip install django
```

### 3) Apply migrations
```bash
python manage.py migrate
```

### 4) Run the server
```bash
python manage.py runserver
```

Open in browser:
- http://127.0.0.1:8000/

## Routes
- `/register/` - Register
- `/login/` - Login
- `/logout/` - Logout
- `/dashboard/` - Dashboard
- `/patients/` - Patients list
- `/patients/add/` - Add patient
- `/patients/edit/<pk>/` - Edit patient
- `/patients/delete/<pk>/` - Delete patient
- `/appointments/` - Appointments list
- `/appointments/add/` - Add appointment

## Notes
- The repository contains a local SQLite DB file: `db.sqlite3`.
  - For production, configure your own database and do not commit runtime DB artifacts.

## Screenshots
If you add screenshots in the future, place them under a `docs/` folder and link them here.

