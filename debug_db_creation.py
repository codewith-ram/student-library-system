#!/usr/bin/env python3
import os
import sys
from app import app, db

print("=" * 60)
print("DATABASE CREATION DEBUG")
print("=" * 60)

# Get current working directory
cwd = os.getcwd()
print(f"Current working directory: {cwd}")

# Check database URI
db_uri = app.config['SQLALCHEMY_DATABASE_URI']
print(f"Database URI: {db_uri}")

# Extract database path
if db_uri.startswith('sqlite:///'):
    db_path = db_uri[10:]  # Remove 'sqlite:///' prefix
    print(f"Database path: {db_path}")
    print(f"Absolute database path: {os.path.abspath(db_path)}")

    # Check if parent directory exists
    parent_dir = os.path.dirname(os.path.abspath(db_path))
    print(f"Parent directory exists: {os.path.exists(parent_dir)}")

    if os.path.exists(parent_dir):
        print(f"Parent directory contents: {os.listdir(parent_dir)}")
else:
    print("❌ Database URI is not a SQLite path")
    sys.exit(1)

print("\nCreating database with explicit path handling...")

try:
    with app.app_context():
        # Force database creation
        db.create_all()

        # Check if file was created
        if os.path.exists(db_path):
            file_size = os.path.getsize(db_path)
            print(f"✅ Database created successfully!")
            print(f"   Path: {os.path.abspath(db_path)}")
            print(f"   Size: {file_size} bytes")

            # Verify the database can be opened
            import sqlite3
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()

            # Check tables
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
            tables = cursor.fetchall()
            print(f"   Tables created: {len(tables)}")

            for table in tables:
                print(f"     - {table[0]}")

                # Check Transaction table specifically
                if table[0] == 'transaction':
                    cursor.execute('PRAGMA table_info(transaction)')
                    columns = cursor.fetchall()
                    print("       Columns:")
                    for col in columns:
                        col_name = col[1]
                        if col_name == 'student_id':
                            print(f"         ✅ {col_name}")
                        elif col_name == 'member_id':
                            print(f"         ⚠️  {col_name} (old schema)")
                        else:
                            print(f"         - {col_name}")

            conn.close()

        else:
            print(f"❌ Database file was not created at: {os.path.abspath(db_path)}")

            # List files in current directory
            print(f"Files in current directory: {os.listdir('.')}")

except Exception as e:
    print(f"❌ Error during database creation: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
print("TROUBLESHOOTING COMPLETE")
print("=" * 60)
