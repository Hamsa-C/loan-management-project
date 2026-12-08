# Manual Test Cases – Loan Management System

## Project Details
- **Project:** Loan Management System
- **Testing Type:** Manual Testing
- **Environment:** Local Development
- **Application:** Django and MySQL

## Test Scenarios

| Test Case ID | Test Scenario | Test Steps | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| TC-001 | Customer Login | Enter valid username and password, then click Login. | Customer should log in successfully. | Login accepted and redirected to dashboard. Dashboard loaded successfully after fixing the profile image error. | pass |
| TC-002 | Invalid Login | Enter an incorrect password and click Login. | Application should display an appropriate error. |Application displayed "Invalid credentials" and did not allow login.  | Pass |
| TC-003 | Loan Application | Fill in the loan application form and submit it. | Loan application should be submitted successfully. | Personal loan application for ₹1,00,000 over 12 months was submitted and displayed in Loan Status as Pending. | Pass |
| TC-004 | EMI Calculation | Enter loan amount, interest rate and tenure. | EMI should be calculated correctly. | Expected and actual EMI matched at ₹8,884.88. | Pass |
| TC-005 | Database Health Check | Open `/health/database/` in the browser. | Database status should return Healthy when connected. | Database connected successfully; status returned Healthy. | Pass |
| TC-006 | Payment History | Open payment history for a customer. | Relevant payment records should be displayed. | Payment of ₹8,884.88 via UPI displayed with date and receipt download link. | Pass |

## Testing Notes
- Execute each test case in the local development environment.
- Record the actual result after execution.
- Mark the status as Pass or Fail based on the result.
- Report unexpected behavior for further investigation.

**Note:** All test cases are documented for practice. Update the actual result and status only after performing each test.