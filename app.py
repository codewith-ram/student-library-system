from flask import Flask,render_template,request,redirect,flash,url_for,jsonify, session
from flask_migrate import Migrate
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from models import db,Book,Member,Transaction,Stock,Charges,Student,Admin,Settings
import datetime
import requests
from sqlalchemy import desc
from sqlalchemy.exc import IntegrityError
from datetime import datetime, timedelta


app=Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///library.db'
app.config['SECRET_KEY']='af9d4e10d142994285d0c1f861a70925'

db.init_app(app)
migrate=Migrate(app,db)

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message = 'Please log in to access this page.'
login_manager.login_message_category = 'info'

def calculate_total_rent_current_month():
    current_month = datetime.datetime.now().month
    current_year = datetime.datetime.now().year
    start_date = datetime.datetime(current_year, current_month, 1)
    end_date = datetime.datetime(current_year, current_month + 1, 1) - datetime.timedelta(days=1)

    total_rent = db.session.query(db.func.sum(Transaction.rent_fee)).filter(Transaction.issue_date >= start_date,Transaction.issue_date <= end_date).scalar()

    return total_rent if total_rent else 0

@app.route('/add_book',methods=['GET','POST'])
def add_book():
    if request.method == 'POST':
        title = request.form.get('title')
        author = request.form.get('author')
        isbn = request.form.get('isbn')
        publisher = request.form.get('publisher')
        page = request.form.get('page')
        new_book = Book(title=title, author=author, isbn=isbn, publisher=publisher, page=page)
        stock = request.form.get('stock')
        db.session.add(new_book)
        db.session.flush()
        new_stock=Stock(book_id=new_book.id,total_quantity=stock,available_quantity=stock)
        db.session.add(new_stock)
        db.session.commit()
        flash('Book added successfully!', 'success')
        return redirect(url_for('index'))

    return render_template('add_book.html')


@app.route('/add_member',methods=['GET','POST'])
def add_member():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        address = request.form.get('address')


        new_member=Member(name=name,email=email,phone=phone,address=address)

        db.session.add(new_member)
        db.session.commit()

        flash('Member added successfully!', 'success')
        return redirect(url_for('add_member'))
    return render_template('add_member.html')


@app.route('/view_books', methods=['GET', 'POST'])
def book_list():
    if request.method == 'POST':
        if 'searcht'and 'searcha' in request.form:
            title = request.form.get('searcht')
            author=request.form.get('searcha')
            books = db.session.query(Book, Stock).join(Stock).filter((Book.title.like(f'%{title}%')),(Book.author.like(f'%{author}%'))).all()
        elif 'searcht' in request.form:
             title=request.form.get('searcht')
             books = db.session.query(Book, Stock).join(Stock).filter(Book.title.like(f'%{title}%')).all()
        elif 'searcha' in request.form:
             author=request.form.get('searcha')
             books = db.session.query(Book, Stock).join(Stock).filter(Book.author.like(f'%{author}%')).all()
    else:
        books= db.session.query(Book, Stock).join(Stock).all()

    return render_template('view_books.html', books=books)

@app.route('/view_members', methods=['GET','POST'])
def member_list():
    if request.method == 'POST':
        search = request.form.get('search')
        member = db.session.query(Member).filter(Member.name.like(f'%{search}%')).all()
    else:
        member=db.session.query(Member).all()

    return render_template('view_members.html', member=member)

@app.route('/edit_book/<int:id>',methods=['GET','POST'])
def edit_book(id):
    book=Book.query.get(id)
    #print(book.title)
    stock=Stock.query.get(book.id)
    try:
        if request.method == 'POST':
            book.title = request.form.get('title')
            book.author = request.form.get('author')
            book.isbn = request.form.get('isbn')
            book.publisher = request.form.get('publisher')
            book.page = request.form.get('page')
            stock.total_quantity=request.form.get('stock')
            db.session.commit()
            flash("Updated Sucessfully",'success')
    except Exception as e:
        db.session.rollback()
        flash(f"An error ocuured \n{e}",'error')
    return render_template('edit_book.html',book=book,stock=stock)

