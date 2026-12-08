# Loan Management System

A Django-based web application for managing customer registration, loan applications, loan approvals, EMI payments, and repayment records. The project includes separate customer and administrator workflows, loan analytics, PDF document generation, and basic application support monitoring.

## Features

### Customer
- Register with personal, contact, address, employment, identity, and bank details.
- Log in and view a customer dashboard.
- Submit loan applications with loan type, amount, duration, and purpose.
- Track the status of submitted applications.
- View approved loan details and EMI information.
- Make EMI payment entries and view payment history.
- Check paid and remaining EMI counts.
- Download EMI payment receipts in PDF format.
- Download a loan closure certificate after all EMIs are recorded as paid.
- Use the EMI calculator.

### Administrator
- Access an administrator login and dashboard.
- View overall customer and loan counts.
- View pending, approved, and rejected loan applications.
- Review loan applications and record approval details.
- Calculate EMI during loan approval.
- View loan analytics, including loan counts and approved amounts.

### Application Support and Monitoring
- Monitor MySQL database connectivity through a health-check endpoint.
- Receive JSON responses indicating database health.
- Record application events and errors using Python logging.
- Store logs in a rotating log file to help with troubleshooting.
- Use environment variables for sensitive configuration.
- Exclude environment files and application logs from Git.

> **Note:** The repository currently implements standard Django views and URL routes. It does not currently expose a documented REST API.

## Technology Stack

| Area | Technology |
|---|---|
| Backend | Python, Django 5.2.9 |
| Frontend | HTML5, CSS, JavaScript, Django Templates |
| Database | MySQL |
| ORM | Django ORM |
| PDF generation | ReportLab |
| Image uploads | Django ImageField, Pillow |
| Monitoring | Django database health-check endpoint |
| Logging | Python Logging Module |
| Configuration | Environment Variables, python-dotenv |
| Version Control | Git, GitHub |

## Project Structure

```text
loan-management-project/
├── loan_app/
│   ├── migrations/
│   ├── monitoring/
│   │   └── health.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py
├── loan_project/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── templates/
├── media/
├── logs/                  # Ignored by Git
├── .env                   # Local configuration; not committed
├── .gitignore
└── manage.py
```

## Data Models

The application defines four main Django models:

- **AccountHolder** – stores customer profile, contact, address, identity-document, bank, and employment information.
- **LoanApplication** – stores the loan type, requested amount, duration, purpose, application date, and status.
- **LoanApproval** – stores the approved amount, interest rate, EMI, duration, and approval date.
- **Payment** – stores EMI payment amount, payment method, payment date, and EMI number.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Hamsa-C/loan-management-project.git
cd loan-management-project
```

### 2. Create and activate a virtual environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install "Django==5.2.9" mysqlclient Pillow reportlab python-dotenv
```

### 4. Configure environment variables

Create a `.env` file in the project root, in the same directory as `manage.py`.

Add your own local configuration:

```env
SECRET_KEY=your_django_secret_key
DEBUG=True
DB_NAME=loan_project
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_PORT=3306
```

Do not upload your `.env` file to GitHub. It contains sensitive configuration values.

### 5. Configure MySQL

Make sure MySQL Server is installed and running.

Create the database:

```sql
CREATE DATABASE loan_project;
```

Ensure the database name and credentials in `.env` match your local MySQL configuration.

### 6. Apply migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create an administrator account

```bash
python manage.py createsuperuser
```

### 8. Run the development server

```bash
python manage.py runserver
```

Open the application:

```text
http://127.0.0.1:8000/
```

The Django administration site is available at:

```text
http://127.0.0.1:8000/admin/
```

## Application Support and Monitoring

### Database Health Check

The project includes a database health-check endpoint to verify MySQL connectivity.

**Endpoint:**

```text
http://127.0.0.1:8000/health/database/
```

A successful database check returns a JSON response similar to:

```json
{
    "database": "Connected",
    "status": "Healthy"
}
```

If the database check fails, the endpoint returns an unhealthy response with HTTP status code `503`.

### Application Logging

Python logging is configured to record application events and errors.

- Log file: `logs/application.log`
- Log level: INFO
- Uses `RotatingFileHandler` to manage log file size.
- Keeps backup log files for troubleshooting.
- Records database health-check success and failure messages.

Logs are stored locally and excluded from Git.

## Main Application Routes

| Route | Purpose |
|---|---|
| `/` | Home page |
| `/register/` | Customer registration |
| `/login/` | Customer login |
| `/dashboard/` | Customer dashboard |
| `/apply-loan/` | Submit a loan application |
| `/loan-status/` | View loan application status |
| `/emi-calculator/` | EMI calculator |
| `/emi-payment/` | View approved loans for EMI payment |
| `/payment-history/` | View payment history |
| `/emi-status/` | View EMI repayment status |
| `/admin-login/` | Application administrator login |
| `/admin-dashboard/` | Administrator dashboard |
| `/all-loans/` | View all loan applications |
| `/pending-loans/` | View pending applications |
| `/approved-loans/` | View approved applications |
| `/loan-analytics/` | View loan analytics |
| `/health/database/` | Check database connectivity |

Some routes require an application session or a loan record ID. See `loan_app/urls.py` for the complete route definitions.

## Important Security Notes

This repository is a learning/demo project and should not be deployed with its current security configuration. Before using real customer information or deploying it:

- Never store customer passwords as plain text. Use Django's authentication system and password hashing.
- Move the database password and Django secret key to environment variables; rotate any credentials that have been committed.
- Replace the hard-coded administrator login with Django authentication, permissions, and role-based access control.
- Add authorization checks to every view that reads or changes a loan, approval, payment, receipt, or certificate. Verify that a customer can access only their own records.
- Validate and sanitize uploaded files and user-submitted data.
- Use `DEBUG = False`, configure `ALLOWED_HOSTS`, HTTPS, secure cookies, and Django's deployment checklist before production use.
- Do not use real Aadhaar, PAN, bank, or other sensitive personal data in a public demo.

## Future Improvements

- Add a `requirements.txt` file for reproducible installation.
- Add automated tests for registration, loan approval, EMI calculations, and payments.
- Add detailed error tracking and monitoring.
- Add pagination, search, and filtering to administrator loan lists.
- Improve authentication and role-based access control.
- Add payment gateway integration if actual online payments are required.

## Author

**Hamsa C**

GitHub: https://github.com/Hamsa-C