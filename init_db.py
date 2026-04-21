"""
Database Initialization Script
Creates database tables and inserts seed data for development
"""

from app import create_app, db
from app.services.auth_service import hash_password
from datetime import datetime


def init_database():
    """
    Initialize database with seed data
    """
    app = create_app('development')
    
    with app.app_context():
        # Import models within app context
        from app.models import User, Project, Service, Testimonial, ContactMessage, TeamMember, ImageGallery
        from app.models import Base
        
        # Create all tables using Base metadata
        Base.metadata.create_all(bind=db.engine)
        
        print("Database tables created successfully.")
        
        # Check if admin user already exists
        admin = db.session.query(User).filter_by(username='admin').first()
        
        if not admin:
            # Create admin user
            admin = User(
                username='admin',
                email='admin@thendralcity.com',
                password_hash=hash_password('admin123'),
                is_admin=True
            )
            db.session.add(admin)
            print("Admin user created (username: admin, password: admin123)")
        else:
            print("Admin user already exists.")
        
        # Check if sample projects exist
        if db.session.query(Project).count() == 0:
            # Create sample projects
            projects = [
                Project(
                    title='City Center Complex',
                    description='Modern commercial complex with office spaces, retail outlets, and parking facilities.',
                    category='current',
                    client='City Developers Ltd',
                    location='Chennai',
                    start_date=datetime(2024, 1, 15),
                    completion_date=datetime(2025, 12, 31),
                    image='https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?w=600&q=80',
                    status='active',
                    display_order=1
                ),
                Project(
                    title='Green Valley Apartments',
                    description='Eco-friendly residential apartments with green spaces and modern amenities.',
                    category='current',
                    client='Green Homes Pvt Ltd',
                    location='Coimbatore',
                    start_date=datetime(2024, 3, 1),
                    completion_date=datetime(2025, 6, 30),
                    image='https://images.unsplash.com/photo-1545324418-cc1a3fa10c00?w=600&q=80',
                    status='active',
                    display_order=2
                ),
                Project(
                    title='Industrial Warehouse',
                    description='State-of-the-art warehouse facility for logistics and storage operations.',
                    category='current',
                    client='Logistics Corp',
                    location='Tiruppur',
                    start_date=datetime(2024, 5, 1),
                    completion_date=datetime(2025, 2, 28),
                    image='https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=600&q=80',
                    status='active',
                    display_order=3
                ),
                Project(
                    title='Sunrise Villas',
                    description='Luxury residential villas with premium finishes and modern design.',
                    category='completed',
                    client='Private Client',
                    location='Madurai',
                    start_date=datetime(2023, 1, 1),
                    completion_date=datetime(2023, 12, 31),
                    image='https://images.unsplash.com/photo-1577495508048-b635879837f1?w=600&q=80',
                    status='active',
                    display_order=4
                ),
                Project(
                    title='Tech Park Office',
                    description='Modern office complex designed for IT companies with smart building features.',
                    category='completed',
                    client='Tech Park Developers',
                    location='Chennai',
                    start_date=datetime(2022, 6, 1),
                    completion_date=datetime(2023, 8, 31),
                    image='https://images.unsplash.com/photo-1497366216548-37526070297c?w=600&q=80',
                    status='active',
                    display_order=5
                )
            ]
            
            for project in projects:
                db.session.add(project)
            
            print("Sample projects created.")
        else:
            print("Projects already exist.")
        
        # Check if sample services exist
        if db.session.query(Service).count() == 0:
            services = [
                Service(
                    title='Building Construction',
                    description='Complete building construction services from foundation to finishing.',
                    icon='building',
                    image='https://images.unsplash.com/photo-1541888946425-d81bb19240f5?w=600&q=80',
                    status='active',
                    display_order=1
                ),
                Service(
                    title='Interior Design',
                    description='Transform your spaces with our professional interior design services.',
                    icon='palette',
                    image='https://images.unsplash.com/photo-1503387762-592deb58ef4e?w=600&q=80',
                    status='active',
                    display_order=2
                ),
                Service(
                    title='Renovation & Remodeling',
                    description='Breathe new life into your existing property with our renovation services.',
                    icon='tools',
                    image='https://images.unsplash.com/photo-1581094794329-c8112a89af12?w=600&q=80',
                    status='active',
                    display_order=3
                ),
                Service(
                    title='Civil Engineering',
                    description='Expert civil engineering services including structural design and site planning.',
                    icon='drafting-compass',
                    image='https://images.unsplash.com/photo-1504307651254-35680f356dfd?w=600&q=80',
                    status='active',
                    display_order=4
                ),
                Service(
                    title='Industrial Construction',
                    description='Specialized construction for industrial facilities and manufacturing plants.',
                    icon='factory',
                    image='https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=600&q=80',
                    status='active',
                    display_order=5
                ),
                Service(
                    title='Project Management',
                    description='End-to-end project management ensuring timely and quality delivery.',
                    icon='clipboard-list',
                    image='https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?w=600&q=80',
                    status='active',
                    display_order=6
                )
            ]
            
            for service in services:
                db.session.add(service)
            
            print("Sample services created.")
        else:
            print("Services already exist.")
        
        # Check if sample testimonials exist
        if db.session.query(Testimonial).count() == 0:
            testimonials = [
                Testimonial(
                    client_name='Ramesh Kumar',
                    company='Kumar Enterprises',
                    quote='Thendral City Developers delivered our office complex on time and within budget. Their professionalism and attention to detail are unmatched.',
                    rating=5,
                    featured=True,
                    status='active'
                ),
                Testimonial(
                    client_name='Sneha Patel',
                    company='Patel Realty',
                    quote='We hired them for our residential project and couldn\'t be happier. The quality of work exceeded our expectations.',
                    rating=5,
                    featured=True,
                    status='active'
                )
            ]
            
            for testimonial in testimonials:
                db.session.add(testimonial)
            
            print("Sample testimonials created.")
        else:
            print("Testimonials already exist.")
        
        # Commit all changes
        db.session.commit()
        
        print("\nDatabase initialization completed successfully!")
        print("\nDefault Admin Credentials:")
        print("  Username: admin")
        print("  Password: admin123")
        print("\nPlease change the admin password after first login.")


def reset_database():
    """
    Reset database by dropping all tables and recreating them
    WARNING: This will delete all existing data!
    """
    app = create_app('development')
    
    with app.app_context():
        db.drop_all()
        print("All tables dropped.")
        
        init_database()


if __name__ == '__main__':
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == '--reset':
        print("WARNING: This will delete all existing data!")
        confirm = input("Are you sure you want to reset the database? (yes/no): ")
        
        if confirm.lower() == 'yes':
            reset_database()
        else:
            print("Database reset cancelled.")
    else:
        init_database()
