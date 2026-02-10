"""
Client Management Routes Blueprint
Handles: Client Details, Contracts, Licenses, Billing, Receipts, Attendance
"""
from flask import Blueprint, render_template, request, jsonify, session, redirect
from functools import wraps

clients_bp = Blueprint('clients', __name__)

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

@clients_bp.route('/client-details')
@require_login
def client_details():
    """Serve client details page"""
    user_data = {
        'first_name': session.get('first_name', ''),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('client-details.html', user=user_data)

@clients_bp.route('/contract')
@require_login
def contracts():
    """Serve contracts page"""
    user_data = {
        'first_name': session.get('first_name', ''),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('contract.html', user=user_data)

@clients_bp.route('/license')
@require_login
def licenses():
    """Serve licenses page"""
    user_data = {
        'first_name': session.get('first_name', ''),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('license.html', user=user_data)

@clients_bp.route('/client-attendance')
@require_login
def client_attendance():
    """Serve client attendance page"""
    user_data = {
        'first_name': session.get('first_name', ''),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('client-attendance.html', user=user_data)

@clients_bp.route('/billing')
@require_login
def billing():
    """Serve billing page"""
    user_data = {
        'first_name': session.get('first_name', ''),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('billing.html', user=user_data)

@clients_bp.route('/receipt')
@require_login
def receipts():
    """Serve receipts page"""
    user_data = {
        'first_name': session.get('first_name', ''),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('receipt.html', user=user_data)
