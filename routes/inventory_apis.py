"""
Inventory API Routes - All missing API endpoints
This file contains all inventory-related API routes that were missing from inventory.py
"""
from flask import request, jsonify, session
from datetime import datetime
import sqlite3
import random

DATABASE = 'users.db'

def get_db():
    """Get database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def register_inventory_apis(bp):
    """Register all inventory API routes to the blueprint"""
    
    # ==================== INVENTORY ITEMS ====================
    @bp.route('/api/inventory/items', methods=['GET'])
    def get_inventory_items():
        """Get all inventory items"""
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM inventory_items ORDER BY created_at DESC')
            items = [dict(row) for row in cursor.fetchall()]
            conn.close()
            return jsonify({'success': True, 'items': items})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    @bp.route('/api/inventory/items', methods=['POST'])
    def add_inventory_item():
        """Add new inventory item"""
        try:
            data = request.json
            item_id = f"U{random.randint(100, 999):03d}"
            
            conn = get_db()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO inventory_items (
                    item_id, item_name, brand, category, hsn_number, 
                    gst_percent, unit, description, created_by
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                item_id, data.get('itemName'), data.get('brand'),
                data.get('category'), data.get('hsnNumber'), data.get('gstPercent', 0),
                data.get('unit'), data.get('description'),
                session.get('user_id', 'system')
            ))
            
            conn.commit()
            conn.close()
            
            return jsonify({'success': True, 'message': 'Item added successfully', 'itemId': item_id})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    @bp.route('/api/inventory/items/<int:item_id>', methods=['DELETE'])
    def delete_inventory_item(item_id):
        """Delete inventory item"""
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('DELETE FROM inventory_items WHERE id = ?', (item_id,))
            conn.commit()
            conn.close()
            return jsonify({'success': True, 'message': 'Item deleted successfully'})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    # ==================== BRANCH REPORTS ====================
    @bp.route('/api/inventory/branch-report', methods=['GET'])
    def get_branch_inventory_report():
        """Get branch inventory report data"""
        try:
            from_date = request.args.get('from_date')
            to_date = request.args.get('to_date')
            
            conn = get_db()
            cursor = conn.cursor()
            
            query = '''
                SELECT item_id, item_name, brand, category, hsn_number, 
                       unit, status, created_at, 0 as quantity
                FROM inventory_items WHERE 1=1
            '''
            params = []
            
            if from_date:
                query += ' AND DATE(created_at) >= ?'
                params.append(from_date)
            if to_date:
                query += ' AND DATE(created_at) <= ?'
                params.append(to_date)
                
            query += ' ORDER BY created_at DESC'
            
            cursor.execute(query, params)
            items = [dict(row) for row in cursor.fetchall()]
            conn.close()
            
            return jsonify({'success': True, 'items': items, 'total': len(items)})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    # ==================== BRANCH ISSUE ====================
    @bp.route('/api/inventory/branch-issue', methods=['POST'])
    def save_branch_resource_issue():
        """Save branch resource issue"""
        try:
            data = request.json
            branch = data.get('branch')
            lr_number = data.get('lr_number', '')
            items = data.get('items', [])
            
            if not branch or not items:
                return jsonify({'success': False, 'message': 'Branch and items are required'}), 400
            
            transaction_id = f"BRI{random.randint(1000, 9999)}"
            total_amount = sum(item['total_amount'] for item in items)
            
            conn = get_db()
            cursor = conn.cursor()
            
            # Create tables if not exist
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS branch_resource_issue (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    transaction_id TEXT UNIQUE NOT NULL,
                    branch TEXT NOT NULL,
                    lr_number TEXT,
                    total_amount REAL DEFAULT 0,
                    created_by TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS branch_resource_issue_items (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    transaction_id TEXT NOT NULL,
                    item_id TEXT NOT NULL,
                    item_name TEXT,
                    quantity REAL NOT NULL,
                    price REAL NOT NULL,
                    total_amount REAL NOT NULL
                )
            ''')
            
            cursor.execute('''
                INSERT INTO branch_resource_issue (
                    transaction_id, branch, lr_number, total_amount, created_by
                ) VALUES (?, ?, ?, ?, ?)
            ''', (transaction_id, branch, lr_number, total_amount, session.get('user_id', 'system')))
            
            for item in items:
                cursor.execute('''
                    INSERT INTO branch_resource_issue_items (
                        transaction_id, item_id, item_name, quantity, price, total_amount
                    ) VALUES (?, ?, ?, ?, ?, ?)
                ''', (transaction_id, item['item_id'], item['item_name'],
                      item['quantity'], item['price'], item['total_amount']))
            
            conn.commit()
            conn.close()
            
            return jsonify({'success': True, 'message': 'Branch resource issue saved successfully', 'transaction_id': transaction_id})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    @bp.route('/api/inventory/branch-issue', methods=['GET'])
    def get_branch_issues():
        """Get branch issues by branch"""
        try:
            branch = request.args.get('branch')
            conn = get_db()
            cursor = conn.cursor()
            
            query = 'SELECT * FROM branch_resource_issue WHERE 1=1'
            params = []
            
            if branch:
                query += ' AND branch = ?'
                params.append(branch)
                
            query += ' ORDER BY created_at DESC'
            cursor.execute(query, params)
            issues = [dict(row) for row in cursor.fetchall()]
            conn.close()
            
            return jsonify({'success': True, 'issues': issues})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    @bp.route('/api/inventory/branch-issue/<transaction_id>', methods=['GET'])
    def get_branch_issue_details(transaction_id):
        """Get branch issue details with items"""
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM branch_resource_issue_items WHERE transaction_id = ?', (transaction_id,))
            items = [dict(row) for row in cursor.fetchall()]
            conn.close()
            return jsonify({'success': True, 'items': items})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    # ==================== BRANCH RETURN ====================
    @bp.route('/api/inventory/branch-return', methods=['POST'])
    def save_branch_resource_return():
        """Save branch resource return"""
        try:
            data = request.json
            branch = data.get('branch')
            issue_transaction_id = data.get('issue_transaction_id')
            items = data.get('items', [])
            
            if not branch or not issue_transaction_id or not items:
                return jsonify({'success': False, 'message': 'Branch, issue transaction ID, and items are required'}), 400
            
            return_transaction_id = f"BRR{random.randint(1000, 9999)}"
            total_amount = sum(item['total_amount'] for item in items)
            
            conn = get_db()
            cursor = conn.cursor()
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS branch_resource_return (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    return_transaction_id TEXT UNIQUE NOT NULL,
                    issue_transaction_id TEXT NOT NULL,
                    branch TEXT NOT NULL,
                    total_amount REAL DEFAULT 0,
                    created_by TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS branch_resource_return_items (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    return_transaction_id TEXT NOT NULL,
                    item_id TEXT NOT NULL,
                    item_name TEXT,
                    issued_quantity REAL NOT NULL,
                    return_quantity REAL NOT NULL,
                    price REAL NOT NULL,
                    total_amount REAL NOT NULL
                )
            ''')
            
            cursor.execute('''
                INSERT INTO branch_resource_return (
                    return_transaction_id, issue_transaction_id, branch, total_amount, created_by
                ) VALUES (?, ?, ?, ?, ?)
            ''', (return_transaction_id, issue_transaction_id, branch, total_amount, session.get('user_id', 'system')))
            
            for item in items:
                cursor.execute('''
                    INSERT INTO branch_resource_return_items (
                        return_transaction_id, item_id, item_name, issued_quantity, 
                        return_quantity, price, total_amount
                    ) VALUES (?, ?, ?, ?, ?, ?, ?)
                ''', (return_transaction_id, item['item_id'], item['item_name'],
                      item['issued_quantity'], item['return_quantity'],
                      item['price'], item['total_amount']))
            
            conn.commit()
            conn.close()
            
            return jsonify({'success': True, 'message': 'Branch resource return saved successfully', 'return_transaction_id': return_transaction_id})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    # ==================== EMPLOYEE INVENTORY ====================
    @bp.route('/api/inventory/emp-report', methods=['GET'])
    def get_emp_inventory_report():
        """Get employee inventory report"""
        try:
            branch = request.args.get('branch')
            from_date = request.args.get('from_date')
            to_date = request.args.get('to_date')
            
            if not all([branch, from_date, to_date]):
                return jsonify({'success': False, 'message': 'Branch and date range are required'}), 400
            
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('''
                SELECT * FROM employee_inventory
                WHERE branch = ? AND DATE(issue_date) BETWEEN DATE(?) AND DATE(?)
                ORDER BY issue_date DESC
            ''', (branch, from_date, to_date))
            
            reports = [dict(row) for row in cursor.fetchall()]
            conn.close()
            
            return jsonify({'success': True, 'data': reports})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    @bp.route('/api/inventory/emp-report', methods=['POST'])
    def save_emp_inventory_report():
        """Save employee inventory allocation"""
        try:
            data = request.json
            branch = data.get('branch')
            employee_id = data.get('employee_id')
            issue_date = data.get('issue_date')
            items = data.get('items', [])
            
            if not all([branch, employee_id, issue_date, items]):
                return jsonify({'success': False, 'message': 'All fields are required'}), 400
            
            conn = get_db()
            cursor = conn.cursor()
            
            cursor.execute('SELECT COUNT(*) as count FROM employee_inventory')
            count = cursor.fetchone()['count']
            transaction_id = f'EI{str(count + 1).zfill(4)}'
            
            total_amount = sum(float(item['total_amount']) for item in items)
            
            cursor.execute('''
                INSERT INTO employee_inventory 
                (transaction_id, employee_id, branch, issue_date, total_amount, status)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (transaction_id, employee_id, branch, issue_date, total_amount, 'Issued'))
            
            for item in items:
                cursor.execute('''
                    INSERT INTO employee_inventory_items
                    (transaction_id, item_id, item_name, quantity, price, total_amount)
                    VALUES (?, ?, ?, ?, ?, ?)
                ''', (transaction_id, item['item_id'], item['item_name'],
                      item['quantity'], item['price'], item['total_amount']))
            
            conn.commit()
            conn.close()
            
            return jsonify({'success': True, 'message': 'Employee inventory allocation saved successfully', 'transaction_id': transaction_id})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    # ==================== INFLOW ====================
    @bp.route('/api/inventory/inflow', methods=['POST'])
    def save_inflow():
        """Save inventory inflow/GRN"""
        try:
            data = request.json
            po_no = data.get('po_no')
            manual_inflow_id = data.get('manual_inflow_id')
            inflow_date = data.get('inflow_date')
            items = data.get('items', [])
            remarks = data.get('remarks', '')
            
            if not inflow_date or not items:
                return jsonify({'success': False, 'message': 'Inflow date and items are required'}), 400
            
            conn = get_db()
            cursor = conn.cursor()
            
            cursor.execute('SELECT COUNT(*) as count FROM inventory_inflow')
            count = cursor.fetchone()['count']
            inflow_id = f'GRN{str(count + 1).zfill(4)}'
            
            total_quantity = sum(int(item['quantity']) for item in items)
            total_amount = sum(float(item['total_amount']) for item in items)
            
            cursor.execute('''
                INSERT INTO inventory_inflow 
                (inflow_id, manual_inflow_id, po_no, inflow_date, received_quantity, total_amount, status, remarks, created_by)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (inflow_id, manual_inflow_id, po_no, inflow_date, total_quantity, total_amount, 'Received', remarks, session.get('user_id', '')))
            
            for item in items:
                cursor.execute('''
                    INSERT INTO inflow_items
                    (inflow_id, item_id, item_name, quantity, price, total_amount)
                    VALUES (?, ?, ?, ?, ?, ?)
                ''', (inflow_id, item['item_id'], item['item_name'],
                      item['quantity'], item['price'], item['total_amount']))
            
            if po_no:
                cursor.execute('UPDATE purchase_orders SET status = ? WHERE po_no = ?', ('Received', po_no))
            
            conn.commit()
            conn.close()
            
            return jsonify({'success': True, 'message': 'Inflow saved successfully', 'inflow_id': inflow_id})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    # ==================== VENDORS ====================
    @bp.route('/api/vendors', methods=['GET'])
    def get_vendors():
        """Get all vendors"""
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM vendors WHERE status = ? ORDER BY vendor_name', ('Active',))
            vendors = [dict(row) for row in cursor.fetchall()]
            conn.close()
            return jsonify({'success': True, 'data': vendors})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    @bp.route('/api/vendors', methods=['POST'])
    def create_vendor():
        """Create new vendor"""
        try:
            data = request.json
            vendor_id = f"V{random.randint(1000, 9999)}"
            
            conn = get_db()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO vendors (
                    vendor_id, vendor_name, contact_person, phone, email, address, gstin, created_by
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (vendor_id, data.get('vendorName'), data.get('contactPerson'),
                  data.get('phone'), data.get('email'), data.get('address'),
                  data.get('gstin'), session.get('user_id', 'system')))
            
            conn.commit()
            conn.close()
            
            return jsonify({'success': True, 'message': 'Vendor created successfully', 'vendorId': vendor_id})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500


    # ==================== PURCHASE ORDERS ====================
    @bp.route('/api/purchase-orders', methods=['GET'])
    def get_purchase_orders():
        """Get all purchase orders"""
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('''
                SELECT po_no, vendor_name, po_date, total_amount, status
                FROM purchase_orders
                WHERE status != 'Cancelled'
                ORDER BY created_at DESC
            ''')
            pos = [dict(row) for row in cursor.fetchall()]
            conn.close()
            return jsonify({'success': True, 'data': pos})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    @bp.route('/api/purchase-orders/<po_no>', methods=['GET'])
    def get_purchase_order_details(po_no):
        """Get purchase order details with items"""
        try:
            conn = get_db()
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM purchase_orders WHERE po_no = ?', (po_no,))
            po_row = cursor.fetchone()
            
            if not po_row:
                return jsonify({'success': False, 'message': 'PO not found'}), 404
            
            cursor.execute('SELECT * FROM po_items WHERE po_no = ?', (po_no,))
            items = [dict(row) for row in cursor.fetchall()]
            conn.close()
            
            return jsonify({
                'success': True,
                'po': dict(po_row),
                'items': items
            })
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    @bp.route('/api/purchase-orders', methods=['POST'])
    def create_purchase_order():
        """Create new purchase order"""
        try:
            data = request.json
            po_no = f"PO{random.randint(10000, 99999)}"
            
            conn = get_db()
            cursor = conn.cursor()
            
            items = data.get('items', [])
            total_amount = sum(float(item['total_amount']) for item in items)
            
            cursor.execute('''
                INSERT INTO purchase_orders (
                    po_no, vendor_id, vendor_name, po_date, delivery_date,
                    total_amount, status, remarks, created_by
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                po_no, data.get('vendorId'), data.get('vendorName'),
                data.get('poDate'), data.get('deliveryDate'), total_amount,
                'Pending', data.get('remarks', ''), session.get('user_id', 'system')
            ))
            
            for item in items:
                cursor.execute('''
                    INSERT INTO po_items (
                        po_no, item_id, item_name, quantity, price, total_amount
                    ) VALUES (?, ?, ?, ?, ?, ?)
                ''', (
                    po_no, item['item_id'], item['item_name'],
                    item['quantity'], item['price'], item['total_amount']
                ))
            
            conn.commit()
            conn.close()
            return jsonify({'success': True, 'message': 'PO created successfully', 'poNo': po_no})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500

    @bp.route('/api/purchase-orders/<po_no>', methods=['PUT'])
    def update_purchase_order(po_no):
        """Update purchase order"""
        try:
            data = request.json
            conn = get_db()
            cursor = conn.cursor()
            
            cursor.execute('SELECT id FROM purchase_orders WHERE po_no = ?', (po_no,))
            if not cursor.fetchone():
                return jsonify({'success': False, 'message': 'PO not found'}), 404
            
            items = data.get('items', [])
            total_amount = sum(float(item['total_amount']) for item in items) if items else 0
            
            cursor.execute('''
                UPDATE purchase_orders 
                SET vendor_id = ?, vendor_name = ?, po_date = ?, delivery_date = ?, 
                    total_amount = ?, remarks = ?
                WHERE po_no = ?
            ''', (
                data.get('vendorId'), data.get('vendorName'), data.get('poDate'),
                data.get('deliveryDate'), total_amount, data.get('remarks'), po_no
            ))
            
            cursor.execute('DELETE FROM po_items WHERE po_no = ?', (po_no,))
            
            for item in items:
                cursor.execute('''
                    INSERT INTO po_items (
                        po_no, item_id, item_name, quantity, price, total_amount
                    ) VALUES (?, ?, ?, ?, ?, ?)
                ''', (
                    po_no, item['item_id'], item['item_name'],
                    item['quantity'], item['price'], item['total_amount']
                ))
            
            conn.commit()
            conn.close()
            return jsonify({'success': True, 'message': 'PO updated successfully'})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500
