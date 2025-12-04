"""
Attempt routes - Quiz submission and grading
"""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime
from app import db
from app.models import Module, Question, Attempt, Answer
from app.services.ai_grading import grade_answer, grade_mcq_answer
import json

attempts_bp = Blueprint('attempts', __name__)


@attempts_bp.route('/modules/<module_id>/attempts', methods=['POST'])
@jwt_required()
def start_attempt(module_id):
    """Start a new quiz attempt"""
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


@attempts_bp.route('/<attempt_id>/submit', methods=['POST'])
@jwt_required()
def submit_attempt(attempt_id):
    """Submit quiz answers and get graded results"""
    user_id = get_jwt_identity()
    attempt = Attempt.query.get_or_404(attempt_id)
    
    # Verify ownership
    if attempt.user_id != user_id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    # Verify attempt not already completed
    if attempt.completed_at:
        return jsonify({'error': 'Attempt already completed'}), 400
    
    data = request.get_json()
    if not data or 'answers' not in data:
        return jsonify({'error': 'Answers array is required'}), 400
    
    answers_data = data['answers']
    question_ids = [a['question_id'] for a in answers_data]
    questions = {q.id: q for q in Question.query.filter(Question.id.in_(question_ids)).all()}
    
    total_score = 0.0
    total_questions = len(answers_data)
    answer_records = []
    
    # Grade each answer
    for answer_data in answers_data:
        question_id = answer_data['question_id']
        user_response = answer_data['user_response']
        question = questions.get(question_id)
        
        if not question:
            continue
        
        # Create answer record
        answer_record = Answer(
            attempt_id=attempt_id,
            question_id=question_id,
            user_response=json.dumps(user_response) if isinstance(user_response, (list, dict)) else str(user_response)
        )
        
        # Grade based on question type
        if question.type == 'mcq':
            # Parse user response (should be array of indices)
            selected_indices = user_response if isinstance(user_response, list) else [user_response]
            correct_indices = question.correct_option_indices or []
            
            grading_result = grade_mcq_answer(selected_indices, correct_indices)
            answer_record.is_correct = grading_result['classification']
            answer_record.ai_score = grading_result['score']
            answer_record.ai_explanation = grading_result['explanation']
        
        elif question.type == 'free_text':
            # Use AI grading
            grading_result = grade_answer(
                question_prompt=question.prompt,
                reference_answer=question.reference_answer or '',
                user_answer=str(user_response),
                question_id=question_id
            )
            answer_record.is_correct = grading_result['classification']
            answer_record.ai_score = grading_result['score']
            answer_record.ai_explanation = grading_result['explanation']
        
        total_score += answer_record.ai_score or 0.0
        answer_records.append(answer_record)
    
    # Calculate percentage score
    score_percentage = (total_score / total_questions * 100) if total_questions > 0 else 0.0
    
    # Update attempt
    attempt.completed_at = datetime.utcnow()
    attempt.score_percentage = score_percentage
    
    # Save all answers
    db.session.add_all(answer_records)
    db.session.commit()
    
    # Return detailed results
    results = []
    for answer_record in answer_records:
        question = questions[answer_record.question_id]
        result_item = {
            'question_id': answer_record.question_id,
            'question_prompt': question.prompt,
            'question_type': question.type,
            'user_response': json.loads(answer_record.user_response) if answer_record.user_response.startswith('[') or answer_record.user_response.startswith('{') else answer_record.user_response,
            'is_correct': answer_record.is_correct,
            'score': answer_record.ai_score,
            'explanation': answer_record.ai_explanation
        }
        
        # Include correct answer
        if question.type == 'mcq':
            result_item['correct_options'] = [question.options[i] for i in (question.correct_option_indices or [])]
            result_item['options'] = question.options
        else:
            result_item['reference_answer'] = question.reference_answer
        
        results.append(result_item)
    
    return jsonify({
        'attempt_id': attempt.id,
        'score_percentage': score_percentage,
        'total_questions': total_questions,
        'answers': results
    }), 200


@attempts_bp.route('/<attempt_id>', methods=['GET'])
@jwt_required()
def get_attempt(attempt_id):
    """Get attempt details with all answers"""
    user_id = get_jwt_identity()
    attempt = Attempt.query.get_or_404(attempt_id)
    
    # Verify ownership
    if attempt.user_id != user_id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    answers = Answer.query.filter_by(attempt_id=attempt_id).all()
    questions = {q.id: q for q in Question.query.filter(Question.id.in_([a.question_id for a in answers])).all()}
    
    results = []
    for answer in answers:
        question = questions.get(answer.question_id)
        if not question:
            continue
        
        result_item = {
            'question_id': answer.question_id,
            'question_prompt': question.prompt,
            'question_type': question.type,
            'user_response': json.loads(answer.user_response) if answer.user_response.startswith('[') or answer.user_response.startswith('{') else answer.user_response,
            'is_correct': answer.is_correct,
            'score': answer.ai_score,
            'explanation': answer.ai_explanation
        }
        
        if question.type == 'mcq':
            result_item['correct_options'] = [question.options[i] for i in (question.correct_option_indices or [])]
            result_item['options'] = question.options
        else:
            result_item['reference_answer'] = question.reference_answer
        
        results.append(result_item)
    
    return jsonify({
        'id': attempt.id,
        'module_id': attempt.module_id,
        'started_at': attempt.started_at.isoformat(),
        'completed_at': attempt.completed_at.isoformat() if attempt.completed_at else None,
        'score_percentage': attempt.score_percentage,
        'answers': results
    }), 200


@attempts_bp.route('/modules/<module_id>/attempts/latest', methods=['GET'])
@jwt_required()
def get_latest_attempt(module_id):
    """Get the latest attempt for a module"""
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

