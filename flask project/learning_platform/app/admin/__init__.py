from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from app.models import Admin, Course
from app import db

bp = Blueprint('admin', __name__)

def login_required(f):
    """Decorator to protect admin routes"""
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'admin_id' not in session:
            flash('Please login to access admin panel', 'error')
            return redirect(url_for('admin.login'))
        return f(*args, **kwargs)
    return decorated_function

@bp.route('/login', methods=['GET', 'POST'])
def login():
    """Admin login"""
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        admin = Admin.query.filter_by(username=username).first()
        
        if admin and admin.check_password(password):
            session['admin_id'] = admin.id
            flash('Login successful!', 'success')
            return redirect(url_for('admin.dashboard'))
        else:
            flash('Invalid credentials', 'error')
    
    return render_template('admin/login.html')

@bp.route('/logout')
def logout():
    """Admin logout"""
    session.pop('admin_id', None)
    flash('Logged out successfully', 'success')
    return redirect(url_for('public.index'))

@bp.route('/dashboard')
@login_required
def dashboard():
    """Admin dashboard"""
    courses = Course.query.all()
    return render_template('admin/dashboard.html', courses=courses)

@bp.route('/course/add', methods=['GET', 'POST'])
@login_required
def add_course():
    """Add new course"""
    if request.method == 'POST':
        course = Course(
            title=request.form['title'],
            description=request.form['description'],
            instructor=request.form['instructor'],
            duration=request.form['duration'],
            price=float(request.form['price']),
            category=request.form['category']
        )
        db.session.add(course)
        db.session.commit()
        flash('Course added successfully!', 'success')
        return redirect(url_for('admin.dashboard'))
    
    return render_template('admin/add_course.html')

@bp.route('/course/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_course(id):
    """Edit existing course"""
    course = Course.query.get_or_404(id)
    
    if request.method == 'POST':
        course.title = request.form['title']
        course.description = request.form['description']
        course.instructor = request.form['instructor']
        course.duration = request.form['duration']
        course.price = float(request.form['price'])
        course.category = request.form['category']
        
        db.session.commit()
        flash('Course updated successfully!', 'success')
        return redirect(url_for('admin.dashboard'))
    
    return render_template('admin/edit_course.html', course=course)

@bp.route('/course/delete/<int:id>')
@login_required
def delete_course(id):
    """Delete course"""
    course = Course.query.get_or_404(id)
    db.session.delete(course)
    db.session.commit()
    flash('Course deleted successfully!', 'success')
    return redirect(url_for('admin.dashboard'))