#!/usr/bin/env python3
import os
import sys
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

# Create a minimal Flask app for database creation
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///library.db'
app.config['SECRET_KEY'] = 'test-key-for-db-creation'

db = SQLAlchemy(app)

print("=" * 60)
print("DIRECT DATABASE CREATION")
print("=" * 60)

# Define models directly in this script to avoid import issues
class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    author = db.Column(db.String(200))
    isbn = db.Column(db.String(20))
    publisher = db.Column(db.String(100))
    page = db.Column(db.Integer, default=0)
    stocks = db.relationship('Stock', back_populates='book', cascade='all, delete-orphan')

class Student(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    register_number = db.Column(db.String(50), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100))
    phone = db.Column(db.String(15))
    address = db.Column(db.String(200))
    password_hash = db.Column(db.String(128))

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Admin(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100))
    password_hash = db.Column(db.String(128))

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Transaction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'), nullable=False)
    book_id = db.Column(db.Integer, db.ForeignKey('book.id'), nullable=False)
    issue_date = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    return_date = db.Column(db.DateTime)
    due_date = db.Column(db.DateTime, nullable=False)
    rent_fee = db.Column(db.Float, default=0.0)
    fine_amount = db.Column(db.Float, default=0.0)

    # Relationship with Student
    student = db.relationship('Student', backref='transactions')

class Stock(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    book_id = db.Column(db.Integer, db.ForeignKey('book.id'), nullable=False)
    total_quantity = db.Column(db.Integer, default=0)
    available_quantity = db.Column(db.Integer, default=0)
    borrowed_quantity = db.Column(db.Integer, default=0)
    total_borrowed = db.Column(db.Integer, default=0)
    book = db.relationship('Book', back_populates='stocks')

class Member(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100))
    phone = db.Column(db.String(15))
    address = db.Column(db.String(200))

class Charges(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    rentfee = db.Column(db.Integer)

class Settings(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    setting_key = db.Column(db.String(50), unique=True, nullable=False)
    setting_value = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(200))

    @staticmethod
    def get_setting(key, default=None):
        setting = Settings.query.filter_by(setting_key=key).first()
        return setting.setting_value if setting else default

    @staticmethod
    def set_setting(key, value, description=""):
        setting = Settings.query.filter_by(setting_key=key).first()
        if setting:
            setting.setting_value = str(value)
            setting.description = description
        else:
            setting = Settings(setting_key=key, setting_value=str(value), description=description)
            db.session.add(setting)
        db.session.commit()
        return setting

print("Models defined successfully")

# Remove existing database if it exists
db_path = 'library.db'
if os.path.exists(db_path):
    os.remove(db_path)
    print(f"Removed existing database: {db_path}")

print("Creating database tables...")
with app.app_context():
    db.create_all()
    print("✅ Database tables created successfully!")

    # Verify the database was created
    if os.path.exists(db_path):
        file_size = os.path.getsize(db_path)
        print(f"✅ Database file created: {db_path}")
        print(f"   Size: {file_size} bytes")

        # Verify schema
        import sqlite3
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Check Transaction table
        cursor.execute('PRAGMA table_info(transaction)')
        columns = cursor.fetchall()

        print("Transaction table columns:")
        for col in columns:
            col_name = col[1]
            if col_name == 'student_id':
                print(f"  ✅ {col_name} (correct)")
            elif col_name == 'member_id':
                print(f"  ⚠️  {col_name} (old schema)")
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
        print("❌ Database file was not created!")

print("\n" + "=" * 60)
print("DATABASE CREATION COMPLETE")
print("=" * 60)
