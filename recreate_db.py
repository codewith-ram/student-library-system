#!/usr/bin/env python3
import os
from app import app, db

# Remove existing database if it exists
db_path = 'library.db'
if os.path.exists(db_path):
    os.remove(db_path)
    print(f"Removed existing database: {db_path}")

# Create new database with correct schema
with app.app_context():
    db.create_all()
    print("Database tables created successfully!")

    # Verify the schema
    from models import Transaction
    columns = [col.name for col in Transaction.__table__.columns]
    print(f"Transaction table columns: {columns}")

    # Check if student_id exists
    if 'student_id' in columns:
        print("✅ student_id column exists in Transaction table")
    else:
        print("❌ student_id column missing in Transaction table")

print(f"Database file exists: {os.path.exists(db_path)}")
if os.path.exists(db_path):
    print(f"Database file size: {os.path.getsize(db_path)} bytes")
