"""
Employee Additional API Routes
Salary, Attendance, Loans, Payslips
"""
from flask import request, jsonify, session
from datetime import datetime
import sqlite3

DATABASE = 'users.db'

def get_db():
    """Get database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def register_employee_apis(bp):
    """Register all additional employee API routes"""
    
    # ==================== SALARY ====================
    @bp.route('/api/salary', methods=['GET'])
    def get_salary_structures():
        """Get all employee salary structures"""
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('''
                SELECT es.*, e.emp_name 
                FROM employee_salary es
                LEFT JOIN employees e ON es.emp_id = e.emp_id
                ORDER BY es.created_at DESC
            ''')
            salaries = [dict(row) for row in cursor.fetchall()]
            conn.close()
            return jsonify({'success': True, 'salaries': salaries})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    @bp.route('/api/salary', methods=['POST'])
    def add_salary_structure():
        """Add employee salary structure"""
        try:
            data = request.json
            conn = get_db()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO employee_salary (
                    emp_id, status, from_date, basic, cca, wa, spl_allowance, nots,
                    travelling_allowance, addl_4hr, rel_allowance, ot_esic_days,
                    gun_allowance, fire_allowance, gross_salary, created_by
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                data.get('empId'), data.get('status', 'Active'), data.get('fromDate'),
                data.get('basic', 0), data.get('cca', 0), data.get('wa', 0),
                data.get('splAllowance', 0), data.get('nots', ''),
                data.get('travellingAllowance', 0), data.get('addl4hr', 0),
                data.get('relAllowance', 0), data.get('otEsicDays', ''),
                data.get('gunAllowance', 0), data.get('fireAllowance', 0),
                data.get('grossSalary', 0), session.get('user_id', 'system')
            ))
            
            conn.commit()
            conn.close()
            return jsonify({'success': True, 'message': 'Salary structure added successfully'})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    # ==================== ATTENDANCE ====================
    @bp.route('/api/attendance', methods=['GET'])
    def get_attendance():
        """Get all attendance records"""
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM attendance ORDER BY created_at DESC')
            attendance = [dict(row) for row in cursor.fetchall()]
            conn.close()
            return jsonify({'success': True, 'attendance': attendance})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    @bp.route('/api/attendance', methods=['POST'])
    def add_attendance():
        """Add attendance record"""
        try:
            data = request.json
            conn = get_db()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO attendance (
                    emp_id, emp_name, designation, month, year, nod, ots, wos, nhs,
                    pl_days, meal_days, ot_hrs, cash_advance, advance, uniform_deduction,
                    other_deduction, reimbursement, arrears, joining_date, relieving_date,
                    transfer_type, esi_applicable, pf_applicable, pt_applicable, created_by
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                data.get('empId'), data.get('empName'), data.get('designation'),
                data.get('month'), data.get('year'), data.get('nod', 0),
                data.get('ots', 0), data.get('wos', 0), data.get('nhs', 0),
                data.get('plDays', 0), data.get('mealDays', 0), data.get('otHrs', 0),
                data.get('cashAdvance', 0), data.get('advance', 0),
                data.get('uniformDeduction', 0), data.get('otherDeduction', 0),
                data.get('reimbursement', 0), data.get('arrears', 0),
                data.get('joiningDate'), data.get('relievingDate'),
                data.get('transferType'), data.get('esiApplicable', 1),
                data.get('pfApplicable', 1), data.get('ptApplicable', 1),
                session.get('user_id', 'system')
            ))
            
            conn.commit()
            conn.close()
            return jsonify({'success': True, 'message': 'Attendance added successfully'})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    @bp.route('/api/attendance/<int:attendance_id>', methods=['DELETE'])
    def delete_attendance(attendance_id):
        """Delete attendance record"""
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('DELETE FROM attendance WHERE id = ?', (attendance_id,))
            conn.commit()
            conn.close()
            return jsonify({'success': True, 'message': 'Attendance deleted successfully'})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    # ==================== LOANS ====================
    @bp.route('/api/loans', methods=['GET'])
    def get_loans():
        """Get all loan records"""
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('''
                SELECT l.*, e.emp_name 
                FROM loans l
                LEFT JOIN employees e ON l.emp_id = e.emp_id
                ORDER BY l.created_at DESC
            ''')
            loans = [dict(row) for row in cursor.fetchall()]
            conn.close()
            return jsonify({'success': True, 'loans': loans})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    @bp.route('/api/loans', methods=['POST'])
    def add_loan():
        """Add loan record"""
        try:
            data = request.json
            conn = get_db()
            cursor = conn.cursor()
            
            import random
            loan_no = f"LN{random.randint(1000, 9999)}"
            
            cursor.execute('''
                INSERT INTO loans (
                    loan_no, emp_id, emp_name, loan_amount, loan_type, no_of_installments,
                    loan_cutting_month, loan_issue_date, description, remaining_amount,
                    status, created_by
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                loan_no, data.get('empId'), data.get('empName'),
                data.get('loanAmount'), data.get('loanType'),
                data.get('noOfInstallments'), data.get('loanCuttingMonth'),
                data.get('loanIssueDate'), data.get('description'),
                data.get('loanAmount'), 'Active', session.get('user_id', 'system')
            ))
            
            conn.commit()
            conn.close()
            return jsonify({'success': True, 'message': 'Loan added successfully', 'loanNo': loan_no})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    @bp.route('/api/loans/<int:loan_id>', methods=['DELETE'])
    def delete_loan(loan_id):
        """Delete loan record"""
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('DELETE FROM loans WHERE id = ?', (loan_id,))
            conn.commit()
            conn.close()
            return jsonify({'success': True, 'message': 'Loan deleted successfully'})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    # ==================== PAYSLIPS ====================
    @bp.route('/api/payslips', methods=['GET'])
    def get_payslips():
        """Get all payslip records"""
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('''
                SELECT p.*, e.emp_name 
                FROM payslips p
                LEFT JOIN employees e ON p.emp_id = e.emp_id
                ORDER BY p.generated_at DESC
            ''')
            payslips = [dict(row) for row in cursor.fetchall()]
            conn.close()
            return jsonify({'success': True, 'payslips': payslips})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    @bp.route('/api/payslips/generate', methods=['POST'])
    def generate_payslip():
        """Generate payslip for employees"""
        try:
            data = request.json
            conn = get_db()
            cursor = conn.cursor()
            
            import random
            payslip_no = f"PS{random.randint(10000, 99999)}"
            
            cursor.execute('''
                INSERT INTO payslips (
                    payslip_no, emp_id, emp_name, month, year, client_id, client_name,
                    basic_salary, allowances, overtime, deductions, loan_deduction,
                    net_salary, payment_type, status, generated_by
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                payslip_no, data.get('empId'), data.get('empName'),
                data.get('month'), data.get('year'), data.get('clientId'),
                data.get('clientName'), data.get('basicSalary', 0),
                data.get('allowances', 0), data.get('overtime', 0),
                data.get('deductions', 0), data.get('loanDeduction', 0),
                data.get('netSalary', 0), data.get('paymentType'),
                'Generated', session.get('user_id', 'system')
            ))
            
            conn.commit()
            conn.close()
            return jsonify({'success': True, 'message': 'Payslip generated successfully', 'payslipNo': payslip_no})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500
