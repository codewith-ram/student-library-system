#!/usr/bin/env python3
"""
Enhanced Dummy Data Creation Script
Adds aerospace books and transaction history for Ramanuja Ganesh
"""

import os
import sys
from datetime import datetime, timedelta
from app import app, db
from models import Student, Book, Stock, Transaction

def add_aerospace_books_and_transactions():
    """Add aerospace books and transaction history for Ramanuja Ganesh"""

    print("=" * 70)
    print("ENHANCING LIBRARY WITH AEROSPACE BOOKS & TRANSACTION HISTORY")
    print("=" * 70)

    with app.app_context():
        # Find Ramanuja Ganesh
        ramanuja = Student.query.filter_by(register_number='713521AS021').first()
        if not ramanuja:
            print("❌ Ramanuja Ganesh not found in database")
            return

        print(f"✅ Found student: {ramanujan.name} ({ramanujan.register_number})")

        # Add aerospace-specific books
        print("Adding aerospace engineering books...")
        aerospace_books = [
            {
                'title': 'Orbital Mechanics for Engineering Students',
                'author': 'Howard D. Curtis',
                'isbn': '978-0123747785',
                'publisher': 'Butterworth-Heinemann',
                'page': 744,
                'stock': 3
            },
            {
                'title': 'Rocket Propulsion Elements',
                'author': 'George P. Sutton and Oscar Biblarz',
                'isbn': '978-0470080245',
                'publisher': 'Wiley',
                'page': 784,
                'stock': 2
            },
            {
                'title': 'Gas Turbine Theory',
                'author': 'H.I.H. Saravanamuttoo',
                'isbn': '978-0132224376',
                'publisher': 'Prentice Hall',
                'page': 608,
                'stock': 3
            },
            {
                'title': 'Aircraft Design: A Conceptual Approach',
                'author': 'Daniel P. Raymer',
                'isbn': '978-1600869112',
                'publisher': 'AIAA',
                'page': 1040,
                'stock': 2
            },
            {
                'title': 'Introduction to Flight',
                'author': 'John D. Anderson',
                'isbn': '978-0078027673',
                'publisher': 'McGraw-Hill Education',
                'page': 928,
                'stock': 4
            }
        ]

        books_added = 0
        for book_data in aerospace_books:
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
                db.session.flush()

                # Create stock entry
                stock = Stock(
                    book_id=book.id,
                    total_quantity=book_data['stock'],
                    available_quantity=book_data['stock']
                )
                db.session.add(stock)
                books_added += 1

        print(f"✅ Added {books_added} aerospace engineering books")

        # Create transaction history for Ramanuja
        print("Creating transaction history for Ramanuja Ganesh...")

        # Get some books for transactions
        available_books = Book.query.all()
        if len(available_books) >= 3:
            # Create 3 transactions with different statuses
            transactions_created = 0

            # Transaction 1: Currently borrowed (overdue)
            if len(available_books) >= 1:
                book1 = available_books[0]
                issue_date = datetime.utcnow() - timedelta(days=35)  # 35 days ago
                due_date = issue_date + timedelta(days=14)  # 14 days to return

                transaction1 = Transaction(
                    student_id=ramanujan.id,
                    book_id=book1.id,
                    issue_date=issue_date,
                    due_date=due_date,
                    rent_fee=0.0
                )
                db.session.add(transaction1)
                transactions_created += 1
                print(f"  ✅ Added overdue book: {book1.title}")

            # Transaction 2: Currently borrowed (on time)
            if len(available_books) >= 2:
                book2 = available_books[1]
                issue_date = datetime.utcnow() - timedelta(days=5)  # 5 days ago
                due_date = issue_date + timedelta(days=14)  # 14 days to return

                transaction2 = Transaction(
                    student_id=ramanujan.id,
                    book_id=book2.id,
                    issue_date=issue_date,
                    due_date=due_date,
                    rent_fee=0.0
                )
                db.session.add(transaction2)
                transactions_created += 1
                print(f"  ✅ Added current book: {book2.title}")

            # Transaction 3: Returned book (completed)
            if len(available_books) >= 3:
                book3 = available_books[2]
                issue_date = datetime.utcnow() - timedelta(days=25)  # 25 days ago
                due_date = issue_date + timedelta(days=14)  # 14 days to return
                return_date = issue_date + timedelta(days=12)  # Returned after 12 days

                transaction3 = Transaction(
                    student_id=ramanujan.id,
                    book_id=book3.id,
                    issue_date=issue_date,
                    due_date=due_date,
                    return_date=return_date,
                    rent_fee=0.0
                )
                db.session.add(transaction3)
                transactions_created += 1
                print(f"  ✅ Added returned book: {book3.title}")

            print(f"✅ Created {transactions_created} transactions for Ramanuja Ganesh")

        # Update stock quantities for borrowed books
        print("Updating stock quantities...")
        for transaction in ramanujan.transactions:
            if not transaction.return_date:  # Currently borrowed
                stock = Stock.query.filter_by(book_id=transaction.book_id).first()
                if stock and stock.available_quantity > 0:
                    stock.available_quantity -= 1
                    stock.borrowed_quantity += 1

        db.session.commit()
        print("✅ All changes committed to database")

        # Display summary
        print("\n" + "=" * 70)
        print("ENHANCEMENT SUMMARY")
        print("=" * 70)

        total_books = Book.query.count()
        total_transactions = Transaction.query.count()
        ramanuja_transactions = Transaction.query.filter_by(student_id=ramanujan.id).count()

        print(f"📚 Total Books: {total_books}")
        print(f"📋 Total Transactions: {total_transactions}")
        print(f"👤 Ramanuja's Transactions: {ramanuja_transactions}")

        print("\n📖 Ramanuja's Books:")
        for transaction in ramanujan.transactions:
            status = "🔴 OVERDUE" if not transaction.return_date and (datetime.utcnow().date() > transaction.due_date.date()) else "🟢 ACTIVE" if not transaction.return_date else "✅ RETURNED"
            print(f"  • {transaction.book.title}")
            print(f"    Status: {status}")
            print(f"    Issued: {transaction.issue_date.strftime('%Y-%m-%d')}")
            print(f"    Due: {transaction.due_date.strftime('%Y-%m-%d')}")
            if transaction.return_date:
                print(f"    Returned: {transaction.return_date.strftime('%Y-%m-%d')}")
            else:
                days_overdue = (datetime.utcnow().date() - transaction.due_date.date()).days
                if days_overdue > 0:
                    fine = days_overdue * 2
                    print(f"    Fine: ₹{fine} ({days_overdue} days overdue)")
            print()

        print("✅ Enhancement completed successfully!")
        print("=" * 70)

if __name__ == "__main__":
    add_aerospace_books_and_transactions()
