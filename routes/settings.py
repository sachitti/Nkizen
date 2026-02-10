"""
Settings Routes Blueprint
Handles: Branches, Company Info, Profile, Edit Profile
"""
from flask import Blueprint, render_template, request, jsonify, session, redirect
from functools import wraps

settings_bp = Blueprint('settings', __name__)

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

@settings_bp.route('/settings-branches', methods=['GET', 'POST'])
@require_login
def settings_branches():
    """Branches settings page"""
    conn = get_db()
    cursor = conn.cursor()
    
    if request.method == 'POST':
        branch_name = request.form.get('Txt_Branch', '').strip()
        if branch_name:
            try:
                cursor.execute("INSERT INTO branches (branch_name) VALUES (?)", (branch_name,))
                conn.commit()
            except Exception as e:
                print(f"Error adding branch: {e}")
    
    # Fetch all branches
    cursor.execute("SELECT id, branch_name FROM branches ORDER BY id")
    branches = cursor.fetchall()
    conn.close()
    
    user_data = {
        'first_name': session.get('first_name', ''),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('settings-branches.html', user=user_data, branches=branches)

@settings_bp.route('/profile')
@require_login
def profile():
    """User profile page"""
    user_data = {
        'first_name': session.get('first_name', ''),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('profile.html', user=user_data)

@settings_bp.route('/companyinfo')
@require_login
def companyinfo():
    """Company info page"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE user_id = ?", (session.get('user_id'),))
    company = cursor.fetchone()
    conn.close()
    
    user_data = {
        'first_name': session.get('first_name', ''),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('companyinfo.html', user=user_data, company=company)
