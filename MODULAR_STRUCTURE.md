# Flask Application Modular Structure

## Overview
The application has been refactored from a single `app.py` file into a modular structure using Flask Blueprints for better organization, maintainability, and scalability.

---

## Current Structure (Single File)

```
Web Application/
├── app.py (3500+ lines, 30+ routes)
├── templates/
├── static/
└── database/
```

**Problems:**
- Single file with 3500+ lines
- Hard to maintain and debug
- Difficult for team collaboration
- All routes mixed together
- No clear separation of concerns

---

## Proposed Modular Structure (Blueprints)

```
Web Application/
├── app.py (Main application file - 100 lines)
├── config.py (Configuration)
├── database.py (Database utilities)
├── routes/
│   ├── __init__.py
│   ├── auth.py (Login, Signup, Logout)
│   ├── employees.py (Employee management)
│   ├── clients.py (Client management)
│   ├── inventory.py (Inventory management)
│   ├── reports.py (Reports)
│   └── settings.py (Branches, Profile, Company Info)
├── templates/
├── static/
└── database/
```

---

## Blueprint Modules Created

### 1. **auth.py** - Authentication Module
**Routes:**
- `/` - Signup page
- `/signup` - Signup page
- `/login` - Login page
- `/logout` - Logout
- `/api/signup` - Signup API
- `/api/login` - Login API
- `/api/session` - Session check

**Responsibilities:**
- User registration
- User authentication
- Session management
- Password hashing

---

### 2. **employees.py** - Employee Management Module
**URL Prefix:** `/employees`

**Routes:**
- `/employees/details` - Employee details page
- `/employees/salary` - Salary structure page
- `/employees/attendance` - Attendance page
- `/employees/loans` - Loans page
- `/employees/payslip` - Payslip page
- `/employees/api` - Employee API endpoints

**Responsibilities:**
- Employee CRUD operations
- Salary management
- Attendance tracking
- Loan management
- Payslip generation

---

### 3. **clients.py** - Client Management Module
**URL Prefix:** `/clients`

**Routes:**
- `/clients/details` - Client details page
- `/clients/contracts` - Contracts page
- `/clients/licenses` - Licenses page
- `/clients/attendance` - Client attendance page
- `/clients/billing` - Billing page
- `/clients/receipts` - Receipts page

**Responsibilities:**
- Client CRUD operations
- Contract management
- License management
- Billing and receipts
- Client attendance

---

### 4. **inventory.py** - Inventory Management Module
**URL Prefix:** `/inventory`

**Routes:**
- `/inventory/` - Inventory main page
- `/inventory/items` - Items page
- `/inventory/vendors` - Vendors page
- `/inventory/purchase-orders` - Purchase orders page

**Responsibilities:**
- Inventory item management
- Vendor management
- Purchase order management
- Stock tracking
- Branch resource management

---

### 5. **reports.py** - Reports Module
**URL Prefix:** `/reports`

**Routes:**
- `/reports/employee` - Employee reports dashboard
- `/reports/client` - Client reports dashboard
- `/reports/<report_name>` - Generic report handler

**Responsibilities:**
- Employee reports (16 types)
- Client reports (30 types)
- Report generation
- Data export

---

### 6. **settings.py** - Settings Module
**URL Prefix:** `/settings`

**Routes:**
- `/settings/branches` - Branches management
- `/settings/profile` - User profile
- `/settings/company-info` - Company information

**Responsibilities:**
- Branch management
- User profile management
- Company information
- System settings

---

## Benefits of Modular Structure

### 1. **Better Organization**
- Each module handles specific functionality
- Clear separation of concerns
- Easy to locate code

### 2. **Maintainability**
- Smaller, focused files (200-300 lines each)
- Easier to debug and test
- Reduced code complexity

### 3. **Scalability**
- Easy to add new modules
- Can split modules further if needed
- Independent development

### 4. **Team Collaboration**
- Multiple developers can work on different modules
- Reduced merge conflicts
- Clear ownership of modules

### 5. **Reusability**
- Blueprints can be reused in other projects
- Shared utilities and decorators
- Consistent patterns

### 6. **Testing**
- Each module can be tested independently
- Easier to write unit tests
- Better test coverage

---

## How to Integrate Blueprints

### Step 1: Update app.py

```python
from flask import Flask
from routes.auth import auth_bp
from routes.employees import employees_bp
from routes.clients import clients_bp
from routes.inventory import inventory_bp
from routes.reports import reports_bp
from routes.settings import settings_bp

app = Flask(__name__)
app.secret_key = 'your-secret-key'

# Register Blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(employees_bp)
app.register_blueprint(clients_bp)
app.register_blueprint(inventory_bp)
app.register_blueprint(reports_bp)
app.register_blueprint(settings_bp)

# Static file routes
@app.route('/css/<path:filename>')
def serve_css(filename):
    return send_from_directory('css', filename)

@app.route('/js/<path:filename>')
def serve_js(filename):
    return send_from_directory('js', filename)

@app.route('/images/<path:filename>')
def serve_images(filename):
    return send_from_directory('images', filename)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
```

