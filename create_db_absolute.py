#!/usr/bin/env python3
import os
import sqlite3
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

print("=" * 60)
print("DATABASE CREATION WITH ABSOLUTE PATH")
print("=" * 60)

# Use absolute path for database
current_dir = os.getcwd()
db_path = os.path.join(current_dir, 'library.db')
abs_db_path = os.path.abspath(db_path)

print(f"Current directory: {current_dir}")
print(f"Database path: {db_path}")
print(f"Absolute database path: {abs_db_path}")

# Create Flask app with absolute path
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{abs_db_path}'
app.config['SECRET_KEY'] = 'test-key'

db = SQLAlchemy(app)

# Define models
class Book(db.Model):
    __tablename__ = 'book'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    author = db.Column(db.String(200))
    isbn = db.Column(db.String(20))
    publisher = db.Column(db.String(100))
    page = db.Column(db.Integer, default=0)

class Student(db.Model):
    __tablename__ = 'student'
    id = db.Column(db.Integer, primary_key=True)
    register_number = db.Column(db.String(50), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100))
    phone = db.Column(db.String(15))
    address = db.Column(db.String(200))
    password_hash = db.Column(db.String(128))

class Transaction(db.Model):
    __tablename__ = 'transaction'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'), nullable=False)
    book_id = db.Column(db.Integer, db.ForeignKey('book.id'), nullable=False)
    issue_date = db.Column(db.DateTime, nullable=False)
    return_date = db.Column(db.DateTime)
    due_date = db.Column(db.DateTime, nullable=False)
    rent_fee = db.Column(db.Float, default=0.0)
    fine_amount = db.Column(db.Float, default=0.0)

print("Creating database with absolute path...")

with app.app_context():
    db.create_all()
    print("✅ Database tables created!")

# Check if file exists
if os.path.exists(abs_db_path):
    file_size = os.path.getsize(abs_db_path)
    print(f"✅ Database file created successfully!")
    print(f"   Path: {abs_db_path}")
    print(f"   Size: {file_size} bytes")

    # Verify schema
    conn = sqlite3.connect(abs_db_path)
    cursor = conn.cursor()

    # Check Transaction table
    cursor.execute('PRAGMA table_info("transaction")')
    columns = cursor.fetchall()

    print("Transaction table columns:")
    for col in columns:
        col_name = col[1]
        if col_name == 'student_id':
            print(f"  ✅ {col_name}")
        else:
            print(f"  - {col_name}")

    # Check if student_id exists
    has_student_id = any(col[1] == 'student_id' for col in columns)
    if has_student_id:
        print("✅ Database has correct student_id column!")
    else:
        print("❌ Database is missing student_id column!")

    conn.close()

else:
    print(f"❌ Database file was not created at: {abs_db_path}")

print("\n" + "=" * 60)
print("DATABASE CREATION COMPLETE")
print("=" * 60)
