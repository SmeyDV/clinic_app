# ClinicOS — Django + MongoDB Health Management System

## Stack
- **Backend**: Python 3.10+ / Django 4.2
- **Database**: MongoDB (via MongoEngine ODM)
- **No SQL migrations** — MongoEngine handles collections directly

---

## Prerequisites

1. Python 3.10+
2. MongoDB running locally on `mongodb://localhost:27017`

---

## Setup

```bash
# 1. Clone / extract the project
cd clinic_app

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Start MongoDB (if not already running)
#    macOS:   brew services start mongodb-community
#    Linux:   sudo systemctl start mongod
#    Windows: net start MongoDB

# 5. Run the development server
python manage.py runserver

# 6. Open in browser
#    http://127.0.0.1:8000/
```

No `migrate` step needed — MongoEngine creates collections automatically on first write.

---

## Collections (MongoDB)

| Collection     | Key Fields                                                    |
|----------------|---------------------------------------------------------------|
| `patients`     | full_name, dob, gender, phone, email, blood_type, allergies  |
| `doctors`      | full_name, specialization, phone, license_number, department  |
| `appointments` | patient (ref), doctor (ref), scheduled_at, reason, status     |
| `billings`     | patient (ref), amount, amount_paid, payment_status, due_date  |
| `inventory`    | item_name, category, quantity, unit, unit_price, expiration   |

---

## Features

### Forms
- Patient Registration Form
- Doctor Registration Form
- Appointment Registration Form
- Billing Form
- Inventory Form

All support Create and Edit (full CRUD with delete).

### Reports
1. **Appointments by Patient** — Filter by patient, shows all their appointments
2. **Appointments by Doctor** — Filter by doctor, shows their full schedule
3. **Billing History by Patient** — Total billed, paid, and outstanding balance per patient
4. **Near Expiration Items** — Inventory items expiring within N days (30/60/90/180)
5. **Unpaid Billing Records** — All Unpaid + Partial billings with total outstanding

---

## Project Structure

```
clinic_app/
├── manage.py
├── requirements.txt
├── README.md
├── clinic_app/
│   ├── settings.py          # MongoDB connection config here
│   └── urls.py
└── core/
    ├── models.py            # MongoEngine Documents (5 collections)
    ├── forms.py             # Django Forms (5 forms)
    ├── views.py             # All CRUD + 5 report views
    ├── urls.py              # All URL patterns
    └── templates/core/
        ├── base.html        # Sidebar layout, dark clinical theme
        ├── dashboard.html
        ├── patients/
        ├── doctors/
        ├── appointments/
        ├── billings/
        ├── inventory/
        └── reports/
```

---

## MongoDB Connection

Default: `mongodb://localhost:27017/clinic_db`

To change, edit `clinic_app/settings.py`:
```python
mongoengine.connect(
    db='clinic_db',
    host='mongodb://your-host:27017/clinic_db'
)
```
