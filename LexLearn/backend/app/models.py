from app import db
from datetime import datetime
import uuid


class User(db.Model):
    """User model"""
    __tablename__ = 'users'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    email = db.Column(db.String(255), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    attempts = db.relationship('Attempt', backref='user', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<User {self.email}>'


class Module(db.Model):
    """Module model - represents a learning module"""
    __tablename__ = 'modules'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    title = db.Column(db.String(255), nullable=False)
    slug = db.Column(db.String(255), unique=True, nullable=False, index=True)
    short_description = db.Column(db.Text)
    long_description = db.Column(db.Text)
    reading_content = db.Column(db.Text, nullable=False)  # Markdown or HTML
    order = db.Column(db.Integer, nullable=False, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    questions = db.relationship('Question', backref='module', lazy=True, cascade='all, delete-orphan')
    attempts = db.relationship('Attempt', backref='module', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Module {self.title}>'
    
    def calculate_reading_time(self, words_per_minute=200):
        """Calculate estimated reading time in minutes"""
        word_count = len(self.reading_content.split())
        return max(1, (word_count + words_per_minute - 1) // words_per_minute)


class Question(db.Model):
    """Question model - quiz questions for modules"""
    __tablename__ = 'questions'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    module_id = db.Column(db.String(36), db.ForeignKey('modules.id'), nullable=False, index=True)
    type = db.Column(db.String(20), nullable=False)  # 'mcq' or 'free_text'
    prompt = db.Column(db.Text, nullable=False)
    options = db.Column(db.JSON)  # Array of strings for MCQ
    correct_option_indices = db.Column(db.JSON)  # Array of integers for MCQ
    reference_answer = db.Column(db.Text)  # For free_text questions
    explanation = db.Column(db.Text)  # Explanation shown after grading
    difficulty = db.Column(db.String(20), default='intermediate')  # basic, intermediate, advanced
    order = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    answers = db.relationship('Answer', backref='question', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Question {self.id[:8]}...>'


class Attempt(db.Model):
    """Attempt model - represents a quiz attempt for a module"""
    __tablename__ = 'attempts'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = db.Column(db.String(36), db.ForeignKey('users.id'), nullable=False, index=True)
    module_id = db.Column(db.String(36), db.ForeignKey('modules.id'), nullable=False, index=True)
    started_at = db.Column(db.DateTime, default=datetime.utcnow)
    completed_at = db.Column(db.DateTime, nullable=True)
    score_percentage = db.Column(db.Float, nullable=True)
    ai_feedback_summary = db.Column(db.Text, nullable=True)
    
    # Relationships
    answers = db.relationship('Answer', backref='attempt', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Attempt {self.id[:8]}...>'


class Answer(db.Model):
    """Answer model - individual question answers within an attempt"""
    __tablename__ = 'answers'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    attempt_id = db.Column(db.String(36), db.ForeignKey('attempts.id'), nullable=False, index=True)
    question_id = db.Column(db.String(36), db.ForeignKey('questions.id'), nullable=False, index=True)
    user_response = db.Column(db.Text, nullable=False)  # Text or JSON array for MCQ
    is_correct = db.Column(db.String(20), nullable=True)  # 'correct', 'partial', 'incorrect'
    ai_score = db.Column(db.Float, nullable=True)  # 0.0 to 1.0
    ai_explanation = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Answer {self.id[:8]}...>'

