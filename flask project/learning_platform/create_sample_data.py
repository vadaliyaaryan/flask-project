from app import create_app, db
from app.models import Course, Admin

def create_sample_data():
    app = create_app()
    
    with app.app_context():
        # Clear existing data
        Course.query.delete()
        
        # Sample courses
        courses = [
            {
                'title': 'Python Programming for Beginners',
                'description': 'Learn Python programming from scratch. This comprehensive course covers variables, data types, control structures, functions, and object-oriented programming. Perfect for beginners with no prior programming experience.',
                'instructor': 'Dr. Sarah Johnson',
                'duration': '8 weeks',
                'price': 99.99,
                'category': 'Programming'
            },
            {
                'title': 'Web Development with Flask',
                'description': 'Build dynamic web applications using Flask framework. Learn routing, templates, database integration, user authentication, and deployment. Includes hands-on projects and real-world examples.',
                'instructor': 'Mike Chen',
                'duration': '10 weeks',
                'price': 149.99,
                'category': 'Web Development'
            },
            {
                'title': 'Data Science Fundamentals',
                'description': 'Introduction to data science using Python. Cover data analysis, visualization, statistics, and machine learning basics. Work with real datasets and learn industry-standard tools like pandas and matplotlib.',
                'instructor': 'Prof. Emily Davis',
                'duration': '12 weeks',
                'price': 199.99,
                'category': 'Data Science'
            },
            {
                'title': 'Mobile App Development with React Native',
                'description': 'Create cross-platform mobile applications using React Native. Learn component-based architecture, navigation, state management, and API integration. Build and deploy apps to both iOS and Android.',
                'instructor': 'Alex Rodriguez',
                'duration': '14 weeks',
                'price': 179.99,
                'category': 'Mobile Development'
            },
            {
                'title': 'UI/UX Design Principles',
                'description': 'Master the fundamentals of user interface and user experience design. Learn design thinking, wireframing, prototyping, and usability testing. Use industry tools like Figma and Adobe XD.',
                'instructor': 'Jessica Kim',
                'duration': '6 weeks',
                'price': 129.99,
                'category': 'Design'
            },
            {
                'title': 'Digital Marketing Strategy',
                'description': 'Comprehensive guide to digital marketing including SEO, social media marketing, content marketing, email campaigns, and analytics. Learn to create effective marketing strategies for businesses.',
                'instructor': 'Robert Wilson',
                'duration': '8 weeks',
                'price': 119.99,
                'category': 'Marketing'
            }
        ]
        
        for course_data in courses:
            course = Course(**course_data)
            db.session.add(course)
        
        db.session.commit()
        print(f"Created {len(courses)} sample courses successfully!")

if __name__ == '__main__':
    create_sample_data()