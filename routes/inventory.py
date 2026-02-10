"""
Inventory Management Routes Blueprint
Handles: Items, Purchase Orders, Vendors, Inflow, Employee Inventory, Branch Resources
"""
from flask import Blueprint, render_template, request, jsonify, session, redirect
from functools import wraps

inventory_bp = Blueprint('inventory', __name__)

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

@inventory_bp.route('/inventory')
@require_login
def inventory():
    """Serve inventory main page"""
    user_data = {
        'first_name': session.get('first_name', ''),
        'last_name': session.get('last_name', ''),
        'email': session.get('email', ''),
        'role': session.get('role', 'User')
    }
    return render_template('inventory.html', user=user_data)

# Import and register all inventory API routes
from routes.inventory_apis import register_inventory_apis
register_inventory_apis(inventory_bp)
