#!/usr/bin/env python3
import os
import sqlite3
from app import app, db

print("Current working directory:", os.getcwd())

# Check if database exists
db_exists = os.path.exists('library.db')
print(f"Database file exists: {db_exists}")

if db_exists:
    print("Database file size:", os.path.getsize('library.db'), "bytes")

    # Connect and inspect schema
    try:
        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()

        # Get all tables
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        print("Tables in database:", [table[0] for table in tables])

        # Check Transaction table schema
        if any(table[0] == 'transaction' for table in tables):
            cursor.execute('PRAGMA table_info(transaction)')
            columns = cursor.fetchall()
            print("Transaction table columns:")
            for col in columns:
                print(f"  {col[1]} ({col[2]}) - {'NULL' if col[3] else 'NOT NULL'}")

        conn.close()
    except Exception as e:
        print(f"Error inspecting database: {e}")

else:
    print("Database file does not exist - creating new database...")
    with app.app_context():
        db.create_all()
        print("Database created successfully!")

    # Verify creation
    if os.path.exists('library.db'):
        print(f"Database created successfully! Size: {os.path.getsize('library.db')} bytes")
