# Nkaizen Consulting Services - Web Application Documentation

## Project Overview

A complete employee and salary management system built with Flask (Python) backend and SQLite database. The application provides user authentication, employee management, and comprehensive salary structure tracking.

---

## Technology Stack

- **Backend**: Python 3.x with Flask framework
- **Database**: SQLite
- **Frontend**: HTML5, CSS3, Bootstrap, JavaScript (ES6+)
- **Authentication**: Session-based with SHA-256 password hashing
- **Server**: Flask development server (port 5000)

---

## Project Structure

```
Web Application/
├── app.py                          # Main Flask application
├── users.db                        # SQLite database
├── requirements.txt                # Python dependencies
├── templates/                      # Flask templates
│   ├── signup.html                # User registration
│   ├── login.html                 # User login
│   ├── dashboard.html             # Main dashboard
│   ├── emp-details.html           # Employee management
│   └── emp-salary.html            # Salary structure (50+ fields)
├── css/                           # Stylesheets
├── js/                            # JavaScript files
├── images/                        # Static images
└── fonts/                         # Font files
```

---

## Database Schema

### 1. Users Table
Stores user account information for system access.

**Fields:**
- `id` (INTEGER PRIMARY KEY)
- `user_id` (TEXT UNIQUE) - Auto-generated: NK + 4 random digits + FirstName + LastName
- `first_name` (TEXT)
- `last_name` (TEXT)
- `pan_no` (TEXT)
- `gst_no` (TEXT)
- `registration_no` (TEXT)
- `licence_details` (TEXT)
- `state` (TEXT)
- `branch_name` (TEXT)
- `address_details` (TEXT)
- `responsible_person` (TEXT)
- `responsible_contact` (TEXT)
- `responsible_email` (TEXT)
- `office_email` (TEXT)
- `office_contact` (TEXT)
- `office_location` (TEXT)
- `postal_code` (TEXT)
- `password_hash` (TEXT) - SHA-256 hashed
- `created_at` (TIMESTAMP)

### 2. Employees Table
Stores employee personal and employment information.

**Fields:**
- `id` (INTEGER PRIMARY KEY)
- `emp_id` (TEXT UNIQUE) - Employee identifier
- `emp_name` (TEXT)
- `father_name` (TEXT)
- `designation` (TEXT)
- `epf_no` (TEXT) - Employee Provident Fund number
- `uan_no` (TEXT) - Universal Account Number
- `esi_no` (TEXT) - Employee State Insurance number
- `aadhar_no` (TEXT) - Aadhar card number
- `bank_account` (TEXT)
- `bank_name` (TEXT)
- `ifsc_code` (TEXT)
- `doj` (TEXT) - Date of Joining
- `dob` (TEXT) - Date of Birth
- `dol` (TEXT) - Date of Leaving
- `doe` (TEXT) - Date of Exit
- `unit_name` (TEXT)
- `mobile` (TEXT)
- `email` (TEXT)
- `address` (TEXT)
- `status` (TEXT DEFAULT 'Active')
- `created_by` (TEXT)
- `created_at` (TIMESTAMP)

### 3. Employee Salary Table
Stores comprehensive salary structure with 50+ allowance fields.

