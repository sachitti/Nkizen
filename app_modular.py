#!/usr/bin/env python3
"""
Modular Flask Application with Blueprints
Backend: Python Flask
Database: SQLite
"""

from flask import Flask, request, jsonify, render_template, send_from_directory, session, redirect
from flask_cors import CORS
import sqlite3
import hashlib
import re
from datetime import datetime
import os

# Import blueprints
from routes.auth import auth_bp
from routes.employees import employees_bp
from routes.clients import clients_bp
from routes.inventory import inventory_bp
from routes.reports import reports_bp
from routes.settings import settings_bp

app = Flask(__name__, static_folder='.', static_url_path='')
app.url_map.strict_slashes = False
app.secret_key = os.environ.get('SECRET_KEY', 'nkaizen-consulting-secret-key-2024')
CORS(app, supports_credentials=True)

# Database configuration
DATABASE = 'users.db'

# Register Blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(employees_bp)
app.register_blueprint(clients_bp)
app.register_blueprint(inventory_bp)
app.register_blueprint(reports_bp)
app.register_blueprint(settings_bp)

@app.before_request
def block_static_html():
    """Block direct access to static HTML files"""
    if request.path.endswith('.html'):
        # Allow specific template files
        allowed_static = ['/terms.html', '/privacy.html']
        if request.path in allowed_static:
            return None
        # Redirect all other .html files to login
        return redirect('/login')

def get_db():
    """Get database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize database with all tables"""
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
    
    # Employee Inventory table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS employee_inventory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_id TEXT UNIQUE NOT NULL,
            employee_id TEXT NOT NULL,
            branch TEXT NOT NULL,
            issue_date TEXT NOT NULL,
            total_amount REAL DEFAULT 0,
            status TEXT DEFAULT 'Issued',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (employee_id) REFERENCES employees(emp_id)
        )
    ''')
    
    # Employee Inventory Items table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS employee_inventory_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_id TEXT NOT NULL,
            item_id TEXT NOT NULL,
            item_name TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            price REAL NOT NULL,
            total_amount REAL NOT NULL,
            FOREIGN KEY (transaction_id) REFERENCES employee_inventory(transaction_id)
        )
    ''')
    
    # Purchase Orders (PO) table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS purchase_orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            po_no TEXT UNIQUE NOT NULL,
            vendor_id TEXT,
            vendor_name TEXT,
            po_date TEXT,
            delivery_date TEXT,
            total_amount REAL DEFAULT 0,
            status TEXT DEFAULT 'Pending',
            remarks TEXT,
            created_by TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # PO Items table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS po_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            po_no TEXT NOT NULL,
            item_id TEXT NOT NULL,
            item_name TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            price REAL NOT NULL,
            total_amount REAL NOT NULL,
            FOREIGN KEY (po_no) REFERENCES purchase_orders(po_no)
        )
    ''')
    
    # Inflow/GRN (Goods Receipt Note) table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS inventory_inflow (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            inflow_id TEXT UNIQUE NOT NULL,
            manual_inflow_id TEXT,
            po_no TEXT,
            inflow_date TEXT NOT NULL,
            received_quantity INTEGER DEFAULT 0,
            total_amount REAL DEFAULT 0,
            status TEXT DEFAULT 'Received',
            remarks TEXT,
            created_by TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (po_no) REFERENCES purchase_orders(po_no)
        )
    ''')
    
    # Inflow Items table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS inflow_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            inflow_id TEXT NOT NULL,
            item_id TEXT NOT NULL,
            item_name TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            price REAL NOT NULL,
            total_amount REAL NOT NULL,
            FOREIGN KEY (inflow_id) REFERENCES inventory_inflow(inflow_id)
        )
    ''')
    
    # Vendors table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS vendors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            vendor_id TEXT UNIQUE NOT NULL,
            vendor_name TEXT NOT NULL,
            contact_person TEXT,
            phone TEXT,
            email TEXT,
            address TEXT,
            gstin TEXT,
            status TEXT DEFAULT 'Active',
            created_by TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Branches table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS branches (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            branch_name TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()
    print("✓ Database initialized with all tables")

# Static file routes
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

@app.route('/dashboard')
def dashboard():
    """Serve the dashboard page"""
    if 'user_id' not in session:
        return redirect('/login')
    return render_template('dashboard.html')

if __name__ == '__main__':
    # Initialize database on first run
    init_db()
    
    # Run the application
    print("=" * 50)
    print("🚀 Flask Application Starting (Modular Structure)")
    print("=" * 50)
    print("📦 Blueprints Registered:")
    print("   ✓ auth_bp - Authentication routes")
    print("   ✓ employees_bp - Employee management")
    print("   ✓ clients_bp - Client management")
    print("   ✓ inventory_bp - Inventory management")
    print("   ✓ reports_bp - Reports")
    print("   ✓ settings_bp - Settings & branches")
    print("=" * 50)
    print("🌐 Server running on: http://localhost:5000")
    print("=" * 50)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
