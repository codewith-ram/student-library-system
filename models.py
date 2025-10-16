from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

db=SQLAlchemy()

class Book(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(200),nullable=False)
    author=db.Column(db.String(200))
    isbn=db.Column(db.String(20))
    publisher=db.Column(db.String(100))
    page=db.Column(db.Integer,default=0)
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
    due_date = db.Column(db.DateTime, nullable=False)  # When the book should be returned
    rent_fee = db.Column(db.Float, default=0.0)
    fine_amount = db.Column(db.Float, default=0.0)  # Calculated fine

    # Relationship with Student
    student = db.relationship('Student', backref='transactions')

class Stock(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    book_id=db.Column(db.Integer,db.ForeignKey('book.id'),nullable=False)
    total_quantity=db.Column(db.Integer,default=0)
    available_quantity=db.Column(db.Integer,default=0)
    borrowed_quantity=db.Column(db.Integer,default=0)
    total_borrowed=db.Column(db.Integer,default=0)
    book = db.relationship('Book', back_populates='stocks')

# Keep the old Member model for backward compatibility but mark as deprecated
class Member(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100))
    phone = db.Column(db.String(15))
    address = db.Column(db.String(200))

class Charges(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    rentfee=db.Column(db.Integer)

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