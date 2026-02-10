#!/usr/bin/env python3
"""
Simple Signup Web Application
Backend: Python Flask
Database: SQLite
"""

from flask import Flask, request, jsonify, render_template, send_from_directory, session
from flask_cors import CORS
import sqlite3
import hashlib
import re
from datetime import datetime
import os

app = Flask(__name__, static_folder='.', static_url_path='')
app.url_map.strict_slashes = False
# Use environment variable for secret key in production
app.secret_key = os.environ.get('SECRET_KEY', 'nkaizen-consulting-secret-key-2024')
CORS(app, supports_credentials=True)

# Database configuration
DATABASE = 'users.db'

@app.before_request
def block_static_html():
    """Block direct access to static HTML files"""
    if request.path.endswith('.html'):
        from flask import redirect
        # Allow inventory HTML files temporarily
        if request.path.startswith('/inv-'):
            return None
        # Allow specific template files that don't have Flask routes yet
        allowed_static = ['/terms.html', '/privacy.html']
        if request.path in allowed_static:
            return None
        # Redirect all other .html files to login
        return redirect('/login')

@app.before_request
def handle_emp_salary_route():
    """Ensure routes to Flask template, not static file"""
    # Employee routes
    if request.path == '/emp-salary' or request.path == '/emp-salary/':
        return None
    if request.path == '/attendance' or request.path == '/attendance/':
        return None
    if request.path == '/loans' or request.path == '/loans/':
        return None
    if request.path == '/payslip' or request.path == '/payslip/':
        return None
    
    # Client routes
    if request.path == '/client-details' or request.path == '/client-details/':
        return None
    if request.path == '/add-client' or request.path == '/add-client/':
        return None
    if request.path == '/contracts' or request.path == '/contracts/':
        return None
    if request.path == '/add-contract' or request.path == '/add-contract/':
        return None
    if request.path == '/client-attendance' or request.path == '/client-attendance/':
        return None
    if request.path == '/billing' or request.path == '/billing/':
        return None
    if request.path == '/receipts' or request.path == '/receipts/':
        return None
    if request.path == '/add-receipt' or request.path == '/add-receipt/':
        return None
    
    # Redirect old HTML paths
    if request.path == '/empsal.html':
        return render_template('emp-salary.html')
    if request.path == '/attendance.html':
        return render_template('attendance.html')
    if request.path == '/loans.html':
        return render_template('loans.html')
    if request.path == '/payslip.html':
        return render_template('payslip.html')

def get_db():
    """Get database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize database with users and employees tables"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT UNIQUE NOT NULL,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            pan_no TEXT,
            gst_no TEXT,
            registration_no TEXT,
            licence_details TEXT,
            state TEXT,
            branch_name TEXT,
            address_details TEXT,
            responsible_person TEXT,
            responsible_contact TEXT,
            responsible_email TEXT,
            office_email TEXT,
            office_contact TEXT,
            office_location TEXT,
            postal_code TEXT,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Employees table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS employees (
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
    ''')
    
    # Employee Salary Structure table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS employee_salary (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            emp_id TEXT NOT NULL,
            status TEXT DEFAULT 'Active',
            from_date TEXT,
            basic REAL DEFAULT 0,
            cca REAL DEFAULT 0,
            wa REAL DEFAULT 0,
            spl_allowance REAL DEFAULT 0,
            nots TEXT,
            travelling_allowance REAL DEFAULT 0,
            addl_4hr REAL DEFAULT 0,
            rel_allowance REAL DEFAULT 0,
            ot_esic_days TEXT,
            gun_allowance REAL DEFAULT 0,
            fire_allowance REAL DEFAULT 0,
            gross_salary REAL DEFAULT 0,
            created_by TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (emp_id) REFERENCES employees(emp_id)
        )
    ''')
    
    # Attendance table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            emp_id TEXT NOT NULL,
            emp_name TEXT,
            designation TEXT,
            month TEXT,
            year TEXT,
            nod INTEGER DEFAULT 0,
            ots REAL DEFAULT 0,
            wos INTEGER DEFAULT 0,
            nhs REAL DEFAULT 0,
            pl_days INTEGER DEFAULT 0,
            meal_days INTEGER DEFAULT 0,
            ot_hrs REAL DEFAULT 0,
            cash_advance REAL DEFAULT 0,
            advance REAL DEFAULT 0,
            uniform_deduction REAL DEFAULT 0,
            other_deduction REAL DEFAULT 0,
            reimbursement REAL DEFAULT 0,
            arrears REAL DEFAULT 0,
            joining_date TEXT,
            relieving_date TEXT,
            transfer_type TEXT,
            esi_applicable INTEGER DEFAULT 1,
            pf_applicable INTEGER DEFAULT 1,
            pt_applicable INTEGER DEFAULT 1,
            created_by TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (emp_id) REFERENCES employees(emp_id)
        )
    ''')
    
    # Loans table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS loans (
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
    ''')
    
    # Payslip table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS payslips (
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
    ''')
    
    # Clients table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS clients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client_id TEXT UNIQUE NOT NULL,
            client_name TEXT NOT NULL,
            short_name TEXT,
            contact_person TEXT,
            person_designation TEXT,
            phone_numbers TEXT,
            email_id TEXT,
            cc TEXT,
            our_gstin TEXT,
            billing_line1 TEXT,
            billing_line2 TEXT,
            billing_line3 TEXT,
            state TEXT,
            state_code TEXT,
            gstin_unique_id TEXT,
            ship_to_line1 TEXT,
            ship_to_line2 TEXT,
            ship_to_line3 TEXT,
            ship_to_state TEXT,
            ship_to_state_code TEXT,
            ship_to_gstin TEXT,
            pt_state TEXT,
            lwf_state TEXT,
            buyers_order_no TEXT,
            esi_branch TEXT,
            location TEXT,
            bank_name TEXT,
            bank_branch TEXT,
            city TEXT,
            status TEXT DEFAULT 'Active',
            created_by TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Contracts table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS contracts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            contract_id TEXT UNIQUE NOT NULL,
            client_id TEXT NOT NULL,
            client_name TEXT,
            starting_date TEXT,
            ending_date TEXT,
            validity_date TEXT,
            billing_dates TEXT,
            paysheet_dates TEXT,
            type_of_work TEXT,
            payment_type TEXT,
            wages_type TEXT,
            bg_amount REAL DEFAULT 0,
            material_cost REAL DEFAULT 0,
            machinery_cost REAL DEFAULT 0,
            service_desc TEXT,
            service_charge REAL DEFAULT 0,
            contract_description TEXT,
            invoice_description TEXT,
            gst_type TEXT,
            gst_spl TEXT,
            gst_spl_percent REAL DEFAULT 0,
            status TEXT DEFAULT 'Active',
            created_by TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (client_id) REFERENCES clients(client_id)
        )
    ''')
    
    # Client Attendance table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS client_attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client_id TEXT NOT NULL,
            client_name TEXT,
            contract_id TEXT,
            month TEXT,
            year TEXT,
            ot_type TEXT,
            attendance_mode TEXT,
            phone_no TEXT,
            contact_person TEXT,
            created_by TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (client_id) REFERENCES clients(client_id)
        )
    ''')
    
    # Billing table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS billing (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            bill_no TEXT UNIQUE NOT NULL,
            client_id TEXT NOT NULL,
            client_name TEXT,
            month TEXT,
            year TEXT,
            bill_type TEXT,
            bill_date TEXT,
            to_date TEXT,
            po_no TEXT,
            jp_code TEXT,
            nature_of_supply TEXT,
            place_of_supply TEXT,
            total_amount REAL DEFAULT 0,
            status TEXT DEFAULT 'Generated',
            created_by TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (client_id) REFERENCES clients(client_id)
        )
    ''')
    
    # Receipts table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS receipts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            receipt_no TEXT UNIQUE NOT NULL,
            client_id TEXT NOT NULL,
            client_name TEXT,
            amount REAL NOT NULL,
            received_mode TEXT,
            received_date TEXT,
            dd_cheque_no TEXT,
            dd_cheque_date TEXT,
            bank_name TEXT,
            extra_amount REAL DEFAULT 0,
            status TEXT DEFAULT 'Received',
            created_by TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (client_id) REFERENCES clients(client_id)
        )
    ''')
    
    # Licenses table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS licenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            license_no TEXT UNIQUE NOT NULL,
            client_id TEXT NOT NULL,
            client_name TEXT,
            location TEXT,
            start_date TEXT,
            end_date TEXT,
            status TEXT DEFAULT 'Active',
            created_by TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (client_id) REFERENCES clients(client_id)
        )
    ''')
    
    # Inventory Items table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS inventory_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_id TEXT UNIQUE NOT NULL,
            item_name TEXT NOT NULL,
            brand TEXT,
            category TEXT,
            hsn_number TEXT,
            gst_percent REAL DEFAULT 0,
            unit TEXT,
            description TEXT,
            status TEXT DEFAULT 'Active',
            created_by TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()
    print("✓ Database initialized")

def hash_password(password):
    """Hash password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_password(password):
    """Validate password strength"""
    if len(password) < 8:
        return False, "Password must be at least 8 characters"
    if not re.search(r'[A-Z]', password):
        return False, "Password must contain at least one uppercase letter"
    if not re.search(r'[a-z]', password):
        return False, "Password must contain at least one lowercase letter"
    if not re.search(r'[0-9]', password):
        return False, "Password must contain at least one number"
    return True, "Valid"

