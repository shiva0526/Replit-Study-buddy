from sqlalchemy import Column, Integer, String, Date, Text, ForeignKey, JSON
from sqlalchemy.orm import relationship
from app.database import Base

class StudyPlan(Base):
    __tablename__ = "study_plans"
    
    id = Column(Integer, primary_key=True, index=True)
    subject = Column(String, index=True)
    exam_date = Column(Date)
    daily_study_time = Column(Integer)  # in minutes
    session_length = Column(Integer)    # in minutes
    notes = Column(Text, nullable=True)
    
    # Relationship
    daily_sessions = relationship("DailySession", back_populates="plan", cascade="all, delete-orphan")

class DailySession(Base):
    __tablename__ = "daily_sessions"
    
    id = Column(Integer, primary_key=True, index=True)
    plan_id = Column(Integer, ForeignKey("study_plans.id"))
    date = Column(Date, index=True)
    topic_title = Column(String)
    topic_summary = Column(Text)
    
    # Store complex data as JSON
    learning_objectives = Column(JSON) # List of strings
    youtube_links = Column(JSON, nullable=True) # List of video dicts
    quiz_data = Column(JSON, nullable=True)     # List of quiz question dicts
    
    # Relationship
    plan = relationship("StudyPlan", back_populates="daily_sessions")