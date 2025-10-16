#!/usr/bin/env python3
import os
import sqlite3
from app import app, db

print("=" * 60)
print("DATABASE SCHEMA INSPECTION")
print("=" * 60)

# Check if database exists
db_exists = os.path.exists('library.db')
print(f"Database file exists: {db_exists}")

if db_exists:
    print(f"Database file size: {os.path.getsize('library.db')} bytes")

    # Connect and inspect schema
    try:
        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()

        # Get all tables
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        print(f"\nTables in database ({len(tables)}):")
        for table in tables:
            print(f"  - {table[0]}")

        print("\n" + "=" * 60)
        print("DETAILED TABLE SCHEMAS")
        print("=" * 60)

        # Check each table schema
        for table_name, in tables:
            print(f"\n📋 {table_name.upper()} TABLE:")
            cursor.execute(f'PRAGMA table_info({table_name})')
            columns = cursor.fetchall()

            if not columns:
                print("  ❌ No columns found!")
            else:
                print("  Columns:")
                for col in columns:
                    col_id, col_name, col_type, col_not_null, col_default, col_pk = col
                    nullable = "NOT NULL" if col_not_null else "NULL"
                    primary = " (PRIMARY KEY)" if col_pk else ""
                    print(f"    - {col_name} ({col_type}) {nullable}{primary}")

                    if col_name == 'student_id' and table_name == 'transaction':
                        print("      ✅ student_id column exists!")
                    elif col_name == 'member_id' and table_name == 'transaction':
                        print("      ⚠️  Found member_id instead of student_id!")

        # Check foreign key constraints
        print("\n" + "=" * 60)
        print("FOREIGN KEY CONSTRAINTS")
        print("=" * 60)

        cursor.execute("SELECT sql FROM sqlite_master WHERE type='table' AND sql LIKE '%FOREIGN%';")
        fk_tables = cursor.fetchall()

        if fk_tables:
            for table_sql, in fk_tables:
                print(f"  {table_sql}")
        else:
            print("  No foreign key constraints found")

        conn.close()

        # Check model expectations
        print("\n" + "=" * 60)
        print("MODEL EXPECTATIONS")
        print("=" * 60)

        with app.app_context():
            # Check Transaction model columns
            from models import Transaction, Student
            trans_columns = [col.name for col in Transaction.__table__.columns]
            print(f"Transaction model expects columns: {trans_columns}")

            # Check if student_id is expected
            if 'student_id' in trans_columns:
                print("  ✅ Transaction model expects student_id")
            else:
                print("  ❌ Transaction model does NOT expect student_id")

            # Check Student model relationships
            try:
                student_relations = [rel.key for rel in Student.__mapper__.relationships.keys()]
                print(f"Student model relationships: {student_relations}")
            except:
                print("  Could not inspect Student relationships")

    except Exception as e:
        print(f"❌ Error inspecting database: {e}")
        print("This might indicate a corrupted database file")

else:
    print("❌ Database file does not exist!")
    print("Creating new database...")

    with app.app_context():
        db.create_all()
        print("✅ Database created successfully!")

        # Verify creation
        if os.path.exists('library.db'):
            print(f"✅ Database file created: {os.path.getsize('library.db')} bytes")
        else:
            print("❌ Database file still doesn't exist after creation!")

print("\n" + "=" * 60)
print("RECOMMENDATIONS")
print("=" * 60)

if db_exists:
    # Check for the specific issue
    try:
        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()
        cursor.execute('PRAGMA table_info(transaction)')
        columns = cursor.fetchall()

        has_student_id = any(col[1] == 'student_id' for col in columns)
        has_member_id = any(col[1] == 'member_id' for col in columns)

        if has_student_id:
            print("✅ Database has correct student_id column")
        elif has_member_id:
            print("⚠️  Database has old member_id column - needs migration")
        else:
            print("❌ Database missing both student_id and member_id columns")

        conn.close()
    except:
        print("❌ Could not inspect transaction table")

print("\nNext steps:")
print("1. If database has member_id, run migration or recreate database")
print("2. If database is missing columns, recreate database")
print("3. Restart the Flask application")
print("=" * 60)