@app.route('/')
def index():
    """Serve the signup page"""
    return render_template('signup.html')

@app.route('/signup')
def signup_page():
    """Serve the signup page"""
    return render_template('signup.html')

@app.route('/css/<path:filename>')
def serve_css(filename):
    """Serve CSS files"""
    return send_from_directory('css', filename)

@app.route('/images/<path:filename>')
def serve_images(filename):
    """Serve image files"""
    return send_from_directory('images', filename)

@app.route('/js/<path:filename>')
def serve_js(filename):
    """Serve JavaScript files"""
    return send_from_directory('js', filename)

@app.route('/fonts/<path:filename>')
def serve_fonts(filename):
    """Serve font files"""
    return send_from_directory('fonts', filename)

@app.route('/test')
def test():
    """Test endpoint to verify server is working"""
    return '''
    <html>
        <head><title>Test Page</title></head>
        <body style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                     color: white; font-family: Arial; padding: 50px; text-align: center;">
            <h1>✅ Flask Server is Working!</h1>
            <p>If you see this page, the server is running correctly.</p>
            <p><a href="/" style="color: white;">Go to Signup Page</a></p>
        </body>
    </html>
    '''

@app.route('/api/signup', methods=['POST'])
def signup():
    """Handle user signup"""
    try:
        data = request.get_json()
        
        # Extract data
        user_id = data.get('userId', '').strip()
        first_name = data.get('firstName', '').strip()
        last_name = data.get('lastName', '').strip()
        pan_no = data.get('panNo', '').strip()
        gst_no = data.get('gstNo', '').strip()
        registration_no = data.get('registrationNo', '').strip()
        licence_details = data.get('licenceDetails', '').strip()
        state = data.get('state', '').strip()
        branch_name = data.get('branchName', '').strip()
        address_details = data.get('addressDetails', '').strip()
        responsible_person = data.get('responsiblePerson', '').strip()
        responsible_contact = data.get('responsibleContact', '').strip()
        responsible_email = data.get('responsibleEmail', '').strip()
        office_email = data.get('officeEmail', '').strip()
        office_contact = data.get('officeContact', '').strip()
        office_location = data.get('officeLocation', '').strip()
        postal_code = data.get('postalCode', '').strip()
        password = data.get('password', '')
        
        # Validation
        if not user_id or not first_name or not last_name or not password:
            return jsonify({'success': False, 'message': 'Required fields are missing'}), 400
        
        if len(password) < 6:
            return jsonify({'success': False, 'message': 'Password must be at least 6 characters'}), 400
        
        # Hash password
        password_hash = hash_password(password)
        
        # Insert into database
        conn = get_db()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO users (
                    user_id, first_name, last_name, pan_no, gst_no, registration_no,
                    licence_details, state, branch_name, address_details, responsible_person,
                    responsible_contact, responsible_email, office_email, office_contact,
                    office_location, postal_code, password_hash
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                user_id, first_name, last_name, pan_no, gst_no, registration_no,
                licence_details, state, branch_name, address_details, responsible_person,
                responsible_contact, responsible_email, office_email, office_contact,
                office_location, postal_code, password_hash
            ))
            
            conn.commit()
            db_id = cursor.lastrowid
            
            return jsonify({
                'success': True,
                'message': 'Signup successful!',
                'user': {
                    'id': db_id,
                    'user_id': user_id,
                    'first_name': first_name,
                    'last_name': last_name,
                    'office_email': office_email
                }
            }), 201
            
        except sqlite3.IntegrityError as e:
            if 'user_id' in str(e):
                return jsonify({'success': False, 'message': 'User ID already exists'}), 409
            else:
                return jsonify({'success': False, 'message': 'Registration failed'}), 500
        
        finally:
            conn.close()
    
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'success': False, 'message': 'Server error'}), 500

