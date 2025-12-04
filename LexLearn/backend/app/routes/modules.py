"""
Module routes
"""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import Module, Question, Attempt, User

modules_bp = Blueprint('modules', __name__)


@modules_bp.route('', methods=['GET'])
@jwt_required()
def list_modules():
    """List all modules with user progress"""
    user_id = get_jwt_identity()
    modules = Module.query.order_by(Module.order).all()
    
    result = []
    for module in modules:
        # Get user's attempts for this module
        attempts = Attempt.query.filter_by(
            user_id=user_id,
            module_id=module.id
        ).order_by(Attempt.started_at.desc()).all()
        
        # Determine status
        status = 'not_started'
        best_score = None
        last_attempt_date = None
        
        if attempts:
            last_attempt = attempts[0]
            last_attempt_date = last_attempt.started_at.isoformat()
            scores = [a.score_percentage for a in attempts if a.score_percentage is not None]
            best_score = max(scores) if scores else None
            
            if best_score and best_score >= 0.8:
                status = 'completed'
            else:
                status = 'in_progress'
        
        result.append({
            'id': module.id,
            'title': module.title,
            'slug': module.slug,
            'short_description': module.short_description,
            'estimated_reading_time': module.calculate_reading_time(),
            'status': status,
            'best_score': best_score,
            'last_attempt_date': last_attempt_date,
            'order': module.order
        })
    
    return jsonify(result), 200


@modules_bp.route('/<module_id>', methods=['GET'])
@jwt_required()
def get_module(module_id):
    """Get module details"""
    module = Module.query.get_or_404(module_id)
    
    return jsonify({
        'id': module.id,
        'title': module.title,
        'slug': module.slug,
        'short_description': module.short_description,
        'long_description': module.long_description,
        'reading_content': module.reading_content,
        'estimated_reading_time': module.calculate_reading_time(),
        'order': module.order
    }), 200


@modules_bp.route('/<module_id>/questions', methods=['GET'])
@jwt_required()
def get_module_questions(module_id):
    """Get all questions for a module"""
    module = Module.query.get_or_404(module_id)
    questions = Question.query.filter_by(module_id=module_id).order_by(Question.order).all()
    
    result = []
    for q in questions:
        question_data = {
            'id': q.id,
            'type': q.type,
            'prompt': q.prompt,
            'order': q.order,
            'difficulty': q.difficulty
        }
        
        if q.type == 'mcq':
            question_data['options'] = q.options
            # Don't expose correct answers before submission
            question_data['correct_option_indices'] = None
        else:
            # Don't expose reference answer before submission
            question_data['reference_answer'] = None
        
        result.append(question_data)
    
    return jsonify(result), 200


@modules_bp.route('/<module_id>/attempts', methods=['POST'])
@jwt_required()
def start_attempt(module_id):
    """Start a new quiz attempt"""
    from app.models import Attempt
    user_id = get_jwt_identity()
    module = Module.query.get_or_404(module_id)
    
    # Create new attempt
    attempt = Attempt(
        user_id=user_id,
        module_id=module_id
    )
    
    db.session.add(attempt)
    db.session.commit()
    
    return jsonify({
        'id': attempt.id,
        'module_id': attempt.module_id,
        'started_at': attempt.started_at.isoformat()
    }), 201


@modules_bp.route('/<module_id>/attempts/latest', methods=['GET'])
@jwt_required()
def get_latest_attempt(module_id):
    """Get the latest attempt for a module"""
    from app.models import Attempt
    user_id = get_jwt_identity()
    module = Module.query.get_or_404(module_id)
    
    attempt = Attempt.query.filter_by(
        user_id=user_id,
        module_id=module_id
    ).order_by(Attempt.started_at.desc()).first()
    
    if not attempt:
        return jsonify({'error': 'No attempts found'}), 404
    
    return jsonify({
        'id': attempt.id,
        'module_id': attempt.module_id,
        'started_at': attempt.started_at.isoformat(),
        'completed_at': attempt.completed_at.isoformat() if attempt.completed_at else None,
        'score_percentage': attempt.score_percentage
    }), 200

