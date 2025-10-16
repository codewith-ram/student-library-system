# 📚 Library Management System

A comprehensive, modern library management system built with Python Flask and featuring a beautiful Apple-inspired user interface. This system provides complete library administration including user management, book inventory, check-in/check-out operations, and real-time analytics.

![Library Management System](screenshots/Home.png)

## ✨ Features

### 🔐 User Authentication & Authorization
- **Dual Login System**: Separate login pages for students and administrators
- **Secure Authentication**: Password hashing and session management
- **Role-based Access**: Different dashboards for students and admins
- **Apple-inspired UI**: Beautiful, modern interface design

### 👑 Admin Dashboard
- **Comprehensive Overview**: Real-time statistics and metrics
- **Book Management**: Add, view, and manage book inventory
- **Member Management**: Register and manage library members
- **Check-in/Check-out**: Complete transaction management
- **System Settings**: Configure fine rates and preferences
- **Reports & Analytics**: Generate usage reports and statistics

### 🎓 Student Portal
- **Personal Dashboard**: View borrowed books and account status
- **Fine Tracking**: Real-time fine calculations and notifications
- **Book History**: Complete borrowing history
- **Due Date Alerts**: Visual indicators for overdue books

### 📊 Key Metrics & Analytics
- **Total Students**: Registered library members
- **Active Borrowings**: Currently borrowed books
- **Total Books**: Complete library inventory
- **Outstanding Fines**: Pending fine amounts
- **Recent Activity**: Latest transactions and activities

## 🚀 Technologies Used

- **Backend**: Python 3.13.7, Flask
- **Database**: SQLite with Flask-SQLAlchemy
- **Authentication**: Flask-Login
- **UI Framework**: Bootstrap 5.3.0
- **Icons**: Font Awesome 6.4.0
- **Typography**: SF Pro Display & SF Pro Text (Apple fonts)
- **Styling**: Custom CSS with glassmorphism effects

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)
- Git

### Step 1: Clone the Repository
```bash
git clone https://github.com/codewith-ram/student-library-system.git
cd student-library-system
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Setup Database
```bash
# The database will be automatically created when you run the application
# Default admin user will be created on first run
```

### Step 4: Run the Application
```bash
python app.py
```

### Step 5: Access the Application
- **Main Application**: http://127.0.0.1:5000
- **Admin Login**: http://127.0.0.1:5000/admin_login
- **Student Login**: http://127.0.0.1:5000

## 🔑 Default Credentials

### Administrator
- **Username**: `admin`
- **Password**: `admin123`
- **Access**: Complete system administration

### Student Account
- **Register Number**: `713521AS021`
- **Password**: `student123`
- **Access**: Personal library account

## 📱 User Interface

### 🎨 Design Philosophy
- **Apple-inspired Design**: Clean, minimalist, professional aesthetic
- **Glassmorphism Effects**: Modern backdrop blur and transparency
- **Responsive Layout**: Works perfectly on desktop, tablet, and mobile
- **Smooth Animations**: Premium user experience with hover effects
- **Color-coded Sections**: Intuitive visual organization

### 🌟 UI Components
- **Navigation Sidebar**: Collapsible, organized menu system
- **Metrics Cards**: Animated counters with gradient backgrounds
- **Activity Feed**: Real-time transaction updates
- **Quick Actions**: One-click access to common tasks
- **Status Badges**: Visual indicators for book states

## 📋 Project Structure

```
student-library-system/
├── app.py                 # Main Flask application
├── models.py              # Database models and relationships
├── requirements.txt       # Python dependencies
├── library.db             # SQLite database
├── templates/             # HTML templates
│   ├── admin_dashboard_apple.html    # Admin dashboard
│   ├── admin_login.html              # Admin login page
│   ├── login_apple.html              # Main login page
│   ├── student_dashboard_apple.html  # Student dashboard
│   └── ...                           # Other templates
├── static/                # CSS, JavaScript, images
├── screenshots/           # Project screenshots
└── README.md             # This file
```

## 🎯 Key Features in Detail

### Admin Dashboard
- **📊 Real-time Statistics**: Live metrics and counters
- **👥 User Management**: Add, edit, and manage library members
- **📚 Book Inventory**: Complete book catalog management
- **🔄 Transaction Processing**: Check-in/check-out operations
- **⚙️ System Configuration**: Fine rates and settings management
- **📈 Reports Generation**: Usage analytics and insights

### Student Portal
- **🎒 Personal Library**: Individual book borrowing interface
- **💰 Fine Management**: Automatic fine calculations
- **📅 Due Date Tracking**: Visual overdue indicators
- **📚 Reading History**: Complete borrowing records

### Book Management
- **➕ Add Books**: Easy book registration with stock management
- **🔍 Search & Filter**: Advanced book discovery
- **📊 Stock Tracking**: Available vs borrowed quantities
- **🏷️ Categorization**: Book classification and organization

## 🔒 Security Features

- **Password Hashing**: Secure password storage
- **Session Management**: Proper authentication handling
- **Role-based Access**: Different permissions for users and admins
- **Input Validation**: Comprehensive form validation
- **SQL Injection Protection**: Parameterized queries

## 🚀 Getting Started (Quick Setup)

1. **Clone and Install**:
   ```bash
   git clone https://github.com/codewith-ram/student-library-system.git
   cd student-library-system
   pip install -r requirements.txt
   ```

2. **Run Application**:
   ```bash
   python app.py
   ```

3. **Login as Admin**:
   - Go to: http://127.0.0.1:5000/admin_login
   - Username: `admin`
   - Password: `admin123`

4. **Explore Features**:
   - Add books and members
   - Process check-in/check-out
   - View statistics and reports

## 📸 Screenshots

| Feature | Screenshot |
|---------|------------|
| **Admin Dashboard** | ![Admin Dashboard](screenshots/admin_dashboard.png) |
| **Login Page** | ![Login](screenshots/login.png) |
| **Student Dashboard** | ![Student Dashboard](screenshots/student_dashboard.png) |
| **Book Management** | ![Books](screenshots/books.png) |

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'Add amazing feature'`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

### Contribution Guidelines
- Follow the existing code style and structure
- Add tests for new features
- Update documentation as needed
- Ensure all tests pass

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Apple Inc.** - Inspiration for the beautiful UI design
- **Flask Community** - Excellent web framework and extensions
- **Bootstrap Team** - Responsive CSS framework
- **Font Awesome** - Beautiful icons

## 📞 Support

If you have any questions, issues, or suggestions:

- **Create an Issue**: [GitHub Issues](https://github.com/codewith-ram/student-library-system/issues)
- **Email**: ram@example.com
- **Documentation**: Check the [Wiki](https://github.com/codewith-ram/student-library-system/wiki)

---

**🎉 Happy Library Management!**

This Library Management System provides everything you need to efficiently manage your library operations with a beautiful, modern interface that users will love to use!