**Fields:**
- `id` (INTEGER PRIMARY KEY)
- `emp_id` (TEXT) - Foreign key to employees table
- `status` (TEXT DEFAULT 'Active')
- `from_date` (TEXT)
- `to_date` (TEXT)
- `basic` (REAL)
- `hra` (REAL) - House Rent Allowance
- `da` (REAL) - Dearness Allowance
- `conveyance` (REAL)
- `cca` (REAL) - City Compensatory Allowance
- `wa` (REAL) - Washing Allowance
- `la` (REAL) - Leave Allowance
- `qa` (REAL) - Qualification Allowance
- `cs` (REAL) - Compensatory Support
- `rc` (REAL) - Reimbursement Charges
- `spl_allowance` (REAL) - Special Allowance
- `gratuity` (REAL)
- `bonus` (REAL)
- `nbonus` (TEXT) - Bonus frequency (Monthly/Quarterly/Half yearly/Yearly)
- `nfhs` (REAL) - Night Shift Hours
- `nhs_rate` (REAL) - Night Shift Rate
- `nots` (TEXT) - Number of OT shifts
- `no_of_days` (TEXT) - Working days calculation
- `nnhs` (TEXT) - Night shift calculation
- `ot_rate` (REAL) - Overtime rate
- `ot_esic_days` (TEXT) - OT ESIC calculation days
- `ot_esic_wages` (REAL)
- `service_weightage` (REAL)
- `rank_allowance` (REAL)
- `travelling_allowance` (REAL)
- `medical_allowance` (REAL)
- `telephone_allowance` (REAL)
- `mobile_allowance` (REAL)
- `meals` (REAL)
- `food_allowance` (REAL)
- `hardship_allowance` (REAL)
- `service_charge` (REAL)
- `reimbursement` (REAL)
- `paid_holiday_allowance` (REAL)
- `addl_4hr` (REAL) - Additional 4 hours allowance
- `rel_allowance` (REAL) - Relief Allowance
- `qtr_allowance` (REAL) - Quarter Allowance
- `site_allowance` (REAL)
- `gun_allowance` (REAL)
- `gun_allowance_type` (TEXT) - Monthly/Monthly(spl)
- `fire_allowance` (REAL)
- `pf_pay_rate` (REAL) - Provident Fund pay rate
- `pf_no_of_days` (TEXT) - PF calculation days
- `esi_pay_rate` (REAL) - ESI pay rate
- `sum` (REAL) - Total sum
- `gross_salary` (REAL) - Calculated gross salary
- `created_by` (TEXT)
- `created_at` (TIMESTAMP)

---

## API Endpoints

### Authentication

#### POST /api/signup
Register a new user account.

**Request Body:**
```json
{
  "userId": "NK1234JohnDoe",
  "firstName": "John",
  "lastName": "Doe",
  "panNo": "ABCDE1234F",
  "gstNo": "29ABCDE1234F1Z5",
  "registrationNo": "REG123",
  "licenceDetails": "LIC456",
  "state": "Karnataka",
  "branchName": "Bangalore",
  "addressDetails": "123 Main St",
  "responsiblePerson": "Jane Doe",
  "responsibleContact": "9876543210",
  "responsibleEmail": "jane@example.com",
  "officeEmail": "office@example.com",
  "officeContact": "9876543211",
  "officeLocation": "Bangalore",
  "postalCode": "560001",
  "password": "SecurePass123"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Signup successful!",
  "user": {
    "id": 1,
    "user_id": "NK1234JohnDoe",
    "first_name": "John",
    "last_name": "Doe",
    "office_email": "office@example.com"
  }
}
```

#### POST /api/login
Authenticate user and create session.

**Request Body:**
```json
{
  "userId": "NK1234JohnDoe",
  "password": "SecurePass123"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Login successful!",
  "user": {
    "id": 1,
    "user_id": "NK1234JohnDoe",
    "first_name": "John",
    "last_name": "Doe",
    "office_email": "office@example.com",
    "state": "Karnataka",
    "branch_name": "Bangalore"
  }
}
```

### Employee Management

#### GET /api/employees
Retrieve all employees.

**Response:**
```json
{
  "success": true,
  "employees": [
    {
      "id": 1,
      "emp_id": "EMP001",
      "emp_name": "John Smith",
      "father_name": "Robert Smith",
      "designation": "Security Guard",
      "epf_no": "EPF123",
      "uan_no": "UAN456",
      "esi_no": "ESI789",
      "aadhar_no": "1234-5678-9012",
      "bank_account": "1234567890",
      "bank_name": "HDFC Bank",
      "ifsc_code": "HDFC0001234",
      "doj": "2024-01-01",
      "dob": "1990-05-15",
      "unit_name": "Bangalore Unit",
      "mobile": "9876543210",
      "email": "john@example.com",
      "status": "Active",
      "created_at": "2024-01-01 10:00:00"
    }
  ],
  "total": 1
}
```

#### POST /api/employees
Add a new employee.

**Request Body:**
```json
{
  "empId": "EMP001",
  "empName": "John Smith",
  "fatherName": "Robert Smith",
  "designation": "Security Guard",
  "epfNo": "EPF123",
  "uanNo": "UAN456",
  "esiNo": "ESI789",
  "aadharNo": "1234-5678-9012",
  "bankAccount": "1234567890",
  "bankName": "HDFC Bank",
  "ifscCode": "HDFC0001234",
  "doj": "2024-01-01",
  "dob": "1990-05-15",
  "unitName": "Bangalore Unit",
  "mobile": "9876543210",
  "email": "john@example.com",
  "address": "123 Main St",
  "createdBy": "NK1234JohnDoe"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Employee added successfully!",
  "employee": {
    "id": 1,
    "emp_id": "EMP001",
    "emp_name": "John Smith"
  }
}
```