@app.route('/api/users', methods=['GET'])
def get_users():
    """Get all registered users (for testing)"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, user_id, first_name, last_name, office_email, state, branch_name, created_at
            FROM users
            ORDER BY created_at DESC
        ''')
        
        users = []
        for row in cursor.fetchall():
            users.append({
                'id': row['id'],
                'user_id': row['user_id'],
                'first_name': row['first_name'],
                'last_name': row['last_name'],
                'office_email': row['office_email'],
                'state': row['state'],
                'branch_name': row['branch_name'],
                'created_at': row['created_at']
            })
        
        conn.close()
        
        return jsonify({'success': True, 'users': users, 'total': len(users)}), 200
    
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'success': False, 'message': 'Server error'}), 500

@app.route('/login')
def login_page():
    """Serve the login page"""
    return render_template('login.html')

@app.route('/api/login', methods=['POST'])
def login():
    """Handle user login"""
    try:
        data = request.get_json()
        
        user_id = data.get('userId', '').strip()
        password = data.get('password', '')
        
        if not user_id or not password:
            return jsonify({'success': False, 'message': 'User ID and password required'}), 400
        
        password_hash = hash_password(password)
        
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, user_id, first_name, last_name, office_email, state, branch_name
            FROM users
            WHERE user_id = ? AND password_hash = ?
        ''', (user_id, password_hash))
        
        user = cursor.fetchone()
        conn.close()
        
        if user:
            # Set session data
            session['logged_in'] = True
            session['user_id'] = user['user_id']
            session['first_name'] = user['first_name']
            session['last_name'] = user['last_name']
            session['email'] = user['office_email']
            session['state'] = user['state']
            session['branch_name'] = user['branch_name']
            session['role'] = 'Admin'  # You can add role field to users table if needed
            
            return jsonify({
                'success': True,
                'message': 'Login successful!',
                'user': {
                    'id': user['id'],
                    'user_id': user['user_id'],
                    'first_name': user['first_name'],
                    'last_name': user['last_name'],
                    'office_email': user['office_email'],
                    'state': user['state'],
                    'branch_name': user['branch_name']
                }
            }), 200
        else:
            return jsonify({'success': False, 'message': 'Invalid User ID or Password'}), 401
    
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'success': False, 'message': 'Server error'}), 500

@app.route('/api/session', methods=['GET'])
def check_session():
    """Check if user is logged in and return session data"""
    if session.get('logged_in'):
        return jsonify({
            'logged_in': True,
            'user_id': session.get('user_id'),
            'first_name': session.get('first_name'),
            'last_name': session.get('last_name'),
            'email': session.get('email'),
            'state': session.get('state'),
            'branch_name': session.get('branch_name'),
            'role': session.get('role', 'Admin')
        }), 200
    else:
        return jsonify({'logged_in': False}), 200

@app.route('/logout', methods=['POST'])
def logout():
    """Handle user logout"""
    session.clear()
    return jsonify({'success': True, 'message': 'Logged out successfully'}), 200

@app.route('/dashboard')
def dashboard():
    """Serve the dashboard page"""
    return render_template('dashboard.html')

@app.route('/emp-details')
def emp_details():
    """Serve the employee details page"""
    user_data = {
        'first_name': session.get('first_name', 'User'),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('emp-details.html', user=user_data)

@app.route('/emp-salary')
def emp_salary():
    """Serve the employee salary structure page"""
    return render_template('emp-salary.html')

@app.route('/api/employees', methods=['GET'])
def get_employees():
    """Get all employees"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, emp_id, emp_name, father_name, designation, epf_no, uan_no, 
                   esi_no, aadhar_no, bank_account, bank_name, ifsc_code, doj, dob, 
                   dol, doe, unit_name, mobile, email, status, created_at
            FROM employees
            ORDER BY created_at DESC
        ''')
        
        employees = []
        for row in cursor.fetchall():
            employees.append({
                'id': row['id'],
                'emp_id': row['emp_id'],
                'emp_name': row['emp_name'],
                'father_name': row['father_name'],
                'designation': row['designation'],
                'epf_no': row['epf_no'],
                'uan_no': row['uan_no'],
                'esi_no': row['esi_no'],
                'aadhar_no': row['aadhar_no'],
                'bank_account': row['bank_account'],
                'bank_name': row['bank_name'],
                'ifsc_code': row['ifsc_code'],
                'doj': row['doj'],
                'dob': row['dob'],
                'dol': row['dol'],
                'doe': row['doe'],
                'unit_name': row['unit_name'],
                'mobile': row['mobile'],
                'email': row['email'],
                'status': row['status'],
                'created_at': row['created_at']
            })
        
        conn.close()
        
        return jsonify({'success': True, 'employees': employees, 'total': len(employees)}), 200
    
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'success': False, 'message': 'Server error'}), 500

@app.route('/api/employees', methods=['POST'])
def add_employee():
    """Add a new employee"""
    try:
        data = request.get_json()
        
        # Extract data
        emp_id = data.get('empId', '').strip()
        emp_name = data.get('empName', '').strip()
        father_name = data.get('fatherName', '').strip()
        designation = data.get('designation', '').strip()
        epf_no = data.get('epfNo', '').strip()
        uan_no = data.get('uanNo', '').strip()
        esi_no = data.get('esiNo', '').strip()
        aadhar_no = data.get('aadharNo', '').strip()
        bank_account = data.get('bankAccount', '').strip()
        bank_name = data.get('bankName', '').strip()
        ifsc_code = data.get('ifscCode', '').strip()
        doj = data.get('doj', '').strip()
        dob = data.get('dob', '').strip()
        dol = data.get('dol', '').strip()
        doe = data.get('doe', '').strip()
        unit_name = data.get('unitName', '').strip()
        mobile = data.get('mobile', '').strip()
        email = data.get('email', '').strip()
        address = data.get('address', '').strip()
        created_by = data.get('createdBy', '').strip()
        
        # Validation
        if not emp_id or not emp_name:
            return jsonify({'success': False, 'message': 'Employee ID and Name are required'}), 400
        
        # Insert into database
        conn = get_db()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO employees (
                    emp_id, emp_name, father_name, designation, epf_no, uan_no, esi_no,
                    aadhar_no, bank_account, bank_name, ifsc_code, doj, dob, dol, doe,
                    unit_name, mobile, email, address, created_by
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                emp_id, emp_name, father_name, designation, epf_no, uan_no, esi_no,
                aadhar_no, bank_account, bank_name, ifsc_code, doj, dob, dol, doe,
                unit_name, mobile, email, address, created_by
            ))
            
            conn.commit()
            db_id = cursor.lastrowid
            
            return jsonify({
                'success': True,
                'message': 'Employee added successfully!',
                'employee': {
                    'id': db_id,
                    'emp_id': emp_id,
                    'emp_name': emp_name
                }
            }), 201
            
        except sqlite3.IntegrityError as e:
            if 'emp_id' in str(e):
                return jsonify({'success': False, 'message': 'Employee ID already exists'}), 409
            else:
                return jsonify({'success': False, 'message': 'Failed to add employee'}), 500
        
        finally:
            conn.close()
    
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'success': False, 'message': 'Server error'}), 500

@app.route('/api/employees/<int:emp_id>', methods=['DELETE'])
def delete_employee(emp_id):
    """Delete an employee"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM employees WHERE id = ?', (emp_id,))
        conn.commit()
        
        if cursor.rowcount == 0:
            conn.close()
            return jsonify({'success': False, 'message': 'Employee not found'}), 404
        
        conn.close()
        return jsonify({'success': True, 'message': 'Employee deleted successfully'}), 200
    
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'success': False, 'message': 'Server error'}), 500

@app.route('/api/salary', methods=['GET'])
def get_salary_structures():
    """Get all employee salary structures"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT s.*, e.emp_name
            FROM employee_salary s
            LEFT JOIN employees e ON s.emp_id = e.emp_id
            ORDER BY s.created_at DESC
        ''')
        
        salaries = []
        for row in cursor.fetchall():
            salaries.append({
                'id': row['id'],
                'emp_id': row['emp_id'],
                'emp_name': row['emp_name'],
                'status': row['status'],
                'from_date': row['from_date'],
                'basic': row['basic'],
                'cca': row['cca'],
                'wa': row['wa'],
                'spl_allowance': row['spl_allowance'],
                'nots': row['nots'],
                'travelling_allowance': row['travelling_allowance'],
                'addl_4hr': row['addl_4hr'],
                'rel_allowance': row['rel_allowance'],
                'ot_esic_days': row['ot_esic_days'],
                'gun_allowance': row['gun_allowance'],
                'fire_allowance': row['fire_allowance'],
                'gross_salary': row['gross_salary'],
                'created_at': row['created_at']
            })
        
        conn.close()
        
        return jsonify({'success': True, 'salaries': salaries, 'total': len(salaries)}), 200
    
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'success': False, 'message': 'Server error'}), 500

