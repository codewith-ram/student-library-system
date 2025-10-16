#!/usr/bin/env python3
import os
from app import app, db, create_tables

print(f"Current directory: {os.getcwd()}")
print(f"Database URI: {app.config['SQLALCHEMY_DATABASE_URI']}")

# Create database tables
create_tables()
print("Database tables created successfully!")

# Check if database file exists
db_path = app.config['SQLALCHEMY_DATABASE_URI'].replace('sqlite:///', '')
if os.path.exists(db_path):
    print(f"Database file created at: {db_path}")
    print(f"Database file size: {os.path.getsize(db_path)} bytes")
else:
    print("Database file was not created!")
