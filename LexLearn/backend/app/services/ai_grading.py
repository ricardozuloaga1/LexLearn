"""
AI Grading Service - Handles grading of free-text answers using OpenAI API.

Note: The OpenAI client is initialized lazily inside the grading function so
that importing this module does not require network/client setup. This avoids
issues when running CLI commands like `flask db migrate` or seeding the DB.
"""
import os
import json
from openai import OpenAI

_client = None


def _get_client() -> OpenAI:
    """
    Lazily construct and cache an OpenAI client.
    """
    global _client
    if _client is None:
        api_key = os.environ.get("OPENAI_API_KEY")
        # If api_key is None, the OpenAI client will fall back to env vars,
        # but we prefer to be explicit when possible.
        _client = OpenAI(api_key=api_key) if api_key else OpenAI()
    return _client


def grade_answer(question_prompt, reference_answer, user_answer, question_id=None):
    """
    Grade a free-text answer using AI.
    
    Args:
        question_prompt: The question text
        reference_answer: The correct/reference answer
        user_answer: The user's submitted answer
        question_id: Optional question ID (reserved for future caching)
    
    Returns:
        dict with keys:
            - classification: 'correct', 'partial', or 'incorrect'
            - score: float between 0.0 and 1.0
            - explanation: string explaining the grading
    """
    # Construct the grading prompt
    system_prompt = """You are an expert educational grader. Your task is to evaluate student answers 
against a reference answer. Be fair but rigorous. Consider:
- Key concepts and facts must be present
- Minor wording differences are acceptable if meaning is preserved
- Partial credit should be given for partially correct answers
- Completely wrong or irrelevant answers get no credit

Respond ONLY with a JSON object in this exact format:
{
    "classification": "correct" | "partial" | "incorrect",
    "score": 0.0 to 1.0,
    "explanation": "A brief 1-4 sentence explanation of why this grade was given"
}"""

    user_prompt = f"""Question: {question_prompt}

Reference Answer: {reference_answer}

Student Answer: {user_answer}

Grade this answer and provide your response as JSON."""

    try:
        client = _get_client()
        response = client.chat.completions.create(
            model="gpt-4o-mini",  # Using mini for cost efficiency, can upgrade to gpt-4
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.3,  # Lower temperature for more consistent grading
            response_format={"type": "json_object"}
        )
        
        result = json.loads(response.choices[0].message.content)
        
        # Validate and normalize response
        classification = result.get('classification', 'incorrect').lower()
        if classification not in ['correct', 'partial', 'incorrect']:
            classification = 'incorrect'
        
        score = float(result.get('score', 0.0))
        score = max(0.0, min(1.0, score))  # Clamp between 0 and 1
        
        explanation = result.get('explanation', 'No explanation provided.')
        
        return {
            'classification': classification,
            'score': score,
            'explanation': explanation
        }
    
    except Exception as e:
        # Fallback on error
        print(f"AI grading error: {e}")
        return {
            'classification': 'incorrect',
            'score': 0.0,
            'explanation': f'Grading service temporarily unavailable. Error: {str(e)}'
        }


def grade_mcq_answer(selected_indices, correct_indices):
    """
    Grade a multiple choice question (deterministic).
    
    Args:
        selected_indices: List of selected option indices (0-based)
        correct_indices: List of correct option indices (0-based)
    
    Returns:
        dict with classification and score
    """
    selected_set = set(selected_indices)
    correct_set = set(correct_indices)
    
    if selected_set == correct_set:
        return {
            'classification': 'correct',
            'score': 1.0,
            'explanation': 'Correct answer.'
        }
    elif len(selected_set & correct_set) > 0:
        # Partial credit if some correct options selected
        partial_score = len(selected_set & correct_set) / len(correct_set)
        return {
            'classification': 'partial',
            'score': partial_score,
            'explanation': 'Partially correct. Some correct options were selected.'
        }
    else:
        return {
            'classification': 'incorrect',
            'score': 0.0,
            'explanation': 'Incorrect answer.'
        }