### Step 2: Update Navigation Links

**Old URLs:**
```
/emp-details
/client-details
/inventory
/emp-report
/settings-branches
```

**New URLs:**
```
/employees/details
/clients/details
/inventory/
/reports/employee
/settings/branches
```

### Step 3: Update Templates

Update all navigation links in templates to use new blueprint URLs:

```html
<!-- Old -->
<a href="/emp-details">Employee Details</a>

<!-- New -->
<a href="/employees/details">Employee Details</a>
```

---

## Migration Strategy

### Phase 1: Create Blueprint Files ✅
- Created 6 blueprint modules
- Moved routes to respective modules
- Added decorators and utilities

### Phase 2: Update app.py (TODO)
- Register all blueprints
- Keep database utilities
- Keep static file routes
- Remove old routes

### Phase 3: Update Templates (TODO)
- Update all navigation links
- Update form action URLs
- Update AJAX API calls

### Phase 4: Testing (TODO)
- Test each module independently
- Test integration
- Fix any broken links
- Verify all functionality

### Phase 5: Deployment (TODO)
- Backup current app.py
- Deploy modular version
- Monitor for issues
- Rollback if needed

---

## URL Mapping Reference

### Authentication
| Old URL | New URL | Module |
|---------|---------|--------|
| `/login` | `/login` | auth |
| `/signup` | `/signup` | auth |
| `/logout` | `/logout` | auth |

### Employees
| Old URL | New URL | Module |
|---------|---------|--------|
| `/emp-details` | `/employees/details` | employees |
| `/attendance` | `/employees/attendance` | employees |
| `/loans` | `/employees/loans` | employees |
| `/payslip` | `/employees/payslip` | employees |

### Clients
| Old URL | New URL | Module |
|---------|---------|--------|
| `/client-details` | `/clients/details` | clients |
| `/contracts` | `/clients/contracts` | clients |
| `/licenses` | `/clients/licenses` | clients |
| `/client-attendance` | `/clients/attendance` | clients |
| `/billing` | `/clients/billing` | clients |
| `/receipts` | `/clients/receipts` | clients |

### Inventory
| Old URL | New URL | Module |
|---------|---------|--------|
| `/inventory` | `/inventory/` | inventory |
| `/inv-items` | `/inventory/items` | inventory |
| `/inv-add-vendor` | `/inventory/vendors` | inventory |
| `/inv-po` | `/inventory/purchase-orders` | inventory |

### Reports
| Old URL | New URL | Module |
|---------|---------|--------|
| `/emp-report` | `/reports/employee` | reports |
| `/client-report` | `/reports/client` | reports |
| `/reports/<name>` | `/reports/<name>` | reports |

### Settings
| Old URL | New URL | Module |
|---------|---------|--------|
| `/settings-branches` | `/settings/branches` | settings |
| `/profile` | `/settings/profile` | settings |
| `/companyinfo` | `/settings/company-info` | settings |

---

## Code Comparison

### Before (Single File)
```python
# app.py - 3500+ lines

@app.route('/emp-details')
def emp_details():
    # code

@app.route('/client-details')
def client_details():
    # code

@app.route('/inventory')
def inventory():
    # code

# ... 30+ more routes
```

### After (Modular)
```python
# app.py - 100 lines
from routes.auth import auth_bp
from routes.employees import employees_bp
# ... register blueprints

# routes/employees.py - 200 lines
@employees_bp.route('/details')
def emp_details():
    # code

# routes/clients.py - 200 lines
@clients_bp.route('/details')
def client_details():
    # code

# routes/inventory.py - 200 lines
@inventory_bp.route('/')
def inventory():
    # code
```

---

## Common Utilities

### Decorator: require_login
```python
def require_login(f):
    """Decorator to require login"""
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect('/login')
        return f(*args, **kwargs)
    return decorated_function
```

**Usage:**
```python
@employees_bp.route('/details')
@require_login
def emp_details():
    # code
```

### Helper: get_user_data
```python
def get_user_data():
    """Get user data from session"""
    return {
        'first_name': session.get('first_name', ''),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
```

---

## Next Steps

1. **Review Blueprint Files**
   - Check all routes are correct
   - Verify imports
   - Test decorators

2. **Update app.py**
   - Register all blueprints
   - Remove old routes
   - Keep utilities

3. **Update Templates**
   - Update navigation links
   - Update form actions
   - Update AJAX calls

4. **Testing**
   - Test each module
   - Test integration
   - Fix issues

5. **Documentation**
   - Update API documentation
   - Update developer guide
   - Create migration guide

---

## Conclusion

The modular structure provides:
- ✅ Better code organization
- ✅ Easier maintenance
- ✅ Better scalability
- ✅ Team collaboration
- ✅ Independent testing
- ✅ Reusable components

**Status:** Blueprint files created, ready for integration.

**Next Action:** Update app.py to register blueprints and update template URLs.

---

**Created:** February 11, 2026  
**Author:** Kiro AI Assistant  
**Status:** Blueprints Created - Pending Integration