#### DELETE /api/employees/<id>
Delete an employee by ID.

**Response:**
```json
{
  "success": true,
  "message": "Employee deleted successfully"
}
```

### Salary Management

#### GET /api/salary
Retrieve all salary structures.

**Response:**
```json
{
  "success": true,
  "salaries": [
    {
      "id": 1,
      "emp_id": "EMP001",
      "emp_name": "John Smith",
      "status": "Active",
      "from_date": "2024-01-01",
      "basic": 15000,
      "hra": 5000,
      "da": 2000,
      "gross_salary": 25000,
      "created_at": "2024-01-01 10:00:00"
    }
  ],
  "total": 1
}
```

#### POST /api/salary
Add employee salary structure with all allowances.

**Request Body:**
```json
{
  "empId": "EMP001",
  "status": "Active",
  "fromDate": "2024-01-01",
  "toDate": "2024-12-31",
  "basic": 15000,
  "hra": 5000,
  "da": 2000,
  "conveyance": 1000,
  "cca": 500,
  "wa": 300,
  "la": 200,
  "splAllowance": 1000,
  "travellingAllowance": 800,
  "medicalAllowance": 500,
  "mobileAllowance": 300,
  "foodAllowance": 400,
  "bonus": 2000,
  "gratuity": 1500,
  "otRate": 100,
  "gunAllowance": 500,
  "fireAllowance": 500,
  "createdBy": "NK1234JohnDoe"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Salary structure added successfully!",
  "salary": {
    "id": 1,
    "emp_id": "EMP001",
    "gross_salary": 31500
  }
}
```

---

## Application Routes

### Public Routes
- `GET /` - Signup page
- `GET /signup` - Signup page
- `GET /login` - Login page

### Protected Routes (Require Authentication)
- `GET /dashboard` - Main dashboard
- `GET /emp-details` - Employee management page
- `GET /emp-salary` - Employee salary structure page

### Static File Routes
- `/css/<filename>` - CSS files
- `/js/<filename>` - JavaScript files
- `/images/<filename>` - Image files
- `/fonts/<filename>` - Font files

---

## Key Features

### 1. User Authentication
- **Auto-generated User ID**: Format `NK + 4 random digits + FirstName + LastName`
- **Password Security**: SHA-256 hashing
- **Session Management**: Browser sessionStorage for user data
- **Login Validation**: User ID and password verification

### 2. Employee Management
- **CRUD Operations**: Create, Read, Delete employees
- **Comprehensive Fields**: 20+ employee data fields
- **DataTable Integration**: Search, sort, and pagination
- **Modal Forms**: Add employee with validation
- **Status Tracking**: Active/Inactive employee status

### 3. Salary Structure Management
- **50+ Salary Components**: Complete allowance breakdown
- **Employee Dropdown**: Auto-populated from employees table
- **Auto-fill Name**: Employee name fills automatically on selection
- **Flexible Calculations**: Multiple calculation methods (Gen, G-S, G-4, P.Hr, P.Day, etc.)
- **Date Range**: From/To date for salary periods
- **Gross Salary**: Automatic calculation of total salary
- **Form Validation**: Required field checks before save

---

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Installation Steps

1. **Install Dependencies**
```bash
cd "Web Application"
pip install -r requirements.txt
```

2. **Initialize Database**
The database is automatically initialized on first run.

3. **Start the Server**
```bash
python app.py
```

4. **Access the Application**
Open browser and navigate to: `http://localhost:5000`

---

## Usage Workflow

### 1. User Registration
1. Navigate to `http://localhost:5000`
2. Fill in all 17 registration fields
3. User ID is auto-generated
4. Click "SIGN UP"
5. Redirected to login page

### 2. User Login
1. Enter User ID (e.g., NK1234JohnDoe)
2. Enter Password
3. Click "LOGIN"
4. Redirected to Dashboard

### 3. Add Employee
1. From Dashboard, click "Employees" → "Employees Details"
2. Click "Add New Employee" button
3. Fill employee information (minimum: Employee ID and Name)
4. Click "Save Employee"
5. Employee appears in the table

### 4. Add Salary Structure
1. From Dashboard, click "Employees" → "Employee Salary Structure"
2. Select Employee from dropdown
3. Employee name auto-fills
4. Fill required fields: From Date, To Date, Basic salary
5. Fill additional allowances as needed (50+ fields available)
6. Click "Save"
7. Salary structure saved to database

