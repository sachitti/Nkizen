"""
Client Additional API Routes
Contracts, Licenses, Billing, Receipts, Client Attendance
"""
from flask import request, jsonify, session
import sqlite3
import random

DATABASE = 'users.db'

def get_db():
    """Get database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def register_client_apis(bp):
    """Register all additional client API routes"""
    
    # ==================== CONTRACTS ====================
    @bp.route('/api/contracts', methods=['GET'])
    def get_contracts():
        """Get all contracts"""
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM contracts ORDER BY created_at DESC')
            contracts = [dict(row) for row in cursor.fetchall()]
            conn.close()
            return jsonify({'success': True, 'contracts': contracts})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    @bp.route('/api/contracts', methods=['POST'])
    def add_contract_api():
        """Add new contract"""
        try:
            data = request.json
            contract_id = f"CON{random.randint(1000, 9999)}"
            
            conn = get_db()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO contracts (
                    contract_id, client_id, client_name, starting_date, ending_date,
                    validity_date, billing_dates, paysheet_dates, type_of_work,
                    payment_type, wages_type, bg_amount, material_cost, machinery_cost,
                    service_desc, service_charge, contract_description, invoice_description,
                    gst_type, gst_spl, gst_spl_percent, status, created_by
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                contract_id, data.get('clientId'), data.get('clientName'),
                data.get('startingDate'), data.get('endingDate'), data.get('validityDate'),
                data.get('billingDates'), data.get('paysheetDates'), data.get('typeOfWork'),
                data.get('paymentType'), data.get('wagesType'), data.get('bgAmount', 0),
                data.get('materialCost', 0), data.get('machineryCost', 0),
                data.get('serviceDesc'), data.get('serviceCharge', 0),
                data.get('contractDescription'), data.get('invoiceDescription'),
                data.get('gstType'), data.get('gstSpl'), data.get('gstSplPercent', 0),
                'Active', session.get('user_id', 'system')
            ))
            
            conn.commit()
            conn.close()
            return jsonify({'success': True, 'message': 'Contract added successfully', 'contractId': contract_id})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    @bp.route('/api/contracts/<int:contract_id>', methods=['DELETE'])
    def delete_contract(contract_id):
        """Delete contract"""
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('DELETE FROM contracts WHERE id = ?', (contract_id,))
            conn.commit()
            conn.close()
            return jsonify({'success': True, 'message': 'Contract deleted successfully'})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    # ==================== CLIENT ATTENDANCE ====================
    @bp.route('/api/client-attendance', methods=['GET'])
    def get_client_attendance():
        """Get all client attendance records"""
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM client_attendance ORDER BY created_at DESC')
            attendance = [dict(row) for row in cursor.fetchall()]
            conn.close()
            return jsonify({'success': True, 'attendance': attendance})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    @bp.route('/api/client-attendance', methods=['POST'])
    def add_client_attendance():
        """Add client attendance record"""
        try:
            data = request.json
            conn = get_db()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO client_attendance (
                    client_id, client_name, contract_id, month, year, ot_type,
                    attendance_mode, phone_no, contact_person, created_by
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                data.get('clientId'), data.get('clientName'), data.get('contractId'),
                data.get('month'), data.get('year'), data.get('otType'),
                data.get('attendanceMode'), data.get('phoneNo'),
                data.get('contactPerson'), session.get('user_id', 'system')
            ))
            
            conn.commit()
            conn.close()
            return jsonify({'success': True, 'message': 'Client attendance added successfully'})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    # ==================== LICENSES ====================
    @bp.route('/api/licenses', methods=['GET'])
    def get_licenses():
        """Get all licenses"""
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM licenses ORDER BY created_at DESC')
            licenses = [dict(row) for row in cursor.fetchall()]
            conn.close()
            return jsonify({'success': True, 'licenses': licenses})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    @bp.route('/api/licenses', methods=['POST'])
    def add_license_api():
        """Add new license"""
        try:
            data = request.json
            license_no = f"LIC{random.randint(1000, 9999)}"
            
            conn = get_db()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO licenses (
                    license_no, client_id, client_name, location, start_date,
                    end_date, status, created_by
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                license_no, data.get('clientId'), data.get('clientName'),
                data.get('location'), data.get('startDate'), data.get('endDate'),
                'Active', session.get('user_id', 'system')
            ))
            
            conn.commit()
            conn.close()
            return jsonify({'success': True, 'message': 'License added successfully', 'licenseNo': license_no})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    @bp.route('/api/licenses/<int:license_id>', methods=['DELETE'])
    def delete_license(license_id):
        """Delete license"""
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('DELETE FROM licenses WHERE id = ?', (license_id,))
            conn.commit()
            conn.close()
            return jsonify({'success': True, 'message': 'License deleted successfully'})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    # ==================== BILLING ====================
    @bp.route('/api/billing', methods=['GET'])
    def get_billing():
        """Get all billing records"""
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM billing ORDER BY created_at DESC')
            billing = [dict(row) for row in cursor.fetchall()]
            conn.close()
            return jsonify({'success': True, 'billing': billing})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    @bp.route('/api/billing', methods=['POST'])
    def generate_billing():
        """Generate billing/invoice"""
        try:
            data = request.json
            bill_no = f"INV{random.randint(10000, 99999)}"
            
            conn = get_db()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO billing (
                    bill_no, client_id, client_name, month, year, bill_type,
                    bill_date, to_date, po_no, jp_code, nature_of_supply,
                    place_of_supply, total_amount, status, created_by
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                bill_no, data.get('clientId'), data.get('clientName'),
                data.get('month'), data.get('year'), data.get('billType'),
                data.get('billDate'), data.get('toDate'), data.get('poNo'),
                data.get('jpCode'), data.get('natureOfSupply'),
                data.get('placeOfSupply'), data.get('totalAmount', 0),
                'Generated', session.get('user_id', 'system')
            ))
            
            conn.commit()
            conn.close()
            return jsonify({'success': True, 'message': 'Billing generated successfully', 'billNo': bill_no})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    # ==================== RECEIPTS ====================
    @bp.route('/api/receipts', methods=['GET'])
    def get_receipts():
        """Get all receipts"""
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM receipts ORDER BY created_at DESC')
            receipts = [dict(row) for row in cursor.fetchall()]
            conn.close()
            return jsonify({'success': True, 'receipts': receipts})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    @bp.route('/api/receipts', methods=['POST'])
    def add_receipt():
        """Add new receipt"""
        try:
            data = request.json
            receipt_no = f"REC{random.randint(10000, 99999)}"
            
            conn = get_db()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO receipts (
                    receipt_no, client_id, client_name, amount, received_mode,
                    received_date, dd_cheque_no, dd_cheque_date, bank_name,
                    extra_amount, status, created_by
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                receipt_no, data.get('clientId'), data.get('clientName'),
                data.get('amount'), data.get('receivedMode'), data.get('receivedDate'),
                data.get('ddChequeNo'), data.get('ddChequeDate'), data.get('bankName'),
                data.get('extraAmount', 0), 'Received', session.get('user_id', 'system')
            ))
            
            conn.commit()
            conn.close()
            return jsonify({'success': True, 'message': 'Receipt added successfully', 'receiptNo': receipt_no})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    @bp.route('/api/receipts/<int:receipt_id>', methods=['DELETE'])
    def delete_receipt(receipt_id):
        """Delete receipt"""
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('DELETE FROM receipts WHERE id = ?', (receipt_id,))
            conn.commit()
            conn.close()
            return jsonify({'success': True, 'message': 'Receipt deleted successfully'})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500