@app.route('/edit_member/<int:id>',methods=['GET','POST'])
def edit_member(id):
    member=Member.query.get(id)
    try:
        if request.method=="POST":
            member.name=request.form['name']
            member.phone=request.form['phone']
            member.email=request.form['email']
            member.address=request.form['address']
            db.session.commit()
            flash("Updated Sucessfully","success")
    except Exception as e:
        db.session.rollback()
        flash(f"An error ocuured \n{e}",'error') 
    return render_template('edit_member.html',member=member)

@app.route('/delete_member/<int:id>',methods=['GET','POST'])
def delete_member(id):
    try:
        member=Member.query.get(id)
        db.session.delete(member)
        db.session.commit()
        flash("Member removed successfully","success")
    except Exception as e:
        flash(f"An error ocuured \n{e}",'error')
    return redirect('/view_members')

@app.route('/delete_book/<int:id>',methods=['GET','POST'])
def delete_book(id):
    try:
        book=Book.query.get(id)
        stock=Stock.query.get(book.id)
        db.session.delete(book)
        db.session.delete(stock)
        db.session.commit()
        flash("Book removed successfully","success")
    except Exception as e:
        flash(f"An error ocuured \n{e}",'error')
    return redirect('/view_members')

@app.route('/view_book/<int:id>')
def view_book(id):
    book=Book.query.get(id)
    stock=Stock.query.filter_by(book_id=id).first()
    transaction=Transaction.query.filter_by(book_id=id).all()
    return render_template('view_book.html',book=book,trans=transaction,stock=stock)


@app.route('/view_member/<int:id>')
def view_member(id):
    member=Member.query.get(id)
    transaction=Transaction.query.filter_by(member_id=member.id).all()
    dbt=calculate_dbt(member)
    return render_template('view_member.html',member=member,trans=transaction,debt=dbt)


def calculate_dbt(member):
    dbt = 0
    charge = db.session.query(Charges).first()
    transactions = db.session.query(Transaction).filter_by(member_id=member.id, return_date=None).all()

    for transaction in transactions:
        days_difference = (datetime.date.today() - transaction.issue_date.date()).days
        if days_difference > 0: 
            dbt += days_difference * charge.rentfee
    return dbt

@app.route('/issuebook',methods=['GET','POST'])
def issue_book():
    if request.method=="POST":
        memberid=request.form['mk']
        title=request.form['bk']
    
        book = db.session.query(Book, Stock).join(Stock).filter(Book.title.like(f'%{title}%')).first() or db.session.query(Book, Stock).join(Stock).filter(Book.id.like(title)).first()
        print(book)
        mem=db.session.query(Member).get(memberid)
        dbt=calculate_dbt(mem)
        return render_template('issuebook.html',book=book,member=mem,debt=dbt)
    
    return render_template('issuebook.html')

@app.route('/issuebookconfirm', methods=['GET', 'POST'])
def issue_book_confirm():
    if request.method == "POST":
        memberid = request.form['memberid']
        bookid = request.form['bookid']

        stock = db.session.query(Stock).filter_by(book_id=bookid).first()
        if stock.available_quantity <= 0:
            flash("Book is not available for issuance.", "error")
            return redirect('/issuebook')

        new_transaction = Transaction(book_id=bookid, member_id=memberid, issue_date=datetime.date.today())
        print(new_transaction)

        stock.available_quantity -= 1
        stock.borrowed_quantity += 1
        stock.total_borrowed += 1

        db.session.add(new_transaction)
        db.session.commit()

        flash("Transaction added successfully", "success")
        return redirect('/issuebook')

    return render_template('issuebook.html')


