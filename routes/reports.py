"""
Reports Routes Blueprint
Handles: Employee Reports, Client Reports
"""
from flask import Blueprint, render_template, request, jsonify, session, redirect
from functools import wraps

reports_bp = Blueprint('reports', __name__)

def require_login(f):
    """Decorator to require login"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect('/login')
        return f(*args, **kwargs)
    return decorated_function

@reports_bp.route('/emp-report')
@require_login
def emp_report():
    """Employee reports dashboard"""
    user_data = {
        'first_name': session.get('first_name', ''),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('emp-report.html', user=user_data)

@reports_bp.route('/client-report')
@require_login
def client_report():
    """Client reports dashboard"""
    user_data = {
        'first_name': session.get('first_name', ''),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('client-report.html', user=user_data)

@reports_bp.route('/reports/<report_name>')
@require_login
def report_page(report_name):
    """Generic route for all report pages"""
    user_data = {
        'first_name': session.get('first_name', ''),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template(f'{report_name}.html', user=user_data)