@app.route('/api/salary', methods=['POST'])
def add_salary_structure():
    """Add employee salary structure"""
    try:
        data = request.get_json()
        
        emp_id = data.get('empId', '').strip()
        status = data.get('status', 'Active')
        from_date = data.get('fromDate', '').strip()
        basic = float(data.get('basic', 0))
        cca = float(data.get('cca', 0))
        wa = float(data.get('wa', 0))
        spl_allowance = float(data.get('splAllowance', 0))
        nots = data.get('nots', '').strip()
        travelling_allowance = float(data.get('travellingAllowance', 0))
        addl_4hr = float(data.get('addl4hr', 0))
        rel_allowance = float(data.get('relAllowance', 0))
        ot_esic_days = data.get('otEsicDays', '').strip()
        gun_allowance = float(data.get('gunAllowance', 0))
        fire_allowance = float(data.get('fireAllowance', 0))
        created_by = data.get('createdBy', '').strip()
        
        # Calculate gross salary
        gross_salary = (basic + cca + wa + spl_allowance + travelling_allowance + 
                       addl_4hr + rel_allowance + gun_allowance + fire_allowance)
        
        if not emp_id:
            return jsonify({'success': False, 'message': 'Employee ID is required'}), 400
        
        conn = get_db()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO employee_salary (
                    emp_id, status, from_date, basic, cca, wa, spl_allowance, nots,
                    travelling_allowance, addl_4hr, rel_allowance, ot_esic_days,
                    gun_allowance, fire_allowance, gross_salary, created_by
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                emp_id, status, from_date, basic, cca, wa, spl_allowance, nots,
                travelling_allowance, addl_4hr, rel_allowance, ot_esic_days,
                gun_allowance, fire_allowance, gross_salary, created_by
            ))
            
            conn.commit()
            db_id = cursor.lastrowid
            
            return jsonify({
                'success': True,
                'message': 'Salary structure added successfully!',
                'salary': {
                    'id': db_id,
                    'emp_id': emp_id,
                    'gross_salary': gross_salary
                }
            }), 201
            
        except Exception as e:
            return jsonify({'success': False, 'message': f'Failed to add salary structure: {str(e)}'}), 500
        
        finally:
            conn.close()
    
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'success': False, 'message': 'Server error'}), 500

@app.route('/attendance')
def attendance():
    """Serve the attendance page"""
    user_data = {
        'first_name': session.get('first_name', 'User'),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('attendance.html', user=user_data)

@app.route('/api/attendance', methods=['GET'])
def get_attendance():
    """Get all attendance records"""
    try:
        month = request.args.get('month')
        year = request.args.get('year')
        emp_id = request.args.get('emp_id')
        
        conn = get_db()
        cursor = conn.cursor()
        
        query = 'SELECT * FROM attendance WHERE 1=1'
        params = []
        
        if month:
            query += ' AND month = ?'
            params.append(month)
        if year:
            query += ' AND year = ?'
            params.append(year)
        if emp_id:
            query += ' AND emp_id = ?'
            params.append(emp_id)
            
        query += ' ORDER BY created_at DESC'
        
        cursor.execute(query, params)
        
        attendance_records = []
        for row in cursor.fetchall():
            attendance_records.append({
                'id': row['id'],
                'emp_id': row['emp_id'],
                'emp_name': row['emp_name'],
                'designation': row['designation'],
                'month': row['month'],
                'year': row['year'],
                'nod': row['nod'],
                'ots': row['ots'],
                'wos': row['wos'],
                'nhs': row['nhs'],
                'pl_days': row['pl_days'],
                'meal_days': row['meal_days'],
                'ot_hrs': row['ot_hrs'],
                'cash_advance': row['cash_advance'],
                'advance': row['advance'],
                'uniform_deduction': row['uniform_deduction'],
                'other_deduction': row['other_deduction'],
                'reimbursement': row['reimbursement'],
                'arrears': row['arrears'],
                'joining_date': row['joining_date'],
                'relieving_date': row['relieving_date'],
                'transfer_type': row['transfer_type'],
                'esi_applicable': row['esi_applicable'],
                'pf_applicable': row['pf_applicable'],
                'pt_applicable': row['pt_applicable'],
                'created_at': row['created_at']
            })
        
        conn.close()
        
        return jsonify({'success': True, 'attendance': attendance_records, 'total': len(attendance_records)}), 200
    
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'success': False, 'message': 'Server error'}), 500

@app.route('/api/attendance', methods=['POST'])
def add_attendance():
    """Add attendance record"""
    try:
        data = request.get_json()
        
        emp_id = data.get('empId', '').strip()
        emp_name = data.get('empName', '').strip()
        designation = data.get('designation', '').strip()
        month = data.get('month', '').strip()
        year = data.get('year', '').strip()
        nod = int(data.get('nod', 0))
        ots = float(data.get('ots', 0))
        wos = int(data.get('wos', 0))
        nhs = float(data.get('nhs', 0))
        pl_days = int(data.get('plDays', 0))
        meal_days = int(data.get('mealDays', 0))
        ot_hrs = float(data.get('otHrs', 0))
        cash_advance = float(data.get('cashAdvance', 0))
        advance = float(data.get('advance', 0))
        uniform_deduction = float(data.get('uniformDeduction', 0))
        other_deduction = float(data.get('otherDeduction', 0))
        reimbursement = float(data.get('reimbursement', 0))
        arrears = float(data.get('arrears', 0))
        joining_date = data.get('joiningDate', '').strip()
        relieving_date = data.get('relievingDate', '').strip()
        transfer_type = data.get('transferType', '').strip()
        esi_applicable = int(data.get('esiApplicable', 1))
        pf_applicable = int(data.get('pfApplicable', 1))
        pt_applicable = int(data.get('ptApplicable', 1))
        created_by = data.get('createdBy', '').strip()
        
        if not emp_id or not month or not year:
            return jsonify({'success': False, 'message': 'Employee ID, Month, and Year are required'}), 400
        
        conn = get_db()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO attendance (
                    emp_id, emp_name, designation, month, year, nod, ots, wos, nhs,
                    pl_days, meal_days, ot_hrs, cash_advance, advance, uniform_deduction,
                    other_deduction, reimbursement, arrears, joining_date, relieving_date,
                    transfer_type, esi_applicable, pf_applicable, pt_applicable, created_by
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                emp_id, emp_name, designation, month, year, nod, ots, wos, nhs,
                pl_days, meal_days, ot_hrs, cash_advance, advance, uniform_deduction,
                other_deduction, reimbursement, arrears, joining_date, relieving_date,
                transfer_type, esi_applicable, pf_applicable, pt_applicable, created_by
            ))
            
            conn.commit()
            db_id = cursor.lastrowid
            
            return jsonify({
                'success': True,
                'message': 'Attendance record added successfully!',
                'attendance': {
                    'id': db_id,
                    'emp_id': emp_id,
                    'month': month,
                    'year': year
                }
            }), 201
            
        except Exception as e:
            return jsonify({'success': False, 'message': f'Failed to add attendance: {str(e)}'}), 500
        
        finally:
            conn.close()
    
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'success': False, 'message': 'Server error'}), 500