@app.route('/transactions', methods=['GET', 'POST'])
def view_borrowings():
    transactions = db.session.query(Transaction, Member, Book).join(Book).join(Member).order_by(desc(Transaction.return_date.is_(None))).all()

    if request.method == "POST":
        search = request.form['search']
        
        transactions_by_name = db.session.query(Transaction, Member, Book).join(Book).join(Member).filter(Member.name.like(f'%{search}%')).order_by(desc(Transaction.return_date.is_(None))).all()
        
        transaction_by_id = db.session.query(Transaction, Member, Book).join(Book).join(Member).filter(Transaction.id == search).order_by(desc(Transaction.return_date.is_(None))).all()
        
        if transactions_by_name:
            transactions = transactions_by_name
        elif transaction_by_id:
            transactions = transaction_by_id
        else:
            transactions = []

    return render_template('transactions.html', trans=transactions)

@app.route('/returnbook/<int:id>', methods=['GET', 'POST'])
def return_book(id):
    transaction = db.session.query(Transaction, Member, Book).join(Book).join(Member).filter(Transaction.id == id).first()
    rent=calculate_rent(transaction)
    print(rent)
    return render_template("returnbook.html", trans=transaction,rent=rent)


@app.route('/returnbookconfirm', methods=['POST'])
def return_book_confirm():
    if request.method == "POST":
        id = request.form["id"]
        trans, member = db.session.query(Transaction, Member).join(Member).filter(Transaction.id == id).first()
        stock = Stock.query.filter_by(book_id=trans.book_id).first()
        charge=Charges.query.first()
        rent=(datetime.date.today() - trans.issue_date.date() ).days * charge.rentfee
        if stock:
            stock.available_quantity += 1
            stock.borrowed_quantity -= 1

            trans.return_date = datetime.date.today()
            trans.rent_fee =rent
            db.session.commit()
            flash(f"{member.name} Returned book successfully", 'success')
        else:
            flash("Error updating stock information", 'error')

    return redirect('transactions')

def calculate_rent(transaction):
    charge=Charges.query.first()
    rent=(datetime.date.today() - transaction.Transaction.issue_date.date() ).days * charge.rentfee
    return rent

API_BASE_URL = "https://frappe.io/api/method/frappe-library"


@app.route('/import_book', methods=['GET', 'POST'])
def imp():
    if request.method == 'POST':
        title = request.form.get('title', default='', type=str)
        num_books = request.form.get('num_books', default=20, type=int)
        num_pages = (num_books + 19) // 20
        all_books = []
        for page in range(1, num_pages + 1):
            url = f"{API_BASE_URL}?page={page}&title={title}"
            response = requests.get(url)
            data = response.json()
            all_books.extend(data.get('message', []))  
        return render_template('imp.html', data=all_books[:num_books], title=title, num_books=num_books)


    return render_template('imp.html', data=[], title='', num_books=20)

@app.route('/save_all_books', methods=['POST'])
def save_all_books():
    data = request.json

    for book_data in data:
        book_id = book_data['id']
        existing_book = Book.query.get(book_id)

        if existing_book is None:
            book = Book(
                id=book_id,
                title=book_data['title'],
                author=book_data['authors'],
                isbn=book_data['isbn'],
                publisher=book_data['publisher'],
                page=book_data['numPages']
            )
            st = book_data['stock']

            try:
                db.session.add(book)
                stock = Stock(book_id=book_id, total_quantity=st, available_quantity=st)
                db.session.add(stock)
                db.session.commit()
            except IntegrityError as e:
                db.session.rollback()  
                print(f"Error adding book with ID {book_id}: {str(e)}")
        else:
            print(f"Book with ID {book_id} already exists, skipping.")

    flash("Books added successfully", "success")
    return redirect('/import_book')

@app.route('/stockupdate/<int:id>',methods=['GET','POST'])
def stock_update(id):
    stock,book=db.session.query(Stock,Book).join(Book).filter(Stock.book_id == id).first()
    if request.method=="POST":
        qty=int(request.form['qty'])
        if qty > stock.total_quantity:
            stock.available_quantity+=qty
            stock.total_quantity+=qty
        else:
            stock.available_quantity-=qty
            stock.total_quantity-=qty
        db.session.commit()
        flash("Stock Updated" , "success")
    return render_template('stockupdate.html',stock=stock,book=book)

