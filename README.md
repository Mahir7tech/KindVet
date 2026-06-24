<div align="center">

# 🐾 KindVet - The New Era of Veterinary Care

### Smart Veterinary Care & Pet Appointment Management System

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-6.0-092E20?style=flat-square&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![SQLite](https://img.shields.io/badge/SQLite-Database-07405E?style=flat-square&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Razorpay](https://img.shields.io/badge/Razorpay-Payments-0C2451?style=flat-square)](https://razorpay.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](LICENSE)

A full-stack Django platform that connects pet owners with veterinary doctors for online appointment booking, payments, health tracking, and checkup reminders.

</div>

---

## 📖 Overview

**KindVet** digitizes the entire pet healthcare journey — doctor discovery, appointment booking, online payment, digital health notes, and checkup reminders — through one platform with three roles: **Pet Owner**, **Doctor**, and **Admin**.

| Problem | KindVet Solution |
|---|---|
| Manual, phone-based vet appointment booking | Online slot-based booking system |
| No verified doctor listing | Admin-approval workflow for doctors |
| No pet health history tracking | Pet profiles + Healthcare Notes |
| No reminders for checkups/vaccines | Checkup Alarm system |
| Untraceable clinic payments | Razorpay integration + auto PDF receipts |

---

## ⭐ Key Features

- 🔐 Role-based authentication (User / Doctor / Admin) with admin approval for doctors
- 🩺 Doctor profiles, clinic location, fees & working hours
- 📅 Schedule-based appointment booking
- 💳 Razorpay payment integration with auto-generated PDF receipts
- 🐶 Pet profile management with checkup/vaccination alarms
- 📝 Doctor-authored healthcare notes
- ⭐ Post-appointment feedback & ratings
- 📊 Admin dashboard (Jazzmin UI) with PDF summary reports
- 📧 Email-based password recovery

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Django 6.0 (Python 3.12) |
| Database | SQLite (dev) → PostgreSQL/MySQL ready |
| Admin UI | django-jazzmin |
| Payments | Razorpay SDK |
| PDF Reports | ReportLab |
| Frontend | HTML5, CSS3, JavaScript, Django Templates |
| Media | Pillow (image processing) |
| Email | Gmail SMTP |

---

## 🏗️ System Architecture

```mermaid
flowchart TB
    Browser["🌐 Browser<br/>HTML / CSS / JS Templates"]
    URLs["🔗 URL Router<br/>info/urls.py"]
    Views["⚙️ Views Layer<br/>myapp/views.py"]
    Models["🗄️ Models / ORM<br/>myapp/models.py"]
    DB["💾 SQLite Database"]
    Admin["🛠️ Django Admin<br/>(Jazzmin)"]
    Razorpay["💳 Razorpay API"]
    SMTP["📧 Gmail SMTP"]
    PDF["📄 ReportLab PDF Engine"]

    Browser -->|HTTP Request| URLs --> Views
    Views --> Models --> DB
    Views --> Razorpay
    Views --> SMTP
    Views --> PDF
    Admin --> Models
```

---

## 🔄 Application Workflow

```mermaid
flowchart TD
    A[Register] --> B{Role}
    B -->|User| C[Auto-Approved]
    B -->|Doctor| D[Pending Admin Approval]
    D --> E[Admin Approves]
    C --> F[Login]
    E --> F
    F --> G{Dashboard}
    G -->|User| H[Browse Doctors / Add Pets]
    G -->|Doctor| I[Set Schedule / Manage Appointments]
    H --> J[Book Appointment]
    J --> K[Pay via Razorpay]
    K --> L[PDF Receipt Generated]
    L --> M[Doctor Marks Completed]
    M --> N[User Gives Feedback]
    H --> O[Add Checkup Alarm for Pet]
```

---

## 🗄️ Database Schema (ER Diagram)

```mermaid
erDiagram
    STATE ||--o{ CITY : has
    CITY ||--o{ LOCATION : has
    LOCATION ||--o{ DOCTORPROFILE : "located at"
    REGISTER ||--o| DOCTORPROFILE : "is a"
    REGISTER ||--o| USERPROFILE : "is a"
    REGISTER ||--o{ PET : owns
    REGISTER ||--o{ SCHEDULE : creates
    REGISTER ||--o{ HEALTHCARE : authors
    SCHEDULE ||--o{ APPOINTMENT : "booked on"
    REGISTER ||--o{ APPOINTMENT : books
    APPOINTMENT ||--|| PAYMENT : "paid via"
    APPOINTMENT ||--|| FEEDBACK : "rated by"
    PET ||--o{ CHECKUPALARM : "reminded by"

    REGISTER {
        int id
        string r_name
        string r_role
        string r_email
        string r_pass
        string r_sta
    }
    DOCTORPROFILE {
        int id
        text d_desc
        float d_fee
    }
    PET {
        int id
        string p_name
        string p_type
        string p_status
    }
    APPOINTMENT {
        int id
        string a_check
        string a_sta
    }
    PAYMENT {
        int id
        float p_amt
        string p_stt
    }
```

---

## 📁 Folder Structure

```
KindVet/
├── info/                  # Project settings & routing
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── myapp/                 # Core application
│   ├── models.py          # 12 database models
│   ├── views.py            # Business logic
│   ├── admin.py            # Admin + PDF reports
│   ├── migrations/
│   └── templates/          # HTML pages
│
├── static/                # CSS, JS, images
├── media/                 # Uploaded pet/profile images
├── db.sqlite3
├── manage.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/KindVet.git
cd KindVet

# 2. Create & activate virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run migrations
python manage.py makemigrations
python manage.py migrate

# 5. Create admin account
python manage.py createsuperuser

# 6. Start the server
python manage.py runserver
```

App: `http://127.0.0.1:8000/` • Admin: `http://127.0.0.1:8000/admin/`

---

## 🔐 Environment Variables

> ⚠️ The default `settings.py` has hardcoded email & Razorpay keys — move them to a `.env` file before deploying.

```env
SECRET_KEY=your-django-secret-key
DEBUG=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-gmail-app-password
RAZORPAY_KEY_ID=your-razorpay-key-id
RAZORPAY_SECRET_KEY=your-razorpay-secret-key
```

---

## 🔌 Core Endpoints

| Route | Description |
|---|---|
| `/registerdata`, `/logindata` | Register & login |
| `/doctorprofile`, `/userprofile` | Profile management |
| `/showdoctor`, `/schedule` | Doctor listing & scheduling |
| `/appointment/<id>/` | Book appointment |
| `/payment_success` | Razorpay payment callback |
| `/alarm-manage/`, `/alarm-add/` | Checkup alarms |
| `/feedback/` | Submit feedback |
| `/generate-report/` | Admin PDF report |

---

## 🛡️ Security Notes

- CSRF protection on all forms
- Session-based, role-aware authentication
- Admin approval gate for new doctor accounts

**Recommended before production:** hash passwords (currently stored in plaintext), move secrets to `.env`, set `DEBUG=False`, and switch password-reset to a secure token link instead of emailing the password.

---

## 🔮 Future Enhancements

- REST API with Django REST Framework
- JWT authentication for mobile clients
- Real-time updates via Django Channels
- SMS/WhatsApp appointment reminders
- Video consultation support
- Docker + CI/CD pipeline

---

## 👨‍💻 Author

Mahir Panchal
📧 mahirpanchal21@gmail.com · 🐙 [GitHub](https://github.com/Mahir7tech/KindVet) · 💼 [LinkedIn](https://www.linkedin.com/in/mahir-panchal-aaa652312?utm_source=share_via&utm_content=profile&utm_medium=member_android)

---

<div align="center">

⭐ **If this project helped you, consider giving it a star!**

</div>
