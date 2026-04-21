"""
Project model for construction projects
"""

from datetime import datetime, date
from app.models import Base
from sqlalchemy import Column, Integer, String, Text, Date, Enum, DateTime


class Project(Base):
    """Project model for construction projects (current and completed)"""
    
    __tablename__ = 'projects'
    
    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    description = Column(Text)
    category = Column(Enum('current', 'completed', name='project_category'), 
                      nullable=False, default='current', index=True)
    client = Column(String(100))
    location = Column(String(200))
    start_date = Column(Date)
    completion_date = Column(Date)
    image = Column(String(255))
    status = Column(Enum('active', 'inactive', name='project_status'), 
                   default='active', nullable=False, index=True)
    display_order = Column(Integer, default=0, index=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    def __repr__(self):
        return f'<Project {self.title}>'
    
    def to_dict(self):
        """Convert project object to dictionary"""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'category': self.category,
            'client': self.client,
            'location': self.location,
            'start_date': self.start_date.isoformat() if self.start_date else None,
            'completion_date': self.completion_date.isoformat() if self.completion_date else None,
            'image': self.image,
            'status': self.status,
            'display_order': self.display_order,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
