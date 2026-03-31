# Admission Management System

## Setup

1. Clone project
2. Create virtual environment
3. Install dependencies:

pip install -r requirements.txt

4. Run project:

set USE_SQLITE=True
python manage.py migrate
python manage.py runserver

---

## Admin Login

python manage.py createsuperuser

Open:
http://127.0.0.1:8000/admin/

---

## APIs

Create Applicant:
POST /api/applicants/

Allocate Seat:
POST /api/allocate-seat/

Confirm Admission:
POST /api/confirm-admission/

---

## Sample Request

{
  "name": "Rahul",
  "email": "rahul@test.com",
  "category": "GM",
  "marks": 85,
  "entry_type": "REGULAR",
  "quota_type": "KCET"
}

---

## Features

- Seat allocation with quota validation
- No overbooking
- Admission confirmation after fee
- Unique admission number

---

## AI Usage

Used ChatGPT for guidance.  
All logic implemented and understood by me.