@login_manager.user_loader
def load_user(user_id):
    # Check if user is a student or admin
    student = Student.query.get(int(user_id))
    if student:
        return student
    admin = Admin.query.get(int(user_id))
    if admin:
        return admin
    return None

@app.route('/admin_login', methods=['GET', 'POST'])
def admin_login():
    if current_user.is_authenticated:
        if isinstance(current_user, Admin):
            return redirect(url_for('admin_dashboard'))
        else:
            return redirect(url_for('student_dashboard'))

    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        admin = Admin.query.filter_by(username=username).first()
        if admin and admin.check_password(password):
            login_user(admin)
            flash('Logged in successfully as Admin!', 'success')
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Invalid username or password!', 'error')

    return render_template('admin_login.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        if isinstance(current_user, Student):
            return redirect(url_for('student_dashboard'))
        else:
            return redirect(url_for('admin_dashboard'))

    if request.method == 'POST':
        user_type = request.form.get('user_type')
        identifier = request.form.get('identifier')
        password = request.form.get('password')

        if user_type == 'student':
            # For students, identifier is the register number
            register_number = identifier

            student = Student.query.filter_by(register_number=register_number).first()
            if student and student.check_password(password):
                login_user(student)
                flash('Logged in successfully as Student!', 'success')
                return redirect(url_for('student_dashboard'))
            else:
                flash('Invalid register number or password!', 'error')

        elif user_type == 'admin':
            # For admins, identifier is the username
            username = identifier

            admin = Admin.query.filter_by(username=username).first()
            if admin and admin.check_password(password):
                login_user(admin)
                flash('Logged in successfully as Admin!', 'success')
                return redirect(url_for('admin_dashboard'))
            else:
                flash('Invalid username or password!', 'error')

    return render_template('login_apple.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        if isinstance(current_user, Student):
            return redirect(url_for('student_dashboard'))
        else:
            return redirect(url_for('admin_dashboard'))

    if request.method == 'POST':
        register_number = request.form.get('register_number')
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        address = request.form.get('address')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')

        # Validation
        errors = []

        if not register_number or len(register_number) < 6:
            errors.append('Register number must be at least 6 characters long')

        if not name or len(name) < 2:
            errors.append('Name must be at least 2 characters long')

        if not email or '@' not in email:
            errors.append('Please enter a valid email address')

        if not phone or len(phone) != 10 or not phone.isdigit():
            errors.append('Phone number must be exactly 10 digits')

        if not address or len(address) < 10:
            errors.append('Address must be at least 10 characters long')

        if not password or len(password) < 6:
            errors.append('Password must be at least 6 characters long')

        if password != confirm_password:
            errors.append('Passwords do not match')

        # Check if register number already exists
        existing_student = Student.query.filter_by(register_number=register_number).first()
        if existing_student:
            errors.append('Register number already exists')

        # Check if email already exists
        existing_email = Student.query.filter_by(email=email).first()
        if existing_email:
            errors.append('Email address already exists')

        if errors:
            for error in errors:
                flash(error, 'error')
            return render_template('register.html')

        # Create new student
        try:
            new_student = Student(
                register_number=register_number,
                name=name,
                email=email,
                phone=phone,
                address=address
            )
            new_student.set_password(password)

            db.session.add(new_student)
            db.session.commit()

            flash('Registration successful! Please login with your credentials.', 'success')
            return redirect(url_for('login'))

        except Exception as e:
            db.session.rollback()
            flash(f'Registration failed. Please try again. Error: {str(e)}', 'error')
            return render_template('register.html')

    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))