@app.route('/api/attendance/<int:attendance_id>', methods=['DELETE'])
def delete_attendance(attendance_id):
    """Delete an attendance record"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM attendance WHERE id = ?', (attendance_id,))
        conn.commit()
        
        if cursor.rowcount == 0:
            conn.close()
            return jsonify({'success': False, 'message': 'Attendance record not found'}), 404
        
        conn.close()
        return jsonify({'success': True, 'message': 'Attendance record deleted successfully'}), 200
    
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'success': False, 'message': 'Server error'}), 500

@app.route('/loans')
def loans():
    """Serve the loans page"""
    user_data = {
        'first_name': session.get('first_name', 'User'),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('loans.html', user=user_data)

@app.route('/api/loans', methods=['GET'])
def get_loans():
    """Get all loan records"""
    try:
        emp_id = request.args.get('emp_id')
        status = request.args.get('status')
        
        conn = get_db()
        cursor = conn.cursor()
        
        query = 'SELECT * FROM loans WHERE 1=1'
        params = []
        
        if emp_id:
            query += ' AND emp_id = ?'
            params.append(emp_id)
        if status:
            query += ' AND status = ?'
            params.append(status)
            
        query += ' ORDER BY created_at DESC'
        
        cursor.execute(query, params)
        
        loans = []
        for row in cursor.fetchall():
            loans.append({
                'id': row['id'],
                'loan_no': row['loan_no'],
                'emp_id': row['emp_id'],
                'emp_name': row['emp_name'],
                'loan_amount': row['loan_amount'],
                'loan_type': row['loan_type'],
                'no_of_installments': row['no_of_installments'],
                'loan_cutting_month': row['loan_cutting_month'],
                'loan_issue_date': row['loan_issue_date'],
                'description': row['description'],
                'remaining_amount': row['remaining_amount'],
                'status': row['status'],
                'created_at': row['created_at']
            })
        
        conn.close()
        
        return jsonify({'success': True, 'loans': loans, 'total': len(loans)}), 200
    
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'success': False, 'message': 'Server error'}), 500

@app.route('/api/loans', methods=['POST'])
def add_loan():
    """Add loan record"""
    try:
        data = request.get_json()
        
        emp_id = data.get('empId', '').strip()
        emp_name = data.get('empName', '').strip()
        loan_amount = float(data.get('loanAmount', 0))
        loan_type = data.get('loanType', '').strip()
        no_of_installments = int(data.get('noOfInstallments', 0))
        loan_cutting_month = data.get('loanCuttingMonth', '').strip()
        loan_issue_date = data.get('loanIssueDate', '').strip()
        description = data.get('description', '').strip()
        created_by = data.get('createdBy', '').strip()
        
        if not emp_id or not loan_amount or not loan_type or not no_of_installments:
            return jsonify({'success': False, 'message': 'Employee ID, Loan Amount, Loan Type, and Number of Installments are required'}), 400
        
        # Generate loan number
        import random
        loan_no = f"LN{random.randint(1000, 9999)}"
        
        conn = get_db()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO loans (
                    loan_no, emp_id, emp_name, loan_amount, loan_type, no_of_installments,
                    loan_cutting_month, loan_issue_date, description, remaining_amount, created_by
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                loan_no, emp_id, emp_name, loan_amount, loan_type, no_of_installments,
                loan_cutting_month, loan_issue_date, description, loan_amount, created_by
            ))
            
            conn.commit()
            db_id = cursor.lastrowid
            
            return jsonify({
                'success': True,
                'message': 'Loan record added successfully!',
                'loan': {
                    'id': db_id,
                    'loan_no': loan_no,
                    'emp_id': emp_id,
                    'loan_amount': loan_amount
                }
            }), 201
            
        except Exception as e:
            return jsonify({'success': False, 'message': f'Failed to add loan: {str(e)}'}), 500
        
        finally:
            conn.close()
    
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'success': False, 'message': 'Server error'}), 500

@app.route('/api/loans/<int:loan_id>', methods=['DELETE'])
def delete_loan(loan_id):
    """Delete a loan record"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM loans WHERE id = ?', (loan_id,))
        conn.commit()
        
        if cursor.rowcount == 0:
            conn.close()
            return jsonify({'success': False, 'message': 'Loan record not found'}), 404
        
        conn.close()
        return jsonify({'success': True, 'message': 'Loan record deleted successfully'}), 200
    
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'success': False, 'message': 'Server error'}), 500

