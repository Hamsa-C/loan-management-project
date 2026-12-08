# Loan Management System

A Django-based web application for managing customer registration, loan applications, loan approvals, EMI payments, and repayment records. The project includes separate customer and administrator workflows, loan analytics, PDF document generation, and application support and monitoring features.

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

> **Note:** The application currently uses standard Django views and URL routes. It does not currently expose a documented REST API.

## Application Support and Monitoring

The project includes practical application support features to help monitor application health and investigate issues.

- **Database Health Check:** Added a database health-check endpoint to verify database connectivity.
- **Health Status Response:** Returns database connection status in JSON format.
- **Application Logging:** Configured Python logging to record application events and errors.
- **Rotating Log Files:** Uses a rotating file handler to manage application log files.
- **Environment Configuration:** Uses environment variables and `python-dotenv` for configuration.
- **Issue Investigation:** Used application logs and error messages to identify and resolve a dashboard profile-image issue.

### Database Health Check

**Endpoint:**

```text
/health/database/
```

**Example successful response:**

```json
{
  "database": "Connected",
  "status": "Healthy"
}
```

**Expected HTTP status:** `200 OK`

### Application Logs

Application logs are stored at:

```text
logs/application.log
```

The logs help with monitoring application activity and investigating errors.

## Testing and Troubleshooting

Manual testing was performed to verify important application workflows and identify issues.

### Manual Test Results

| Test ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC-001 | Valid customer login | Customer should log in and access dashboard | Login successful and dashboard loaded | Pass |
| TC-002 | Invalid customer login | Application should reject invalid credentials | Invalid credentials message displayed | Pass |
| TC-003 | Loan application submission | Loan application should be submitted successfully | Application submitted with Pending status | Pass |
| TC-004 | EMI calculation | EMI should be calculated correctly | Monthly EMI calculated as ₹8,884.88 | Pass |
| TC-005 | Database health check | Database connection should be healthy | Database Connected; status Healthy | Pass |
| TC-006 | Payment history | Payment details and receipt should be available | Payment displayed and PDF receipt downloaded | Pass |

### Troubleshooting Activities

**Issue 1: Customer dashboard profile-image error**

- Observed an error when opening the customer dashboard after login.
- Investigated the error message related to the missing profile image.
- Identified that the template attempted to access an image URL when no image was uploaded.
- Added a conditional check to handle customers without profile images.
- Verified that the dashboard loaded successfully after the fix.

**Issue 2: Database connectivity verification**

- Implemented a database health-check endpoint.
- Verified the database connection through the endpoint.
- Checked the JSON response to confirm the database status.

**Issue 3: Payment history and receipt verification**

- Tested EMI payment history.
- Verified payment amount, payment method, EMI number, and payment status.
- Downloaded and inspected the generated PDF receipt.

### Incident Documentation

| Incident ID | Issue | Type | Resolution |
|---|---|---|---|
| INC-001 | MySQL database connection failure | Simulated practice incident | Documented troubleshooting and database connectivity investigation steps |
| INC-002 | Customer dashboard profile-image error | Actual development issue | Added conditional image handling and verified dashboard functionality |

### Testing and Support Documents

- [Troubleshooting Guide](docs/troubleshooting-guide.md)
- [Incident Report](docs/incident-report.md)
- [Manual Test Cases](docs/test-cases.md)

## Technology Stack

| Area | Technology |
|---|---|
| Backend | Python, Django 5.2.9 |
| Frontend | HTML5, CSS, JavaScript, Django Templates |
| Database | MySQL |
| ORM | Django ORM |
| PDF Generation | ReportLab |
| Image Uploads | Django ImageField, Pillow |
| Logging | Python Logging |
| Environment Configuration | python-dotenv |
| Version Control | Git and GitHub |

## Project Structure

```text
loan-management-project/
│
├── loan_app/
│   ├── migrations/
│   ├── monitoring/
│   │   └── health.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py
│
├── loan_project/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── templates/
│   ├── home.html
│   ├── register.html
│   ├── login.html
│   ├── dashboard.html
│   ├── apply_loan.html
│   ├── loan_status.html
│   ├── admin_login.html
│   ├── admin_dashboard.html
│   ├── all_loans.html
│   ├── approve_loan.html
│   ├── emi_calculator.html
│   ├── emi_payment.html
│   ├── pay_emi.html
│   ├── payment_history.html
│   ├── emi_status.html
│   ├── loan_details.html
│   └── loan_analytics.html
│
├── docs/
│   ├── troubleshooting-guide.md
│   ├── incident-report.md
│   └── test-cases.md
│
├── logs/
├── media/
├── manage.py
├── .gitignore
└── README.md
```

## Data Models

The application defines four main Django models:

- **AccountHolder:** Stores customer profile, contact, address, identity-document, bank, and employment information.
- **LoanApplication:** Stores the loan type, requested amount, duration, purpose, application date, and status.
- **LoanApproval:** Stores the approved amount, interest rate, EMI, duration, and approval date.
- **Payment:** Stores EMI payment amount, payment method, payment date, and EMI number.

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Hamsa-C/loan-management-project.git
cd loan-management-project
```

### 2. Create and Activate a Virtual Environment

**Windows**

```powershell
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install "Django==5.2.9" mysqlclient Pillow reportlab python-dotenv
```

### 4. Configure MySQL

Make sure MySQL Server is installed and running.

Create the database:

```sql
CREATE DATABASE loan_project;
```

Configure your MySQL database connection and environment variables according to the settings in `loan_project/settings.py`.

Keep sensitive values such as database passwords and Django's `SECRET_KEY` in your local `.env` file. Do not commit `.env` to GitHub.

### 5. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create an Administrator Account

```bash
python manage.py createsuperuser
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

Open the application:

```text
http://127.0.0.1:8000/
```

Django administration:

```text
http://127.0.0.1:8000/admin/
```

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
| `/health/database/` | Database health check |

Some routes require an application session or a loan record ID. See `loan_app/urls.py` for the complete route definitions.

## Important Security Notes

This repository is a learning/demo project and should not be deployed with its current security configuration.

Before using real customer information or deploying it:

- Never store customer passwords as plain text. Use Django's authentication system and password hashing.
- Move the database password and Django secret key to environment variables.
- Rotate any credentials that have previously been committed to source control.
- Replace hard-coded administrator login logic with Django authentication, permissions, and role-based access control.
- Add authorization checks to every view that reads or changes a loan, approval, payment, receipt, or certificate.
- Validate and sanitize uploaded files and user-submitted data.
- Use `DEBUG = False`, configure `ALLOWED_HOSTS`, HTTPS, secure cookies, and Django's deployment checklist before production use.
- Do not use real Aadhaar, PAN, bank, or other sensitive personal data in a public demo.

## Future Improvements

- Add a `requirements.txt` file for reproducible installation.
- Expand automated testing for registration, loan approval, EMI calculations, and payments.
- Improve application error handling and monitoring.
- Add pagination, search, and filtering to administrator loan lists.
- Add payment gateway integration if actual online payments are required.
- Improve log monitoring and reporting.

## Author

**Hamsa C**

GitHub: [Hamsa-C](https://github.com/Hamsa-C)

Project Repository: [Loan Management System](https://github.com/Hamsa-C/loan-management-project)
