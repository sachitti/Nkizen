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


# API Routes
@clients_bp.route('/api/clients', methods=['GET'])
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

@clients_bp.route('/api/clients', methods=['POST'])
def add_client_api():
    """Add new client"""
    try:
        import random
        data = request.json
        
        # Generate client ID (ESS + 4 random digits)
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

@clients_bp.route('/api/clients/<int:client_id>', methods=['DELETE'])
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

# Import and register additional client API routes
from routes.clients_apis import register_client_apis
register_client_apis(clients_bp)
