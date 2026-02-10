# Nkaizen Consulting Services - Employee Management System

## Complete Development Documentation

### Table of Contents
1. [Project Overview](#project-overview)
2. [Technology Stack](#technology-stack)
3. [Module Integration Journey](#module-integration-journey)
4. [Common Errors & Resolutions](#common-errors--resolutions)
5. [Database Schema](#database-schema)
6. [API Endpoints](#api-endpoints)
7. [Installation & Setup](#installation--setup)
8. [Usage Guide](#usage-guide)

---

## Project Overview

A comprehensive Employee Management System built with Flask (Python) backend and SQLite database. The system manages employee records, salary structures, attendance, loans, and payslip generation.

**Key Features:**
- User authentication with auto-generated User IDs
- Employee management with detailed records
- Salary structure management
- Attendance tracking
- Loan management with automatic deductions
- Payslip generation and PDF download

---

## Technology Stack

**Backend:**
- Python 3.x
- Flask (Web Framework)
- Flask-CORS (Cross-Origin Resource Sharing)

**Database:**
- SQLite3

**Frontend:**
- HTML5, CSS3, JavaScript
- jQuery
- Bootstrap 4
- Nkaizen Consulting Services Template

**PDF Generation:**
- ReportLab
- Pillow

---

## Module Integration Journey

### 1. Signup Module


**Implementation Steps:**
1. Created `users` table with 17 fields
2. Implemented auto-generated User ID: `NK + 4 random digits + FirstName + LastName`
3. Password hashing using SHA-256
4. Email validation using regex
5. Created `/signup` route and `/api/signup` POST endpoint

**Files Created:**
- `templates/signup.html` - Signup form with all fields
- Database table: `users`

**Key Features:**
- Auto-generated unique User ID
- Secure password hashing
- Email format validation
- All 17 form fields stored in database

---

### 2. Login Module

**Implementation Steps:**
1. Created login page with User ID and Password fields
2. Implemented session management with Flask sessions
3. Added `/api/login` POST endpoint
4. Created `/api/session` GET endpoint for session validation
5. Added `/logout` POST endpoint

**Files Created:**
- `templates/login.html` - Login form

**Key Features:**
- Session-based authentication
- User ID-based login (not email)
- Password verification with SHA-256
- Session data stored: user_id, first_name, last_name, email, role

**Error Encountered:**
- **Issue**: Session not persisting across pages
- **Resolution**: Added `app.secret_key` and imported `session` from Flask

---

### 3. Dashboard Module

**Implementation Steps:**
1. Created dashboard with user information display
2. Added session check on page load
3. Implemented logout functionality
4. Created navigation sidebar with all modules

**Files Created:**
- `templates/dashboard.html` - Main dashboard

**Key Features:**
- Displays user account information
- Session-based access control
- Navigation to all modules
- Logout functionality

---

### 4. Employee Details Module

**Implementation Steps:**
1. Created `employees` table with 20+ fields
2. Implemented DataTable for employee listing
3. Added modal for adding new employees
4. Created API endpoints: GET, POST, DELETE
5. Integrated with Flask backend

**Files Created:**
- `templates/emp-details.html` - Employee management page
- Database table: `employees`

**API Endpoints:**
- `GET /emp-details` - Serve page
- `GET /api/employees` - Get all employees
- `POST /api/employees` - Add new employee
- `DELETE /api/employees/<id>` - Delete employee

**Key Features:**
- DataTable with search and pagination
- Add employee modal
- Delete functionality
- Session-based authentication

---

### 5. Employee Salary Structure Module

**Implementation Steps:**
1. Copied original `empsal.html` with ALL 50+ salary fields
2. Created `employee_salary` table
3. Integrated employee dropdown from database
4. Auto-fill employee name on selection
5. Save all salary fields to database

**Files Created:**
- `templates/emp-salary.html` - Salary structure page
- Database table: `employee_salary`

**API Endpoints:**
- `GET /emp-salary` - Serve page
- `GET /api/salary` - Get salary records
- `POST /api/salary` - Save salary structure

**Errors Encountered:**
1. **Issue**: Field ID mismatch (txtOT Rate vs txtOTRate)
   - **Resolution**: Fixed field IDs to match JavaScript expectations

2. **Issue**: Static HTML page loading instead of Flask template
   - **Resolution**: Added route to `before_request` handler

3. **Issue**: Save button not working
   - **Resolution**: Fixed JavaScript to use correct field IDs and API endpoint

**Key Features:**
- 50+ salary fields including basic, allowances, deductions
- Employee dropdown populated from database
- Auto-fill employee name
- All fields saved to database

---

### 6. Attendance Module

**Implementation Steps:**
1. Created `attendance` table with 25+ fields
2. Copied original attendance.html
3. Integrated with Flask backend
4. Fixed field IDs for JavaScript compatibility
5. Added save functionality

**Files Created:**
- `templates/attendance.html` - Attendance page
- Database table: `attendance`

**API Endpoints:**
- `GET /attendance` - Serve page
- `GET /api/attendance` - Get attendance records
- `POST /api/attendance` - Save attendance
- `DELETE /api/attendance/<id>` - Delete record

**Errors Encountered:**
1. **Issue**: Field ID had wrong name (txtEmpName)
   - **Resolution**: Fixed field ID to match JavaScript

2. **Issue**: Route not working, getting static HTML
   - **Resolution**: Added `/attendance` to before_request handler

3. **Issue**: Save button not responding
   - **Resolution**: Changed link to button with proper ID and JavaScript handler

**Key Features:**
- 25+ fields for time tracking, leave, financial details
- Employee dropdown integration
- Save and delete functionality
- Session-based authentication

---

### 7. Loans Module


**Implementation Steps:**
1. Created `loans` table with loan management fields
2. Copied and integrated loans.html
3. Changed Emp ID to dropdown (populated from employees)
4. Auto-generate loan number (LN + 4 random digits)
5. Auto-fill employee name on selection
6. Implemented save functionality

**Files Created:**
- `templates/loans.html` - Loans management page
- Database table: `loans`

**API Endpoints:**
- `GET /loans` - Serve page
- `GET /api/loans` - Get loan records
- `POST /api/loans` - Add new loan
- `DELETE /api/loans/<id>` - Delete loan

**Errors Encountered:**
1. **Issue**: Failed to load employees dropdown
   - **Resolution**: API returns `{employees: [...]}` but JavaScript expected array directly
   - **Fix**: Changed JavaScript to access `data.employees` instead of `data`

2. **Issue**: Field name mismatch (first_name vs emp_name)
   - **Resolution**: Employees table uses `emp_name` not `first_name`/`last_name`
   - **Fix**: Updated JavaScript to use correct field names

3. **Issue**: Session check redirecting to signup
   - **Resolution**: `/api/session` endpoint didn't exist
   - **Fix**: Added session endpoint and session management to login

4. **Issue**: Save validation error - "Employee ID, Loan Amount, Loan Type, and Number of Installments are required"
   - **Resolution**: JavaScript sending snake_case but backend expecting camelCase
   - **Fix**: Changed JavaScript field names from `loan_no` to `loanNo`, `emp_id` to `empId`, etc.

**Key Features:**
- Employee dropdown from database
- Auto-generated loan number
- Auto-fill employee name
- Loan type selection
- Installment tracking
- Remaining amount calculation

---

### 8. Payslip Module

**Implementation Steps:**
1. Created `payslips` table
2. Implemented payslip generation logic
3. Auto-calculate salary from employee_salary table
4. Auto-deduct loans from active loan records
5. Generate payslips for all active employees
6. Implemented PDF download with ReportLab

**Files Created:**
- `templates/payslip.html` - Payslip generation page
- Database table: `payslips`

**API Endpoints:**
- `GET /payslip` - Serve page
- `GET /api/payslips` - Get payslip records
- `POST /api/payslips/generate` - Generate payslips
- `GET /api/payslips/download` - Download as PDF

**Errors Encountered:**
1. **Issue**: Download button showing "functionality will be implemented soon"
   - **Resolution**: Implemented CSV download first, then upgraded to PDF

2. **Issue**: PDF generation library not installed
   - **Resolution**: Installed `reportlab` and `pillow` using pip

**Key Features:**
- Month and Year selection
- Optional Client ID/Name filtering
- Payment type options (All, Only Duties, Only OTs)
- Auto-calculate gross salary from employee_salary
- Auto-deduct active loans
- Generate payslips for all active employees
- Professional PDF format with:
  - Company header
  - Employee details
  - Earnings and Deductions table
  - Net Salary highlighted
  - Generated timestamp
- Download as PDF with proper formatting

---

## Common Errors & Resolutions

### 1. Static HTML Loading Instead of Flask Template

**Error**: When clicking navigation links, static HTML files load instead of Flask templates

**Cause**: Flask's static file serving takes precedence over routes

**Resolution**:
```python
@app.before_request
def handle_routes():
    if request.path == '/emp-salary' or request.path == '/emp-salary/':
        return None  # Let Flask handle through route
    if request.path == '/empsal.html':
        return render_template('emp-salary.html')
```

---

### 2. Field ID Mismatches

**Error**: JavaScript cannot find form fields, save button not working

**Cause**: HTML field IDs don't match JavaScript selectors (e.g., spaces in IDs)

**Resolution**: 
- Fixed field IDs to remove spaces: `txtOT Rate` → `txtOTRate`
- Updated JavaScript to use correct IDs

---

### 3. API Data Structure Mismatch

**Error**: "Failed to load employees" or data not displaying

**Cause**: Backend returns `{success: true, employees: [...]}` but frontend expects array directly

**Resolution**:
```javascript
// Before (Wrong)
data.forEach(emp => { ... })

// After (Correct)
const employees = data.employees || [];
employees.forEach(emp => { ... })
```

---

### 4. Session Management Issues

**Error**: Pages redirect to signup even when logged in

**Cause**: Session not configured properly

**Resolution**:
```python
# Add to app.py
from flask import session
app.secret_key = 'your-secret-key-here'
CORS(app, supports_credentials=True)

# In login endpoint
session['logged_in'] = True
session['user_id'] = user['user_id']
# ... store other session data
```

---

### 5. Field Name Convention Mismatch

**Error**: Backend validation fails even with all fields filled

**Cause**: JavaScript sends snake_case but backend expects camelCase

**Resolution**:
```javascript
// Backend expects camelCase
const data = {
    empId: empId,           // Not emp_id
    loanAmount: amount,     // Not loan_amount
    loanType: type          // Not loan_type
}
```

---

### 6. Employee Table Field Names

**Error**: Cannot access first_name and last_name fields

**Cause**: Employees table uses single `emp_name` field, not separate first/last names

**Resolution**: Updated all JavaScript to use `emp_name` instead of `first_name` and `last_name`

---

## Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT UNIQUE NOT NULL,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    father_name TEXT,
    date_of_birth TEXT,
    gender TEXT,
    mobile TEXT,
    personal_email TEXT,
    office_email TEXT,
    address TEXT,
    city TEXT,
    state TEXT,
    pincode TEXT,
    branch_name TEXT,
    designation TEXT,
    department TEXT,
    password_hash TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

### Employees Table
```sql
CREATE TABLE employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    emp_id TEXT UNIQUE NOT NULL,
    emp_name TEXT NOT NULL,
    father_name TEXT,
    designation TEXT,
    epf_no TEXT,
    uan_no TEXT,
    esi_no TEXT,
    aadhar_no TEXT,
    bank_account TEXT,
    bank_name TEXT,
    ifsc_code TEXT,
    doj TEXT,
    dob TEXT,
    dol TEXT,
    doe TEXT,
    unit_name TEXT,
    mobile TEXT,
    email TEXT,
    address TEXT,
    status TEXT DEFAULT 'Active',
    created_by TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

### Employee Salary Table
```sql
CREATE TABLE employee_salary (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    emp_id TEXT NOT NULL,
    status TEXT DEFAULT 'Active',
    from_date TEXT,
    basic REAL DEFAULT 0,
    cca REAL DEFAULT 0,
    wa REAL DEFAULT 0,
    spl_allowance REAL DEFAULT 0,
    travelling_allowance REAL DEFAULT 0,
    -- ... 50+ more salary fields
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (emp_id) REFERENCES employees(emp_id)
)
```

### Attendance Table
```sql
CREATE TABLE attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    emp_id TEXT NOT NULL,
    emp_name TEXT,
    from_date TEXT,
    to_date TEXT,
    -- ... 25+ attendance fields
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (emp_id) REFERENCES employees(emp_id)
)
```

### Loans Table
```sql
CREATE TABLE loans (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    loan_no TEXT UNIQUE,
    emp_id TEXT NOT NULL,
    emp_name TEXT,
    loan_amount REAL NOT NULL,
    loan_type TEXT NOT NULL,
    no_of_installments INTEGER NOT NULL,
    loan_cutting_month TEXT,
    loan_issue_date TEXT,
    description TEXT,
    remaining_amount REAL,
    status TEXT DEFAULT 'Active',
    created_by TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (emp_id) REFERENCES employees(emp_id)
)
```

### Payslips Table
```sql
CREATE TABLE payslips (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    payslip_no TEXT UNIQUE,
    emp_id TEXT NOT NULL,
    emp_name TEXT,
    month TEXT NOT NULL,
    year TEXT NOT NULL,
    client_id TEXT,
    client_name TEXT,
    basic_salary REAL DEFAULT 0,
    allowances REAL DEFAULT 0,
    overtime REAL DEFAULT 0,
    deductions REAL DEFAULT 0,
    loan_deduction REAL DEFAULT 0,
    net_salary REAL DEFAULT 0,
    payment_type TEXT,
    status TEXT DEFAULT 'Generated',
    generated_by TEXT,
    generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (emp_id) REFERENCES employees(emp_id)
)
```

---

## API Endpoints

### Authentication
- `GET /` - Serve signup page
- `POST /api/signup` - Register new user
- `GET /login` - Serve login page
- `POST /api/login` - Authenticate user
- `GET /api/session` - Check session status
- `POST /logout` - Clear session

### Dashboard
- `GET /dashboard` - Serve dashboard page

### Employees
- `GET /emp-details` - Serve employee details page
- `GET /api/employees` - Get all employees
- `POST /api/employees` - Add new employee
- `DELETE /api/employees/<id>` - Delete employee

### Salary
- `GET /emp-salary` - Serve salary structure page
- `GET /api/salary` - Get salary records
- `POST /api/salary` - Save salary structure

### Attendance
- `GET /attendance` - Serve attendance page
- `GET /api/attendance` - Get attendance records
- `POST /api/attendance` - Save attendance
- `DELETE /api/attendance/<id>` - Delete attendance

### Loans
- `GET /loans` - Serve loans page
- `GET /api/loans` - Get loan records
- `POST /api/loans` - Add new loan
- `DELETE /api/loans/<id>` - Delete loan

### Payslips
- `GET /payslip` - Serve payslip page
- `GET /api/payslips` - Get payslip records (with filters)
- `POST /api/payslips/generate` - Generate payslips
- `GET /api/payslips/download` - Download payslips as PDF

---

## Installation & Setup

### Prerequisites
- Python 3.x
- pip (Python package manager)

### Installation Steps

1. **Clone or download the project**
```bash
cd "Web Application"
```

2. **Install required packages**
```bash
pip install flask flask-cors reportlab pillow
```

3. **Run the application**
```bash
python app.py
```

4. **Access the application**
- Open browser and navigate to: `http://localhost:5000`
- The database will be automatically initialized on first run

---

## Usage Guide

### 1. User Registration
1. Navigate to `http://localhost:5000`
2. Fill in all 17 signup fields
3. User ID will be auto-generated: `NK + 4 digits + FirstName + LastName`
4. Password will be securely hashed
5. Click "Sign Up"

### 2. Login
1. Navigate to `http://localhost:5000/login`
2. Enter your User ID (not email)
3. Enter your password
4. Click "Login"
5. You'll be redirected to the dashboard

### 3. Add Employee
1. From dashboard, click "Employees Details"
2. Click "Add Employee" button
3. Fill in employee information
4. Click "Save"
5. Employee appears in the table

### 4. Set Employee Salary
1. Click "Employee Salary Structure"
2. Select employee from dropdown
3. Employee name auto-fills
4. Enter all salary components (50+ fields)
5. Click "Save"

### 5. Record Attendance
1. Click "Attendance"
2. Select employee
3. Enter from/to dates
4. Fill in attendance details
5. Click "Save"

### 6. Add Loan
1. Click "Loans"
2. Select employee from dropdown
3. Loan number auto-generates
4. Enter loan amount, type, installments
5. Click "Save"

### 7. Generate Payslips
1. Click "Payslip"
2. Select Month and Year
3. Optionally enter Client ID/Name
4. Click "Generate Payment"
5. System auto-calculates:
   - Basic salary from employee_salary
   - Loan deductions from active loans
   - Net salary (gross - deductions)
6. Payslips appear in table

### 8. Download Payslips
1. After generating payslips
2. Ensure Month and Year are selected
3. Click "Download"
4. PDF file downloads with professional format
5. Each employee gets a separate page

---

## Project Structure

```
Web Application/
├── app.py                          # Main Flask application
├── users.db                        # SQLite database
├── README.md                       # This documentation
├── PROJECT_DOCUMENTATION.md        # Technical documentation
├── templates/                      # Flask templates
│   ├── signup.html
│   ├── login.html
│   ├── dashboard.html
│   ├── emp-details.html
│   ├── emp-salary.html
│   ├── attendance.html
│   ├── loans.html
│   └── payslip.html
├── css/                           # Stylesheets
│   ├── bootstrap.min.css
│   ├── layout.min.css
│   └── fonts.min.css
├── js/                            # JavaScript files
│   ├── jquery.3.2.1.min.js
│   ├── bootstrap.min.js
│   └── layout.min.js
└── images/                        # Images and icons
    ├── nk-logo-sm.png
    └── ...
```

---

## Key Learnings & Best Practices

### 1. Flask Route Precedence
- Static files take precedence over routes
- Use `before_request` handler to override static file serving
- Always use leading `/` in static file paths: `/images/` not `images/`

### 2. Session Management
- Always set `app.secret_key` for sessions
- Enable CORS with credentials: `CORS(app, supports_credentials=True)`
- Store minimal data in session (IDs, names, not sensitive data)

### 3. API Design
- Return consistent JSON structure: `{success: bool, data: ..., message: str}`
- Use proper HTTP status codes (200, 201, 400, 404, 500)
- Validate all inputs on backend

### 4. Frontend-Backend Communication
- Match field naming conventions (camelCase vs snake_case)
- Always check API response structure before accessing data
- Use console.log for debugging API responses

### 5. Database Design
- Use foreign keys for referential integrity
- Add timestamps for audit trails
- Use TEXT for dates (SQLite limitation)
- Set default values for optional fields

### 6. Error Handling
- Always wrap database operations in try-catch
- Log errors to console for debugging
- Return user-friendly error messages
- Close database connections in finally blocks

---

## Future Enhancements

1. **User Roles & Permissions**
   - Admin, Manager, Employee roles
   - Role-based access control

2. **Advanced Reporting**
   - Monthly salary reports
   - Attendance reports
   - Loan status reports

3. **Email Notifications**
   - Payslip email delivery
   - Loan reminder emails
   - Birthday notifications

4. **Data Export**
   - Excel export for all modules
   - Bulk data import

5. **Dashboard Analytics**
   - Employee count charts
   - Salary distribution graphs
   - Attendance trends

6. **Mobile Responsive**
   - Optimize for mobile devices
   - Touch-friendly interfaces

---

## Support & Maintenance

**Developer**: Kiro AI Assistant  
**Organization**: Nkaizen Consulting Services  
**Last Updated**: February 2026

For issues or questions, refer to this documentation or check the Flask server logs for detailed error messages.

---

## License

Proprietary - Nkaizen Consulting Services  
All rights reserved.


---

## Deployment Guide

### Option 1: Deploy to Render (Free)

1. **Push to GitHub:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
   git push -u origin main
   ```

2. **Deploy on Render:**
   - Go to [render.com](https://render.com)
   - Sign up/Login with GitHub
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Configure:
     - **Name**: nkaizen-employee-management
     - **Environment**: Python 3
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `python app.py`
   - Click "Create Web Service"
   - Your app will be live at: `https://your-app-name.onrender.com`

### Option 2: Deploy to PythonAnywhere (Free)

1. **Sign up at [pythonanywhere.com](https://www.pythonanywhere.com)**

2. **Upload your code:**
   - Use "Files" tab to upload your project
   - Or clone from GitHub

3. **Install dependencies:**
   ```bash
   pip install --user flask flask-cors reportlab pillow
   ```

4. **Configure Web App:**
   - Go to "Web" tab
   - Click "Add a new web app"
   - Choose "Flask"
   - Set source code directory
   - Edit WSGI configuration file

5. **Reload and access your app**

### Option 3: Deploy to Heroku

1. **Create `Procfile`:**
   ```
   web: python app.py
   ```

2. **Push to GitHub and connect to Heroku:**
   - Create Heroku account
   - Create new app
   - Connect GitHub repository
   - Enable automatic deploys
   - Your app will be live at: `https://your-app-name.herokuapp.com`

### Option 4: Deploy to Railway (Free)

1. **Push to GitHub**

2. **Deploy on Railway:**
   - Go to [railway.app](https://railway.app)
   - Sign up with GitHub
   - Click "New Project" → "Deploy from GitHub repo"
   - Select your repository
   - Railway auto-detects Python and deploys
   - Your app will be live with a generated URL

### Important Notes for Public Deployment

⚠️ **Security Considerations:**

1. **Change the secret key** in `app.py`:
   ```python
   app.secret_key = os.environ.get('SECRET_KEY', 'your-random-secret-key-here')
   ```

2. **Use environment variables** for sensitive data

3. **Enable HTTPS** (most platforms provide this automatically)

4. **Add rate limiting** to prevent abuse

5. **Use a production database** (PostgreSQL instead of SQLite for production)

6. **Set DEBUG=False** for production:
   ```python
   app.run(debug=False, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
   ```

### Environment Variables

For production, set these environment variables:
- `SECRET_KEY`: Random secret key for session encryption
- `PORT`: Port number (usually provided by hosting platform)
- `DATABASE_URL`: Database connection string (if using PostgreSQL)

---

## Quick Start for GitHub

```bash
# Navigate to project directory
cd "Web Application"

# Initialize git repository
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: Nkaizen Employee Management System"

# Create repository on GitHub (via web interface)
# Then connect and push:
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git branch -M main
git push -u origin main
```

---

## Testing Locally Before Deployment

```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py

# Access at http://localhost:5000
```

---

## Recommended: Use Production WSGI Server

For production, use Gunicorn instead of Flask's built-in server:

1. **Add to requirements.txt:**
   ```
   gunicorn==21.2.0
   ```

2. **Update start command:**
   ```bash
   gunicorn app:app
   ```

3. **Or create `Procfile`:**
   ```
   web: gunicorn app:app
   ```

---

## Support

For issues or questions:
- Check the [README.md](README.md) documentation
- Review the [PROJECT_DOCUMENTATION.md](PROJECT_DOCUMENTATION.md)
- Check Flask server logs for errors

---

## License

Proprietary - Nkaizen Consulting Services