@app.route('/student_dashboard')
@login_required
def student_dashboard():
    if not isinstance(current_user, Student):
        flash('Access denied. Student login required.', 'error')
        return redirect(url_for('login'))

    # Get student's borrowed books with fine calculations
    borrowed_books = []
    for transaction in current_user.transactions:
        if not transaction.return_date:  # Only show currently borrowed books
            # Calculate days overdue
            days_overdue = (datetime.now().date() - transaction.due_date.date()).days
            if days_overdue < 0:
                days_overdue = 0

            # Calculate fine using configurable rate
            fine_rate = int(Settings.get_setting('fine_rate_per_day', 2))
            fine_amount = days_overdue * fine_rate

            # Update transaction with calculated fine
            transaction.days_overdue = days_overdue
            transaction.fine_amount = fine_amount

            borrowed_books.append(transaction)

    # Calculate summary statistics
    total_fine = sum(book.fine_amount for book in borrowed_books)
    overdue_books = [book for book in borrowed_books if book.days_overdue > 0]
    on_time_books = [book for book in borrowed_books if book.days_overdue == 0]

    return render_template('student_dashboard_apple.html',
                         borrowed_books=borrowed_books,
                         total_fine=total_fine,
                         overdue_books=overdue_books,
                         on_time_books=on_time_books)

@app.route('/admin_dashboard')
@login_required
def admin_dashboard():
    print(f"DEBUG: Admin dashboard called for user: {current_user.name} (type: {type(current_user).__name__})")

    if not isinstance(current_user, Admin):
        print(f"DEBUG: User is not admin, redirecting to login")
        flash('Access denied. Admin login required.', 'error')
        return redirect(url_for('login'))

    print(f"DEBUG: User is admin, proceeding with dashboard")
    # Get all students and their transaction data
    students = Student.query.all()
    student_data = []

    for student in students:
        # Get current borrowings for each student
        current_borrowings = []
        total_fine = 0

        for transaction in student.transactions:
            if not transaction.return_date:  # Only show currently borrowed books
                # Calculate days overdue
                days_overdue = (datetime.now().date() - transaction.due_date.date()).days
                if days_overdue < 0:
                    days_overdue = 0

                # Calculate fine using configurable rate
                fine_rate = int(Settings.get_setting('fine_rate_per_day', 2))
                fine_amount = days_overdue * fine_rate
                total_fine += fine_amount

                transaction.days_overdue = days_overdue
                transaction.fine_amount = fine_amount
                current_borrowings.append(transaction)

        student_data.append({
            'student': student,
            'current_borrowings': current_borrowings,
            'total_fine': total_fine,
            'total_books_borrowed': len(current_borrowings)
        })

    # Calculate overall statistics
    total_students = len(students)
    total_books_borrowed = sum(data['total_books_borrowed'] for data in student_data)
    total_fines = sum(data['total_fine'] for data in student_data)

    # Calculate total books in the system
    from models import Book, Stock
    total_books = Book.query.count()

    print(f"DEBUG: Admin dashboard rendering with {total_students} students, {total_books_borrowed} borrowings, {total_books} total books, ₹{total_fines} fines")

    return render_template('admin_dashboard_apple.html',
                         students=students,
                         student_data=student_data,
                         total_students=total_students,
                         total_books_borrowed=total_books_borrowed,
                         total_books=total_books,
                         total_fines=total_fines)

# Modify the main index route to redirect to login if not authenticated
@app.route('/')
def index():
    if current_user.is_authenticated:
        if isinstance(current_user, Student):
            return redirect(url_for('student_dashboard'))
        else:
            return redirect(url_for('admin_dashboard'))
    else:
        return redirect(url_for('login'))

# Admin Student Management Routes
@app.route('/admin/students')
@login_required
def manage_students():
    if not isinstance(current_user, Admin):
        flash('Access denied. Admin login required.', 'error')
        return redirect(url_for('login'))

    students = Student.query.all()
    return render_template('admin_students.html', students=students)