@app.route('/payslip')
def payslip():
    """Serve the payslip page"""
    user_data = {
        'first_name': session.get('first_name', 'User'),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('payslip.html', user=user_data)

@app.route('/api/payslips', methods=['GET'])
def get_payslips():
    """Get all payslip records"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        
        month = request.args.get('month', '')
        year = request.args.get('year', '')
        client_id = request.args.get('client_id', '')
        
        query = 'SELECT * FROM payslips WHERE 1=1'
        params = []
        
        if month:
            query += ' AND month = ?'
            params.append(month)
        if year:
            query += ' AND year = ?'
            params.append(year)
        if client_id:
            query += ' AND client_id = ?'
            params.append(client_id)
            
        query += ' ORDER BY generated_at DESC'
        
        cursor.execute(query, params)
        
        payslips = []
        for row in cursor.fetchall():
            payslips.append({
                'id': row['id'],
                'payslip_no': row['payslip_no'],
                'emp_id': row['emp_id'],
                'emp_name': row['emp_name'],
                'month': row['month'],
                'year': row['year'],
                'client_id': row['client_id'],
                'client_name': row['client_name'],
                'basic_salary': row['basic_salary'],
                'allowances': row['allowances'],
                'overtime': row['overtime'],
                'deductions': row['deductions'],
                'loan_deduction': row['loan_deduction'],
                'net_salary': row['net_salary'],
                'payment_type': row['payment_type'],
                'status': row['status'],
                'generated_at': row['generated_at']
            })
        
        conn.close()
        
        return jsonify({'success': True, 'payslips': payslips, 'total': len(payslips)}), 200
    
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'success': False, 'message': 'Server error'}), 500

@app.route('/api/payslips/generate', methods=['POST'])
def generate_payslip():
    """Generate payslip for employees"""
    try:
        data = request.get_json()
        
        month = data.get('month', '').strip()
        year = data.get('year', '').strip()
        client_id = data.get('clientId', '').strip()
        client_name = data.get('clientName', '').strip()
        payment_type = data.get('paymentType', 'All').strip()
        generated_by = data.get('generatedBy', '').strip()
        
        if not month or not year:
            return jsonify({'success': False, 'message': 'Month and Year are required'}), 400
        
        conn = get_db()
        cursor = conn.cursor()
        
        # Get employees (optionally filtered by client)
        # Note: Since employees table doesn't have client_id field, 
        # we generate for all active employees and store client info in payslip
        cursor.execute('SELECT emp_id, emp_name FROM employees WHERE status = "Active"')
        
        employees = cursor.fetchall()
        generated_count = 0
        skipped_count = 0
        no_salary_count = 0
        
        print(f"\n=== Payslip Generation Started ===")
        print(f"Month: {month}, Year: {year}")
        print(f"Total active employees: {len(employees)}")
        
        for emp in employees:
            emp_id = emp['emp_id']
            emp_name = emp['emp_name']
            
            print(f"\nProcessing employee: {emp_id} - {emp_name}")
            
            # Get salary details
            cursor.execute('''
                SELECT basic, cca, wa, spl_allowance, travelling_allowance
                FROM employee_salary
                WHERE emp_id = ? AND status = "Active"
                ORDER BY created_at DESC LIMIT 1
            ''', (emp_id,))
            
            salary_row = cursor.fetchone()
            
            if not salary_row:
                print(f"  ⚠ No salary record found for {emp_id} - {emp_name}, skipping...")
                no_salary_count += 1
                continue
            
            print(f"  ✓ Salary record found")
            
            if salary_row:
                basic_salary = salary_row['basic'] or 0
                allowances = (salary_row['cca'] or 0) + (salary_row['wa'] or 0) + \
                            (salary_row['spl_allowance'] or 0) + (salary_row['travelling_allowance'] or 0)
                
                # Check if payslip already exists for this employee/month/year
                cursor.execute('''
                    SELECT id FROM payslips 
                    WHERE emp_id = ? AND month = ? AND year = ?
                ''', (emp_id, month, year))
                
                existing_payslip = cursor.fetchone()
                if existing_payslip:
                    print(f"  ⚠ Payslip already exists for {emp_id} - {month} {year}, skipping...")
                    skipped_count += 1
                    continue
                
                # Get loan deductions
                cursor.execute('''
                    SELECT SUM(loan_amount / no_of_installments) as monthly_deduction
                    FROM loans
                    WHERE emp_id = ? AND status = "Active" AND remaining_amount > 0
                ''', (emp_id,))
                
                loan_row = cursor.fetchone()
                loan_deduction = loan_row['monthly_deduction'] if loan_row and loan_row['monthly_deduction'] else 0
                
                # Calculate net salary
                gross_salary = basic_salary + allowances
                total_deductions = loan_deduction
                net_salary = gross_salary - total_deductions
                
                # Generate payslip number
                import random
                payslip_no = f"PS{year}{month[:3].upper()}{random.randint(1000, 9999)}"
                
                # Insert payslip
                cursor.execute('''
                    INSERT INTO payslips (
                        payslip_no, emp_id, emp_name, month, year, client_id, client_name,
                        basic_salary, allowances, overtime, deductions, loan_deduction,
                        net_salary, payment_type, generated_by
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    payslip_no, emp_id, emp_name, month, year, client_id, client_name,
                    basic_salary, allowances, 0, 0, loan_deduction,
                    net_salary, payment_type, generated_by
                ))
                
                print(f"  ✓ Payslip generated: {payslip_no}")
                generated_count += 1
        
        conn.commit()
        conn.close()
        
        print(f"\n=== Payslip Generation Summary ===")
        print(f"Total employees processed: {len(employees)}")
        print(f"Payslips generated: {generated_count}")
        print(f"Skipped (already exists): {skipped_count}")
        print(f"Skipped (no salary record): {no_salary_count}")
        print(f"===================================\n")
        
        message = f'Generated {generated_count} payslips successfully!'
        if no_salary_count > 0:
            message += f' ({no_salary_count} employees skipped - no salary record)'
        if skipped_count > 0:
            message += f' ({skipped_count} already existed)'
        
        return jsonify({
            'success': True,
            'message': message,
            'count': generated_count,
            'skipped_no_salary': no_salary_count,
            'skipped_duplicate': skipped_count
        }), 201
    
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'success': False, 'message': f'Server error: {str(e)}'}), 500

@app.route('/api/payslips/download', methods=['GET'])
def download_payslips():
    """Download payslips as PDF"""
    try:
        month = request.args.get('month', '')
        year = request.args.get('year', '')
        
        conn = get_db()
        cursor = conn.cursor()
        
        query = 'SELECT * FROM payslips WHERE 1=1'
        params = []
        
        if month:
            query += ' AND month = ?'
            params.append(month)
        if year:
            query += ' AND year = ?'
            params.append(year)
            
        query += ' ORDER BY emp_id'
        
        cursor.execute(query, params)
        payslips = cursor.fetchall()
        conn.close()
        
        if not payslips:
            return jsonify({'success': False, 'message': 'No payslips found'}), 404
        
        # Create PDF
        from reportlab.lib.pagesizes import letter, A4
        from reportlab.lib import colors
        from reportlab.lib.units import inch
        from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
        import io
        
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=30, leftMargin=30, topMargin=30, bottomMargin=18)
        
        # Container for the 'Flowable' objects
        elements = []
        
        # Define styles
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=16,
            textColor=colors.HexColor('#1a1a1a'),
            spaceAfter=30,
            alignment=TA_CENTER
        )
        
        # Add title
        title_text = f"Payslips - {month} {year}" if month and year else "All Payslips"
        title = Paragraph(title_text, title_style)
        elements.append(title)
        elements.append(Spacer(1, 12))
        
        # Process each payslip
        for idx, row in enumerate(payslips):
            # Company header
            company_data = [
                ['Nkaizen Consulting Services'],
                ['Employee Payslip']
            ]
            company_table = Table(company_data, colWidths=[6*inch])
            company_table.setStyle(TableStyle([
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 14),
                ('FONTSIZE', (0, 1), (-1, 1), 10),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
            ]))
            elements.append(company_table)
            elements.append(Spacer(1, 12))
            
            # Employee details
            emp_data = [
                ['Payslip No:', row['payslip_no'], 'Month/Year:', f"{row['month']} {row['year']}"],
                ['Employee ID:', row['emp_id'], 'Employee Name:', row['emp_name']],
                ['Client ID:', row['client_id'] or 'N/A', 'Client Name:', row['client_name'] or 'N/A'],
            ]
            emp_table = Table(emp_data, colWidths=[1.5*inch, 1.5*inch, 1.5*inch, 1.5*inch])
            emp_table.setStyle(TableStyle([
                ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
                ('FONTNAME', (2, 0), (2, -1), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, -1), 9),
                ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#f0f0f0')),
                ('BACKGROUND', (2, 0), (2, -1), colors.HexColor('#f0f0f0')),
                ('PADDING', (0, 0), (-1, -1), 6),
            ]))
            elements.append(emp_table)
            elements.append(Spacer(1, 12))
            
            # Earnings and Deductions
            salary_data = [
                ['Earnings', 'Amount (₹)', 'Deductions', 'Amount (₹)'],
                ['Basic Salary', f"{row['basic_salary']:.2f}", 'Loan Deduction', f"{row['loan_deduction']:.2f}"],
                ['Allowances', f"{row['allowances']:.2f}", 'Other Deductions', f"{row['deductions']:.2f}"],
                ['Overtime', f"{row['overtime']:.2f}", '', ''],
                ['', '', '', ''],
                ['Gross Salary', f"{(row['basic_salary'] + row['allowances'] + row['overtime']):.2f}", 
                 'Total Deductions', f"{(row['loan_deduction'] + row['deductions']):.2f}"],
            ]
            salary_table = Table(salary_data, colWidths=[2*inch, 1.5*inch, 2*inch, 1.5*inch])
            salary_table.setStyle(TableStyle([
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, -1), 9),
                ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4a90e2')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor('#f0f0f0')),
                ('ALIGN', (1, 1), (1, -1), 'RIGHT'),
                ('ALIGN', (3, 1), (3, -1), 'RIGHT'),
                ('PADDING', (0, 0), (-1, -1), 6),
            ]))
            elements.append(salary_table)
            elements.append(Spacer(1, 12))
            
            # Net Salary
            net_data = [
                ['Net Salary', f"₹ {row['net_salary']:.2f}"],
            ]
            net_table = Table(net_data, colWidths=[4.5*inch, 1.5*inch])
            net_table.setStyle(TableStyle([
                ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, -1), 12),
                ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#4CAF50')),
                ('TEXTCOLOR', (0, 0), (-1, -1), colors.whitesmoke),
                ('ALIGN', (1, 0), (1, 0), 'RIGHT'),
                ('PADDING', (0, 0), (-1, -1), 10),
            ]))
            elements.append(net_table)
            elements.append(Spacer(1, 12))
            
            # Footer
            footer_text = f"Generated on: {row['generated_at']} | Status: {row['status']}"
            footer = Paragraph(footer_text, styles['Normal'])
            elements.append(footer)
            
            # Add page break if not last payslip
            if idx < len(payslips) - 1:
                elements.append(PageBreak())
        
        # Build PDF
        doc.build(elements)
        
        # Get PDF data
        pdf_data = buffer.getvalue()
        buffer.close()
        
        # Create response
        from flask import make_response
        response = make_response(pdf_data)
        response.headers['Content-Type'] = 'application/pdf'
        filename = f'payslips_{month}_{year}.pdf' if month and year else 'payslips_all.pdf'
        response.headers['Content-Disposition'] = f'attachment; filename={filename}'
        
        return response
    
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'success': False, 'message': f'Server error: {str(e)}'}), 500


# ==================== CLIENT MANAGEMENT ROUTES ====================

@app.route('/client-details')
def client_details():
    """Serve client details page"""
    user_data = {
        'first_name': session.get('first_name', 'User'),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('client-details.html', user=user_data)

@app.route('/test-clients')
def test_clients():
    """Test page for debugging"""
    return render_template('test-clients.html')

@app.route('/add-client')
def add_client():
    """Serve add client page"""
    user_data = {
        'first_name': session.get('first_name', 'User'),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('add-client.html', user=user_data)

@app.route('/api/clients', methods=['GET'])
def get_clients():
    """Get all clients"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM clients ORDER BY created_at DESC')
        clients = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return jsonify({'success': True, 'clients': clients})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/clients', methods=['POST'])
def add_client_api():
    """Add new client"""
    try:
        data = request.json
        
        # Generate client ID (ESS + 4 random digits)
        import random
        client_id = f"ESS{random.randint(1000, 9999):04d}"
        
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO clients (
                client_id, client_name, short_name, contact_person, person_designation,
                phone_numbers, email_id, cc, our_gstin, billing_line1, billing_line2,
                billing_line3, state, state_code, gstin_unique_id, ship_to_line1,
                ship_to_line2, ship_to_line3, ship_to_state, ship_to_state_code,
                ship_to_gstin, pt_state, lwf_state, buyers_order_no, esi_branch,
                location, bank_name, bank_branch, city, created_by
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            client_id, data.get('clientName'), data.get('shortName'),
            data.get('contactPerson'), data.get('personDesignation'),
            data.get('phoneNumbers'), data.get('emailId'), data.get('cc'),
            data.get('ourGstin'), data.get('billingLine1'), data.get('billingLine2'),
            data.get('billingLine3'), data.get('state'), data.get('stateCode'),
            data.get('gstinUniqueId'), data.get('shipToLine1'), data.get('shipToLine2'),
            data.get('shipToLine3'), data.get('shipToState'), data.get('shipToStateCode'),
            data.get('shipToGstin'), data.get('ptState'), data.get('lwfState'),
            data.get('buyersOrderNo'), data.get('esiBranch'), data.get('location'),
            data.get('bankName'), data.get('bankBranch'), data.get('city'),
            session.get('user_id', 'system')
        ))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Client added successfully', 'clientId': client_id})
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/clients/<int:client_id>', methods=['DELETE'])
def delete_client(client_id):
    """Delete client"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM clients WHERE id = ?', (client_id,))
        conn.commit()
        conn.close()
        return jsonify({'success': True, 'message': 'Client deleted successfully'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


# ==================== CONTRACT ROUTES ====================

@app.route('/contracts')
def contracts():
    """Serve contracts page"""
    user_data = {
        'first_name': session.get('first_name', 'User'),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('contract.html', user=user_data)

@app.route('/add-contract')
def add_contract():
    """Serve add contract page"""
    user_data = {
        'first_name': session.get('first_name', 'User'),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('add-new-contract.html', user=user_data)

@app.route('/api/contracts', methods=['GET'])
def get_contracts():
    """Get all contracts"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM contracts ORDER BY created_at DESC')
        contracts = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return jsonify({'success': True, 'contracts': contracts})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/contracts', methods=['POST'])
