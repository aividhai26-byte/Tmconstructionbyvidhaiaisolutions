"""
Main public routes for Thendral City Developers Website
"""

from flask import Blueprint, render_template, request, jsonify, flash, redirect, url_for
from app import db
from app.models import Project, Service, Testimonial, ContactMessage
from datetime import datetime

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def index():
    """
    Home page route
    
    Returns:
        Rendered index.html template
    """
    return render_template('index.html')


@main_bp.route('/company')
def company():
    """
    Company/About page route
    
    Returns:
        Rendered company.html template
    """
    return render_template('company.html')


@main_bp.route('/services')
def services():
    """
    Services page route
    
    Returns:
        Rendered services.html template
    """
    return render_template('services.html')


@main_bp.route('/projects')
def projects():
    """
    Projects page route
    
    Args:
        category: Optional category filter (current/completed)
    
    Returns:
        Rendered projects.html template with filtered projects
    """
    category = request.args.get('category')
    
    if category in ['current', 'completed']:
        projects_list = db.session.query(Project).filter_by(
            category=category,
            status='active'
        ).order_by(Project.display_order.asc()).all()
    else:
        projects_list = db.session.query(Project).filter_by(
            status='active'
        ).order_by(Project.display_order.asc()).all()
    
    return render_template('projects.html', projects=projects_list)


@main_bp.route('/contact', methods=['GET', 'POST'])
def contact():
    """
    Contact page route
    
    GET: Render contact form
    POST: Process contact form submission
    
    Returns:
        Rendered contact.html template or JSON response
    """
    if request.method == 'POST':
        try:
            data = request.get_json()
            
            # Create new contact message
            message = ContactMessage(
                name=data.get('name'),
                email=data.get('email'),
                phone=data.get('phone'),
                subject=data.get('subject'),
                message=data.get('message'),
                is_read=False,
                is_responded=False
            )
            
            db.session.add(message)
            db.session.commit()
            
            return jsonify({'success': True, 'message': 'Message sent successfully'}), 200
            
        except Exception as e:
            db.session.rollback()
            return jsonify({'success': False, 'error': str(e)}), 500
    
    return render_template('contact.html')


@main_bp.route('/about-us')
def about_us():
    """
    About Us page route (redirects to company page)
    
    Returns:
        Redirect to company page
    """
    return redirect(url_for('main.company'))


@main_bp.route('/api/projects')
def api_projects():
    """
    API endpoint to get projects
    
    Args:
        category: Optional category filter (current/completed)
    
    Returns:
        JSON response with projects data
    """
    category = request.args.get('category')
    
    if category in ['current', 'completed']:
        projects_list = db.session.query(Project).filter_by(
            category=category,
            status='active'
        ).order_by(Project.display_order.asc()).all()
    else:
        projects_list = db.session.query(Project).filter_by(
            status='active'
        ).order_by(Project.display_order.asc()).all()
    
    return jsonify({
        'success': True,
        'projects': [project.to_dict() for project in projects_list]
    })


@main_bp.route('/api/services')
def api_services():
    """
    API endpoint to get services
    
    Returns:
        JSON response with services data
    """
    services_list = db.session.query(Service).filter_by(
        status='active'
    ).order_by(Service.display_order.asc()).all()
    
    return jsonify({
        'success': True,
        'services': [service.to_dict() for service in services_list]
    })


@main_bp.route('/api/testimonials')
def api_testimonials():
    """
    API endpoint to get testimonials
    
    Returns:
        JSON response with testimonials data
    """
    testimonials_list = db.session.query(Testimonial).filter_by(
        status='active',
        featured=True
    ).all()
    
    return jsonify({
        'success': True,
        'testimonials': [testimonial.to_dict() for testimonial in testimonials_list]
    })
