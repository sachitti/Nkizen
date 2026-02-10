"""
Authentication Routes Blueprint
Handles: Login, Signup, Logout, Session Management
"""
from flask import Blueprint, render_template, request, jsonify, session, redirect
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3

auth_bp = Blueprint('auth', __name__)

DATABASE = 'users.db'

def get_db():
    """Get database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def hash_password(password):
    """Hash password using werkzeug"""
    return generate_password_hash(password)

def verify_password(password_hash, password):
    """Verify password against hash"""
    return check_password_hash(password_hash, password)

@auth_bp.route('/')
def index():
    """Serve the signup page"""
    return render_template('signup.html')

@auth_bp.route('/signup')
def signup_page():
    """Serve the signup page"""
    return render_template('signup.html')

@auth_bp.route('/api/signup', methods=['POST'])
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

@auth_bp.route('/login')
def login_page():
    """Serve the login page"""
    return render_template('login.html')

@auth_bp.route('/api/login', methods=['POST'])
def login():
    """Handle user login"""
    try:
        data = request.get_json()
        user_id = data.get('userId', '').strip()
        password = data.get('password', '')
        
        if not user_id or not password:
            return jsonify({'success': False, 'message': 'User ID and password are required'}), 400
        
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM users WHERE user_id = ?', (user_id,))
        user = cursor.fetchone()
        conn.close()
        
        if not user:
            return jsonify({'success': False, 'message': 'Invalid credentials'}), 401
        
        password_hash = user[18]
        
        if not verify_password(password_hash, password):
            return jsonify({'success': False, 'message': 'Invalid credentials'}), 401
        
        session['user_id'] = user[1]
        session['first_name'] = user[2]
        session['last_name'] = user[3]
        session['email'] = user[13]
        session['role'] = 'Admin'
        
        return jsonify({
            'success': True,
            'message': 'Login successful!',
            'user': {
                'user_id': user[1],
                'first_name': user[2],
                'last_name': user[3],
                'email': user[13]
            }
        }), 200
        
    except Exception as e:
        print(f"Login error: {e}")
        return jsonify({'success': False, 'message': 'Server error'}), 500

@auth_bp.route('/api/session', methods=['GET'])
def check_session():
    """Check if user is logged in and return session data"""
    try:
        if 'user_id' in session:
            return jsonify({
                'logged_in': True,
                'user': {
                    'user_id': session.get('user_id'),
                    'first_name': session.get('first_name'),
                    'last_name': session.get('last_name'),
                    'email': session.get('email')
                }
            }), 200
        else:
            return jsonify({'logged_in': False}), 200
    except Exception as e:
        return jsonify({'logged_in': False}), 200

@auth_bp.route('/logout', methods=['POST'])
def logout():
    """Handle user logout"""
    session.clear()
    return jsonify({'success': True, 'message': 'Logged out successfully'}), 200