def add_contract_api():
    """Add new contract"""
    try:
        data = request.json
        
        conn = get_db()
        cursor = conn.cursor()
        
        # Check if a similar contract already exists (same client, overlapping dates)
        cursor.execute('''
            SELECT contract_id FROM contracts 
            WHERE client_id = ? 
            AND (
                (starting_date <= ? AND ending_date >= ?) OR
                (starting_date <= ? AND ending_date >= ?) OR
                (starting_date >= ? AND ending_date <= ?)
            )
        ''', (
            data.get('clientId'),
            data.get('startingDate'), data.get('startingDate'),
            data.get('endingDate'), data.get('endingDate'),
            data.get('startingDate'), data.get('endingDate')
        ))
        
        existing = cursor.fetchone()
        if existing:
            conn.close()
            return jsonify({
                'success': False, 
                'message': f'A contract already exists for this client with overlapping dates: {existing["contract_id"]}'
            }), 400
        
        # Generate unique contract ID
        import random
        max_attempts = 10
        contract_id = None
        
        for _ in range(max_attempts):
            temp_id = f"{data.get('clientId')}/{random.randint(10, 99):02d}"
            cursor.execute('SELECT id FROM contracts WHERE contract_id = ?', (temp_id,))
            if not cursor.fetchone():
                contract_id = temp_id
                break
        
        if not contract_id:
            conn.close()
            return jsonify({'success': False, 'message': 'Could not generate unique contract ID'}), 500
        
        cursor.execute('''
            INSERT INTO contracts (
                contract_id, client_id, client_name, starting_date, ending_date,
                validity_date, billing_dates, paysheet_dates, type_of_work,
                payment_type, wages_type, bg_amount, material_cost, machinery_cost,
                service_desc, service_charge, contract_description, invoice_description,
                gst_type, gst_spl, gst_spl_percent, created_by
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            contract_id, data.get('clientId'), data.get('clientName'),
            data.get('startingDate'), data.get('endingDate'), data.get('validityDate'),
            data.get('billingDates'), data.get('paysheetDates'), data.get('typeOfWork'),
            data.get('paymentType'), data.get('wagesType'), data.get('bgAmount', 0),
            data.get('materialCost', 0), data.get('machineryCost', 0),
            data.get('serviceDesc'), data.get('serviceCharge', 0),
            data.get('contractDescription'), data.get('invoiceDescription'),
            data.get('gstType'), data.get('gstSpl'), data.get('gstSplPercent', 0),
            session.get('user_id', 'system')
        ))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Contract added successfully', 'contractId': contract_id})
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/contracts/<int:contract_id>', methods=['DELETE'])
def delete_contract(contract_id):
    """Delete contract"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM contracts WHERE id = ?', (contract_id,))
        conn.commit()
        conn.close()
        return jsonify({'success': True, 'message': 'Contract deleted successfully'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


# ==================== CLIENT ATTENDANCE ROUTES ====================

@app.route('/client-attendance')
def client_attendance():
    """Serve client attendance page"""
    user_data = {
        'first_name': session.get('first_name', 'User'),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('client-attendance.html', user=user_data)

@app.route('/api/client-attendance', methods=['GET'])
def get_client_attendance():
    """Get all client attendance records"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM client_attendance ORDER BY created_at DESC')
        records = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return jsonify({'success': True, 'records': records})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/client-attendance', methods=['POST'])
def add_client_attendance():
    """Add client attendance record"""
    try:
        data = request.json
        
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO client_attendance (
                client_id, client_name, contract_id, month, year, ot_type,
                attendance_mode, phone_no, contact_person, created_by
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            data.get('clientId'), data.get('clientName'), data.get('contractId'),
            data.get('month'), data.get('year'), data.get('otType'),
            data.get('attendanceMode'), data.get('phoneNo'), data.get('contactPerson'),
            session.get('user_id', 'system')
        ))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Client attendance saved successfully'})
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


# ==================== LICENSE ROUTES ====================

@app.route('/licenses')
def licenses():
    """Serve licenses page"""
    user_data = {
        'first_name': session.get('first_name', 'User'),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('license.html', user=user_data)

@app.route('/add-license')
def add_license():
    """Serve add license page"""
    user_data = {
        'first_name': session.get('first_name', 'User'),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('add-license.html', user=user_data)

@app.route('/api/licenses', methods=['GET'])
def get_licenses():
    """Get all licenses"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM licenses ORDER BY created_at DESC')
        licenses = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return jsonify({'success': True, 'licenses': licenses})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/licenses', methods=['POST'])
def add_license_api():
    """Add new license"""
    try:
        data = request.json
        
        conn = get_db()
        cursor = conn.cursor()
        
        # Check for duplicate license (same client + overlapping dates)
        cursor.execute('''
            SELECT license_no FROM licenses 
            WHERE client_id = ? 
            AND (
                (start_date <= ? AND end_date >= ?) OR
                (start_date <= ? AND end_date >= ?) OR
                (start_date >= ? AND end_date <= ?)
            )
        ''', (
            data.get('clientId'),
            data.get('startDate'), data.get('startDate'),
            data.get('endDate'), data.get('endDate'),
            data.get('startDate'), data.get('endDate')
        ))
        
        existing = cursor.fetchone()
        if existing:
            conn.close()
            return jsonify({
                'success': False, 
                'message': f'A license already exists for this client with overlapping dates: {existing["license_no"]}'
            }), 400
        
        cursor.execute('''
            INSERT INTO licenses (
                license_no, client_id, client_name, location, start_date, end_date, created_by
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            data.get('licenseNo'), data.get('clientId'), data.get('clientName'),
            data.get('location'), data.get('startDate'), data.get('endDate'),
            session.get('user_id', 'system')
        ))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': 'License added successfully'})
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/licenses/<int:license_id>', methods=['DELETE'])
def delete_license(license_id):
    """Delete license"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM licenses WHERE id = ?', (license_id,))
        conn.commit()
        conn.close()
        return jsonify({'success': True, 'message': 'License deleted successfully'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


# ==================== BILLING ROUTES ====================

@app.route('/billing')
def billing():
    """Serve billing page"""
    user_data = {
        'first_name': session.get('first_name', 'User'),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('billing.html', user=user_data)

@app.route('/api/billing', methods=['GET'])
def get_billing():
    """Get all billing records"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM billing ORDER BY created_at DESC')
        records = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return jsonify({'success': True, 'records': records})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/invoice/<bill_no>')
