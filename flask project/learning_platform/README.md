# Learning Platform - Final Year Project

A comprehensive web-based learning platform built with Flask, featuring course management and admin functionality.

## 🎯 Project Overview

This learning platform allows users to browse and view courses while providing administrators with a secure panel to manage course content. Built following software engineering best practices suitable for final year project submission.

## ✨ Features

### Public Features
- **Homepage**: Welcome page with featured courses
- **Course Browsing**: View all available courses with search and filter
- **Course Details**: Detailed information about individual courses
- **Responsive Design**: Mobile-friendly interface

### Admin Features
- **Secure Login**: Session-based authentication
- **Dashboard**: Overview of courses and statistics
- **Course Management**: Full CRUD operations (Create, Read, Update, Delete)
- **Protected Routes**: Admin-only access to management features

## 🛠 Technology Stack

- **Backend**: Flask (Python web framework)
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML5, CSS3, Bootstrap 5, Jinja2 templates
- **Architecture**: Flask Blueprints for modular design
- **Security**: Session authentication, password hashing

## 📁 Project Structure

```
learning_platform/
├── app/
│   ├── __init__.py              # Application factory
│   ├── models.py                # Database models
│   ├── admin/
│   │   └── __init__.py          # Admin blueprint
│   ├── public/
│   │   └── __init__.py          # Public blueprint
│   ├── static/
│   │   └── css/
│   │       └── style.css        # Custom styles
│   └── templates/
│       ├── base.html            # Base template
│       ├── admin/               # Admin templates
│       │   ├── login.html
│       │   ├── dashboard.html
│       │   ├── add_course.html
│       │   └── edit_course.html
│       └── public/              # Public templates
│           ├── index.html
│           ├── courses.html
│           └── course_detail.html
├── instance/                    # Database storage
├── run.py                       # Application runner
├── requirements.txt             # Dependencies
├── create_sample_data.py        # Sample data script
└── README.md                    # This file
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Clone/Download Project
```bash
# Navigate to your project directory
cd "c:\Users\VADALIYA ARYAN\OneDrive\Documents\Aryan drive\OneDrive\Desktop\final year\learning_platform"
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Initialize Database
```bash
python run.py
```
The database will be created automatically on first run.

### Step 5: Add Sample Data (Optional)
```bash
python create_sample_data.py
```

### Step 6: Run Application
```bash
python run.py
```

Visit `http://localhost:5000` in your browser.

## 👤 Default Admin Credentials

- **Username**: admin
- **Password**: admin123

## 🔧 Usage Guide

### For Public Users
1. Visit the homepage to see featured courses
2. Browse all courses using the "Courses" menu
3. Use search and filter functionality to find specific courses
4. Click on any course to view detailed information

### For Administrators
1. Click "Admin Login" in the navigation
2. Login with admin credentials
3. Access the dashboard to view course statistics
4. Add new courses using the "Add New Course" button
5. Edit or delete existing courses from the dashboard table

## 🗄 Database Schema

### Course Model
- `id`: Primary key
- `title`: Course title
- `description`: Course description
- `instructor`: Instructor name
- `duration`: Course duration
- `price`: Course price
- `category`: Course category
- `created_at`: Creation timestamp

### Admin Model
- `id`: Primary key
- `username`: Admin username
- `password_hash`: Hashed password

## 🔒 Security Features

- Password hashing using Werkzeug
- Session-based authentication
- Protected admin routes
- CSRF protection through Flask's built-in features
- Input validation on all forms

## 📱 Responsive Design

The platform is fully responsive and works on:
- Desktop computers
- Tablets
- Mobile phones

## 🎨 UI/UX Features

- Clean, modern interface
- Bootstrap 5 for consistent styling
- Flash messages for user feedback
- Intuitive navigation
- Professional color scheme

## 🚀 Future Enhancements

1. **User Registration & Authentication**
   - Student registration system
   - User profiles and dashboards
   - Course enrollment functionality

2. **Enhanced Course Features**
   - Course videos and materials
   - Progress tracking
   - Certificates upon completion
   - Course ratings and reviews

3. **Payment Integration**
   - Payment gateway integration
   - Shopping cart functionality
   - Order management

4. **Advanced Admin Features**
   - User management
   - Analytics and reporting
   - Bulk course operations
   - Email notifications

5. **Technical Improvements**
   - PostgreSQL for production
   - Redis for caching
   - API endpoints for mobile app
   - Docker containerization

## 📊 Project Highlights for Viva

1. **Software Engineering Practices**
   - Modular architecture using Flask Blueprints
   - Separation of concerns
   - Clean code with proper commenting
   - MVC pattern implementation

2. **Database Design**
   - Proper normalization
   - Relationships between entities
   - Data integrity constraints

3. **Security Implementation**
   - Authentication and authorization
   - Password security
   - Route protection

4. **User Experience**
   - Responsive design
   - Intuitive interface
   - Error handling and feedback

## 📝 Testing the Application

### Test Scenarios

1. **Public User Flow**
   - Browse homepage
   - Search for courses
   - Filter by category
   - View course details

2. **Admin User Flow**
   - Login to admin panel
   - View dashboard statistics
   - Add a new course
   - Edit existing course
   - Delete a course

## 🎓 Academic Relevance

This project demonstrates:
- Web application development
- Database design and implementation
- User interface design
- Security best practices
- Software architecture principles
- Version control (if using Git)

## 📞 Support

For any issues or questions regarding this project, please refer to the code comments or contact the developer.

---

**Developed by**: [Your Name]  
**Academic Year**: 2024  
**Institution**: [Your Institution]  
**Course**: Final Year Project