---

## Technical Implementation Details

### Frontend Integration
- **Session Storage**: User data stored in browser sessionStorage
- **AJAX Requests**: Fetch API for backend communication
- **Dynamic Dropdowns**: Employee list populated via API
- **Form Validation**: Client-side validation before submission
- **Responsive Design**: Bootstrap framework for mobile compatibility

### Backend Architecture
- **Flask Routes**: RESTful API endpoints
- **SQLite Database**: Lightweight, file-based database
- **CORS Enabled**: Cross-Origin Resource Sharing for API access
- **Error Handling**: Try-catch blocks with proper error messages
- **Data Validation**: Server-side validation for all inputs

### Security Features
- **Password Hashing**: SHA-256 algorithm
- **SQL Injection Prevention**: Parameterized queries
- **Session Validation**: Check user session on protected routes
- **Input Sanitization**: Strip whitespace and validate data types

---

## Troubleshooting

### Common Issues

#### 1. Save Button Not Working
**Problem**: Clicking save does nothing
**Solution**: 
- Check browser console for JavaScript errors (F12)
- Verify all required fields are filled
- Ensure employee is selected from dropdown
- Check that Flask server is running

#### 2. Dashboard 404 Error
**Problem**: "Not Found" error when accessing dashboard
**Solution**:
- Access via `http://localhost:5000/dashboard` (not `dashboard.html`)
- Clear browser cache (Ctrl+F5)
- Verify Flask server is running
- Check that templates/dashboard.html exists

#### 3. Employee Dropdown Empty
**Problem**: No employees in dropdown
**Solution**:
- Add employees first via "Employees Details" page
- Check browser console for API errors
- Verify `/api/employees` endpoint is working
- Check database has employee records

#### 4. Field ID Errors
**Problem**: "Cannot read properties of null" error
**Solution**:
- Verify all form field IDs match JavaScript code
- Check for spaces in field IDs (e.g., `txtOT Rate` vs `txtOTRate`)
- Ensure template file is properly loaded

---

## Database Maintenance

### Backup Database
```bash
copy users.db users_backup.db
```

### View Database Contents
Use SQLite browser or command line:
```bash
sqlite3 users.db
.tables
SELECT * FROM employees;
SELECT * FROM employee_salary;
```

### Reset Database
Delete `users.db` file and restart the application. Database will be recreated automatically.

---

## Future Enhancements

### Planned Features
1. **Reports Module**: Generate salary slips, employee reports
2. **Attendance Tracking**: Daily attendance management
3. **Loan Management**: Employee loan tracking and recovery
4. **Client Management**: Client details and contracts
5. **Inventory System**: Equipment and uniform tracking
6. **User Roles**: Admin, Manager, Employee access levels
7. **Export Functionality**: Excel/PDF export for reports
8. **Email Notifications**: Automated email for important events
9. **Audit Trail**: Track all changes to employee and salary data
10. **Advanced Search**: Filter employees by multiple criteria

---

## Support & Maintenance

### Development Team
- **Organization**: Nkaizen Consulting Services
- **Year**: 2021-2026
- **Technology**: Flask + SQLite + Bootstrap

### Version History
- **v1.0** (2026-02-09): Initial release with employee and salary management

---

## License & Copyright

© 2021 Nkaizen Consulting Services. All rights reserved.

---

## Appendix

### Field Abbreviations
- **EPF**: Employee Provident Fund
- **UAN**: Universal Account Number
- **ESI**: Employee State Insurance
- **HRA**: House Rent Allowance
- **DA**: Dearness Allowance
- **CCA**: City Compensatory Allowance
- **WA**: Washing Allowance
- **LA**: Leave Allowance
- **QA**: Qualification Allowance
- **CS**: Compensatory Support
- **RC**: Reimbursement Charges
- **OT**: Overtime
- **PF**: Provident Fund
- **IFSC**: Indian Financial System Code

### Salary Calculation Methods
- **Gen**: General calculation
- **G-S**: General Shift
- **G-4**: General 4-hour shift
- **P.Hr**: Per Hour
- **P.Day**: Per Day
- **P.M/P.D**: Per Month/Per Day
- **P.M/8**: Per Month divided by 8
- **G-S/8 Hrs**: General Shift 8 hours
- **26 Days/8 Hrs**: 26 days with 8 hours each

---

**End of Documentation**
