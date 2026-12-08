# Incident Management Report

## Project: Loan Management System

### 1. Incident Overview

| Field | Details |
|---|---|
| Incident ID | INC-001 |
| Incident Title | MySQL Database Connection Failure |
| Application | Loan Management System |
| Environment | Local Development |
| Component | MySQL Database |
| Severity | High (for this practice scenario) |
| Status | Resolved (after completing the exercise) |
| Incident Type | Database Connectivity |

### 2. Issue Description

The Loan Management System was unable to connect to the MySQL database.

As a result, database-dependent application features could not operate correctly.

### 3. Symptoms Observed

- Application displayed a database connection error.
- Database-dependent pages could not retrieve records.
- Database health-check endpoint returned an unhealthy response.
- Application logs recorded a database health-check failure.

### 4. Possible Root Causes

- MySQL service was stopped.
- Incorrect database credentials.
- Incorrect database name.
- Database server was unavailable.
- Incorrect database host or port configuration.

### 5. Investigation Steps

1. Checked whether the MySQL service was running.
2. Reviewed database configuration in the `.env` file.
3. Verified the database name and connection details.
4. Checked the database health-check endpoint.
5. Reviewed `logs/application.log` for error messages.
6. Identified the configuration or service issue.

### 6. Resolution Procedure

For this practice scenario:

1. Started the MySQL service if it was stopped.
2. Corrected the database configuration if required.
3. Verified that the configured database existed.
4. Restarted the Django development server.
5. Accessed the database health-check endpoint again.

### 7. Verification

The database health-check endpoint was tested:

`http://127.0.0.1:8000/health/database/`

Expected successful response:

```json
{
    "database": "Connected",
    "status": "Healthy"
}
```

The HTTP response should have status code `200`.

### 8. Preventive Measures

- Monitor database connectivity.
- Maintain application logs.
- Keep database credentials in environment variables.
- Verify MySQL service availability.
- Document database configuration and troubleshooting procedures.
- Test database connectivity after configuration changes.

### 9. Incident Closure

The incident can be marked resolved after the database connection is restored and the health-check endpoint returns a successful response.

**Incident ID:** INC-001  
**Application:** Loan Management System  
**Document Type:** Incident Management Report  
**Author:** Hamsa C

---

**Note:** This is a simulated incident report for learning purposes. Update the investigation findings and actual root cause after performing the exercise. Do not claim a real incident occurred.git status

## Incident INC-002: Dashboard Profile Image Error

- **Incident Type:** Application Error
- **Environment:** Local Development
- **Severity:** Medium
- **Status:** Resolved

### Issue
The customer dashboard displayed a Django ValueError:

`The 'profile_image' attribute has no file associated with it.`

### Root Cause
The dashboard template accessed `user.profile_image.url` without checking whether a profile image existed.

### Troubleshooting
1. Opened the dashboard template.
2. Identified the profile image reference.
3. Added a Django template condition to check whether the image exists.
4. Displayed a fallback message when no image was uploaded.
5. Refreshed the dashboard and verified that it loaded.

### Resolution
Added conditional image rendering using `{% if user.profile_image %}`.

### Result
Dashboard loaded successfully without the missing-image error.

### Preventive Action
Check optional file and image fields before accessing their URLs in Django templates.