@app.route('/admin/student/add', methods=['POST'])
@login_required
def add_student():
    if not isinstance(current_user, Admin):
        flash('Access denied. Admin login required.', 'error')
        return redirect(url_for('login'))

    register_number = request.form.get('register_number')
    name = request.form.get('name')
    email = request.form.get('email')
    phone = request.form.get('phone')
    address = request.form.get('address')
    password = request.form.get('password')
    confirm_password = request.form.get('confirm_password')

    # Validation
    errors = []

    if not register_number or len(register_number) < 6:
        errors.append('Register number must be at least 6 characters long')

    if not name or len(name) < 2:
        errors.append('Name must be at least 2 characters long')

    if not email or '@' not in email:
        errors.append('Please enter a valid email address')

    if not phone or len(phone) != 10 or not phone.isdigit():
        errors.append('Phone number must be exactly 10 digits')

    if not address or len(address) < 10:
        errors.append('Address must be at least 10 characters long')

    if not password or len(password) < 6:
        errors.append('Password must be at least 6 characters long')

    if password != confirm_password:
        errors.append('Passwords do not match')

    # Check if register number already exists
    existing_student = Student.query.filter_by(register_number=register_number).first()
    if existing_student:
        errors.append('Register number already exists')

    # Check if email already exists
    existing_email = Student.query.filter_by(email=email).first()
    if existing_email:
        errors.append('Email address already exists')

    if errors:
        for error in errors:
            flash(error, 'error')
        return redirect(url_for('manage_students'))

    # Create new student
    try:
        new_student = Student(
            register_number=register_number,
            name=name,
            email=email,
            phone=phone,
            address=address
        )
        new_student.set_password(password)

        db.session.add(new_student)
        db.session.commit()

        flash(f'Student {name} added successfully!', 'success')
        return redirect(url_for('manage_students'))

    except Exception as e:
        db.session.rollback()
        flash(f'Failed to add student. Error: {str(e)}', 'error')
        return redirect(url_for('manage_students'))

@app.route('/admin/settings')
@login_required
def admin_settings():
    if not isinstance(current_user, Admin):
        flash('Access denied. Admin login required.', 'error')
        return redirect(url_for('login'))

    # Get current settings
    current_fine_rate = Settings.get_setting('fine_rate_per_day', 2)

    # Get system statistics
    total_students = Student.query.count()
    total_borrowings = Transaction.query.filter(Transaction.return_date == None).count()
    total_fines = 0

    # Calculate total fines
    for transaction in Transaction.query.filter(Transaction.return_date == None).all():
        days_overdue = (datetime.now().date() - transaction.due_date.date()).days
        if days_overdue > 0:
            fine_rate = int(Settings.get_setting('fine_rate_per_day', 2))
            total_fines += days_overdue * fine_rate

    return render_template('admin_settings.html',
                         current_fine_rate=current_fine_rate,
                         total_students=total_students,
                         total_borrowings=total_borrowings,
                         total_fines=total_fines)

@app.route('/admin/settings/update', methods=['POST'])
@login_required
def update_settings():
    if not isinstance(current_user, Admin):
        flash('Access denied. Admin login required.', 'error')
        return redirect(url_for('login'))

    fine_rate = request.form.get('fine_rate_per_day')

    if not fine_rate:
        flash('Fine rate is required.', 'error')
        return redirect(url_for('admin_settings'))

    try:
        fine_rate = float(fine_rate)
        if fine_rate < 0:
            flash('Fine rate cannot be negative.', 'error')
            return redirect(url_for('admin_settings'))

        Settings.set_setting('fine_rate_per_day', fine_rate, 'Daily fine rate in rupees for overdue books')
        flash(f'Fine rate updated to ₹{fine_rate} per day successfully!', 'success')

    except ValueError:
        flash('Invalid fine rate value.', 'error')

    return redirect(url_for('admin_settings'))

# Create database tables and add default admin user
def create_tables():
    with app.app_context():
        db.create_all()

        # Create default admin user if it doesn't exist
        admin = Admin.query.filter_by(username='admin').first()
        if not admin:
            admin = Admin(username='admin', name='Administrator', email='admin@library.com')
            admin.set_password('admin123')
            db.session.add(admin)
            db.session.commit()
            print("Default admin user created successfully!")
        else:
            print("Admin user already exists")

        # Initialize default settings if they don't exist
        Settings.set_setting('fine_rate_per_day', 2, 'Daily fine rate in rupees for overdue books')

if __name__ == '__main__':
    create_tables()
    app.run(debug=True)