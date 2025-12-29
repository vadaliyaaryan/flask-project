from flask import Blueprint, render_template, request
from app.models import Course
from app import db

bp = Blueprint('public', __name__)

@bp.route('/')
def index():
    """Homepage with featured courses"""
    featured_courses = Course.query.limit(6).all()
    return render_template('public/index.html', courses=featured_courses)

@bp.route('/courses')
def courses():
    """Browse all courses with search functionality"""
    search = request.args.get('search', '')
    category = request.args.get('category', '')
    
    query = Course.query
    
    if search:
        query = query.filter(Course.title.contains(search) | 
                           Course.description.contains(search))
    
    if category:
        query = query.filter(Course.category == category)
    
    courses = query.all()
    categories = db.session.query(Course.category).distinct().all()
    categories = [cat[0] for cat in categories]
    
    return render_template('public/courses.html', 
                         courses=courses, 
                         categories=categories,
                         search=search,
                         selected_category=category)

@bp.route('/course/<int:id>')
def course_detail(id):
    """View detailed course information"""
    course = Course.query.get_or_404(id)
    return render_template('public/course_detail.html', course=course)