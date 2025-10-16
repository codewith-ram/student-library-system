#!/usr/bin/env python3
"""
Dummy Data Creation Script for Library Management System
Creates sample students, books, and admin users for testing
"""

import os
import sys
from datetime import datetime, timedelta
from app import app, db
from models import Student, Admin, Book, Stock, Settings

def create_dummy_data():
    """Create comprehensive dummy data for the library system"""

    print("=" * 60)
    print("CREATING DUMMY DATA FOR LIBRARY MANAGEMENT SYSTEM")
    print("=" * 60)

    with app.app_context():
        # Clear existing data (optional - comment out if you want to keep existing data)
        print("Clearing existing data...")
        try:
            db.drop_all()
            db.create_all()
            print("✅ Database reset and recreated")
        except:
            print("ℹ️  Could not reset database, continuing with existing data")

        # Create default settings
        print("Creating system settings...")
        Settings.set_setting('fine_rate_per_day', 2, 'Daily fine rate in rupees for overdue books')
        print("✅ Default fine rate set to ₹2 per day")

        # Create admin user
        print("Creating admin user...")
        admin = Admin.query.filter_by(username='admin').first()
        if not admin:
            admin = Admin(username='admin', name='Administrator', email='admin@library.com')
            admin.set_password('admin123')
            db.session.add(admin)
            print("✅ Admin user created: admin/admin123")
        else:
            print("ℹ️  Admin user already exists")

        # Create the specific student requested
        print("Creating requested student...")
        student = Student.query.filter_by(register_number='713521AS021').first()
        if not student:
            student = Student(
                register_number='713521AS021',
                name='RAMANUJA GANESH K',
                email='ramanujan.aero@student.edu',
                phone='9876543210',
                address='Aerospace Engineering Department, College Campus, City-123456',
                password_hash=None  # Will be set below
            )
            student.set_password('student123')
            db.session.add(student)
            print("✅ Student created: RAMANUJA GANESH K (713521AS021)")
        else:
            print("ℹ️  Student already exists")

        # Create additional dummy students
        print("Creating additional dummy students...")
        dummy_students = [
            {
                'register_number': '713521CS101',
                'name': 'Arjun Kumar',
                'email': 'arjun.cs@student.edu',
                'phone': '9876543211',
                'address': 'Computer Science Department',
                'password': 'student123'
            },
            {
                'register_number': '713521ME205',
                'name': 'Priya Sharma',
                'email': 'priya.me@student.edu',
                'phone': '9876543212',
                'address': 'Mechanical Engineering Department',
                'password': 'student123'
            },
            {
                'register_number': '713521EE308',
                'name': 'Rohit Singh',
                'email': 'rohit.ee@student.edu',
                'phone': '9876543213',
                'address': 'Electrical Engineering Department',
                'password': 'student123'
            }
        ]

        for student_data in dummy_students:
            student = Student.query.filter_by(register_number=student_data['register_number']).first()
            if not student:
                student = Student(
                    register_number=student_data['register_number'],
                    name=student_data['name'],
                    email=student_data['email'],
                    phone=student_data['phone'],
                    address=student_data['address']
                )
                student.set_password(student_data['password'])
                db.session.add(student)

        print(f"✅ Created {len(dummy_students)} additional students")

        # Create dummy books
        print("Creating dummy books...")
        dummy_books = [
            {
                'title': 'Introduction to Aerospace Engineering',
                'author': 'John D. Anderson',
                'isbn': '978-0073380247',
                'publisher': 'McGraw-Hill Education',
                'page': 832,
                'stock': 5
            },
            {
                'title': 'Fundamentals of Aerodynamics',
                'author': 'John D. Anderson',
                'isbn': '978-1259129919',
                'publisher': 'McGraw-Hill Education',
                'page': 1152,
                'stock': 3
            },
            {
                'title': 'Aircraft Structures for Engineering Students',
                'author': 'T.H.G. Megson',
                'isbn': '978-0080969053',
                'publisher': 'Butterworth-Heinemann',
                'page': 864,
                'stock': 4
            },
            {
                'title': 'Python Programming for Beginners',
                'author': 'John Doe',
                'isbn': '978-0123456789',
                'publisher': 'Tech Publications',
                'page': 350,
                'stock': 8
            },
            {
                'title': 'Machine Learning Basics',
                'author': 'Jane Smith',
                'isbn': '978-0987654321',
                'publisher': 'AI Publications',
                'page': 450,
                'stock': 6
            },
            {
                'title': 'Thermodynamics: An Engineering Approach',
                'author': 'Yunus A. Cengel',
                'isbn': '978-0073398174',
                'publisher': 'McGraw-Hill Education',
                'page': 1024,
                'stock': 4
            }
        ]

        books_created = 0
        for book_data in dummy_books:
            book = Book.query.filter_by(isbn=book_data['isbn']).first()
            if not book:
                book = Book(
                    title=book_data['title'],
                    author=book_data['author'],
                    isbn=book_data['isbn'],
                    publisher=book_data['publisher'],
                    page=book_data['page']
                )
                db.session.add(book)
                db.session.flush()  # Get the book ID

                # Create stock entry
                stock = Stock(
                    book_id=book.id,
                    total_quantity=book_data['stock'],
                    available_quantity=book_data['stock']
                )
                db.session.add(stock)
                books_created += 1

        print(f"✅ Created {books_created} books with stock entries")

        # Commit all changes
        db.session.commit()
        print("✅ All dummy data committed to database")

        # Display summary
        print("\n" + "=" * 60)
        print("DUMMY DATA CREATION SUMMARY")
        print("=" * 60)

        total_students = Student.query.count()
        total_books = Book.query.count()
        total_stock = Stock.query.count()

        print(f"📊 Total Students: {total_students}")
        print(f"📚 Total Books: {total_books}")
        print(f"📦 Total Stock Entries: {total_stock}")

        print("\n🔑 Login Credentials:")
        print("   Admin: admin / admin123")
        print("   Main Student: 713521AS021 / student123")
        print("   Other Students: [register_number] / student123")

        print("\n📋 Sample Student Details:")
        main_student = Student.query.filter_by(register_number='713521AS021').first()
        if main_student:
            print(f"   Register Number: {main_student.register_number}")
            print(f"   Name: {main_student.name}")
            print(f"   Department: AEROSPACE ENGINEERING")
            print(f"   Email: {main_student.email}")
            print(f"   Phone: {main_student.phone}")

        print("\n✅ Dummy data creation completed successfully!")
        print("=" * 60)

if __name__ == "__main__":
    create_dummy_data()
