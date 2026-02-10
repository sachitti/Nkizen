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
@employees_bp.route('/api/employees', methods=['GET'])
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

@employees_bp.route('/api/employees', methods=['POST'])
def add_employee():
    """Add a new employee"""
    try:
        import sqlite3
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

@employees_bp.route('/api/employees/<int:emp_id>', methods=['DELETE'])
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

# Import and register additional employee API routes
from routes.employees_apis import register_employee_apis
register_employee_apis(employees_bp)
