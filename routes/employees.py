"""
Employee Management Routes Blueprint
Handles: Employee Details, Salary, Attendance, Loans, Payslips
"""
from flask import Blueprint, render_template, request, jsonify, session, redirect
from functools import wraps

employees_bp = Blueprint('employees', __name__)

DATABASE = 'users.db'

def get_db():
    """Get database connection"""
    import sqlite3
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def require_login(f):
    """Decorator to require login"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect('/login')
        return f(*args, **kwargs)
    return decorated_function

@employees_bp.route('/emp-details')
@require_login
def emp_details():
    """Serve the employee details page"""
    user_data = {
        'first_name': session.get('first_name', ''),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('emp-details.html', user=user_data)

@employees_bp.route('/emp-salary')
@require_login
def emp_salary():
    """Serve the employee salary structure page"""
    return render_template('emp-salary.html')

@employees_bp.route('/attendance')
@require_login
def attendance():
    """Serve the attendance page"""
    user_data = {
        'first_name': session.get('first_name', ''),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('attendance.html', user=user_data)

@employees_bp.route('/loans')
@require_login
def loans():
    """Serve the loans page"""
    user_data = {
        'first_name': session.get('first_name', ''),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('loans.html', user=user_data)

@employees_bp.route('/payslip')
@require_login
def payslip():
    """Serve the payslip page"""
    user_data = {
        'first_name': session.get('first_name', ''),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('payslip.html', user=user_data)

# API Routes
@employees_bp.route('/api', methods=['GET'])
def get_employees():
    """Get all employees"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM employees ORDER BY created_at DESC')
        employees = cursor.fetchall()
        conn.close()
        
        employees_list = []
        for emp in employees:
            employees_list.append({
                'id': emp[0],
                'emp_id': emp[1],
                'emp_name': emp[2],
                'father_name': emp[3],
                'designation': emp[4],
                'epf_no': emp[5],
                'uan_no': emp[6],
                'esi_no': emp[7],
                'aadhar_no': emp[8],
                'bank_account': emp[9],
                'bank_name': emp[10],
                'ifsc_code': emp[11],
                'doj': emp[12],
                'dob': emp[13],
                'dol': emp[14],
                'doe': emp[15],
                'unit_name': emp[16],
                'mobile': emp[17],
                'email': emp[18],
                'address': emp[19],
                'status': emp[20]
            })
        
        return jsonify({'success': True, 'employees': employees_list}), 200
        
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'success': False, 'message': 'Server error'}), 500