def view_invoice(bill_no):
    """View invoice by bill number"""
    try:
        # For now, create invoice from form data passed via session or query params
        # In production, this would fetch from database
        invoice_data = {
            'bill_no': bill_no,
            'client_id': request.args.get('client_id', ''),
            'client_name': request.args.get('client_name', ''),
            'month': request.args.get('month', ''),
            'year': request.args.get('year', ''),
            'bill_date': request.args.get('bill_date', ''),
            'to_date': request.args.get('to_date', ''),
            'po_no': request.args.get('po_no', ''),
            'jp_code': request.args.get('jp_code', ''),
            'nature_of_supply': request.args.get('nature_of_supply', ''),
            'place_of_supply': request.args.get('place_of_supply', ''),
            'total_amount': request.args.get('total_amount', '0'),
            'gstin': request.args.get('gstin', '')
        }
        
        return render_template('invoice.html', invoice=invoice_data)
    except Exception as e:
        return f"Error generating invoice: {str(e)}", 500

@app.route('/api/billing', methods=['POST'])
def generate_billing():
    """Generate billing/invoice"""
    try:
        data = request.json
        
        # Generate bill number
        import random
        bill_no = f"INV{random.randint(10000, 99999)}"
        
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO billing (
                bill_no, client_id, client_name, month, year, bill_type,
                bill_date, to_date, po_no, jp_code, nature_of_supply,
                place_of_supply, total_amount, created_by
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            bill_no, data.get('clientId'), data.get('clientName'),
            data.get('month'), data.get('year'), data.get('billType'),
            data.get('billDate'), data.get('toDate'), data.get('poNo'),
            data.get('jpCode'), data.get('natureOfSupply'), data.get('placeOfSupply'),
            data.get('totalAmount', 0), session.get('user_id', 'system')
        ))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Bill generated successfully', 'billNo': bill_no})
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


# ==================== RECEIPTS ROUTES ====================

@app.route('/receipts')
def receipts():
    """Serve receipts page"""
    user_data = {
        'first_name': session.get('first_name', 'User'),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('add-receipt.html', user=user_data)

@app.route('/api/receipts', methods=['GET'])
def get_receipts():
    """Get all receipts"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM receipts ORDER BY created_at DESC')
        receipts = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return jsonify({'success': True, 'receipts': receipts})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/receipts', methods=['POST'])
def add_receipt():
    """Add new receipt"""
    try:
        data = request.json
        
        # Generate receipt number
        import random
        receipt_no = f"REC{random.randint(10000, 99999)}"
        
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO receipts (
                receipt_no, client_id, client_name, amount, received_mode,
                received_date, dd_cheque_no, dd_cheque_date, bank_name,
                extra_amount, created_by
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            receipt_no, data.get('clientId'), data.get('clientName'),
            data.get('amount'), data.get('receivedMode'), data.get('receivedDate'),
            data.get('ddChequeNo'), data.get('ddChequeDate'), data.get('bankName'),
            data.get('extraAmount', 0), session.get('user_id', 'system')
        ))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Receipt added successfully', 'receiptNo': receipt_no})
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/receipts/<int:receipt_id>', methods=['DELETE'])
def delete_receipt(receipt_id):
    """Delete receipt"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM receipts WHERE id = ?', (receipt_id,))
        conn.commit()
        conn.close()
        return jsonify({'success': True, 'message': 'Receipt deleted successfully'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


# ==================== INVENTORY ROUTES ====================

@app.route('/inventory')
def inventory():
    """Serve inventory main page"""
    user_data = {
        'first_name': session.get('first_name', 'User'),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('inventory.html', user=user_data)

@app.route('/inventory/add-item')
def inventory_add_item():
    """Serve add inventory item page"""
    user_data = {
        'first_name': session.get('first_name', 'User'),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('inv-addnewitem.html', user=user_data)

@app.route('/api/inventory/items', methods=['GET'])
def get_inventory_items():
    """Get all inventory items"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM inventory_items ORDER BY created_at DESC')
        items = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return jsonify({'success': True, 'items': items})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/inventory/items', methods=['POST'])
def add_inventory_item():
    """Add new inventory item"""
    try:
        data = request.json
        print(f"Received data: {data}")  # Debug log
        
        # Generate item ID (U + 3 digits)
        import random
        item_id = f"U{random.randint(100, 999):03d}"
        
        conn = get_db()
        cursor = conn.cursor()
        
        # Check if item ID already exists
        cursor.execute('SELECT id FROM inventory_items WHERE item_id = ?', (item_id,))
        if cursor.fetchone():
            # Generate new ID if exists
            item_id = f"U{random.randint(100, 999):03d}"
        
        cursor.execute('''
            INSERT INTO inventory_items (
                item_id, item_name, brand, category, hsn_number, 
                gst_percent, unit, description, created_by
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            item_id, data.get('itemName'), data.get('brand'),
            data.get('category'), data.get('hsnNumber'), data.get('gstPercent', 0),
            data.get('unit'), data.get('description'),
            session.get('user_id', 'system')
        ))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Item added successfully', 'itemId': item_id})
    
    except Exception as e:
        print(f"Error in add_inventory_item: {str(e)}")  # Debug log
        import traceback
        traceback.print_exc()  # Print full stack trace
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/inventory/items/<int:item_id>', methods=['DELETE'])
def delete_inventory_item(item_id):
    """Delete inventory item"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM inventory_items WHERE id = ?', (item_id,))
        conn.commit()
        conn.close()
        return jsonify({'success': True, 'message': 'Item deleted successfully'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


if __name__ == '__main__':
    print("Initializing database...")
    init_db()
    print("\nStarting Flask server...")
    print("Access the application at: http://localhost:5000")
    
    # Get port from environment variable (for deployment platforms)
    port = int(os.environ.get('PORT', 5000))
    
    # Set debug based on environment
    debug_mode = os.environ.get('FLASK_ENV') != 'production'
    
    app.run(debug=debug_mode, host='0.0.0.0', port=port)
