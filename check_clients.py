import sqlite3

conn = sqlite3.connect('users.db')
conn.row_factory = sqlite3.Row
cursor = conn.cursor()

# Check if clients table exists
cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='clients'")
table_exists = cursor.fetchone()
print(f"Clients table exists: {table_exists is not None}")

if table_exists:
    # Get all clients
    cursor.execute('SELECT * FROM clients')
    clients = cursor.fetchall()
    print(f"\nTotal clients: {len(clients)}")
    
    if clients:
        print("\nClients data:")
        for client in clients:
            print(f"ID: {client['id']}, Client ID: {client['client_id']}, Name: {client['client_name']}, Short Name: {client['short_name']}")
    else:
        print("No clients found in database")
    
    # Show table schema
    cursor.execute("PRAGMA table_info(clients)")
    columns = cursor.fetchall()
    print("\nTable schema:")
    for col in columns:
        print(f"  {col['name']} ({col['type']})")

conn.close()
