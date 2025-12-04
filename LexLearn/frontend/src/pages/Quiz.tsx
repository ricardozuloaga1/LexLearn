import React, { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { modulesApi, attemptsApi } from '../api';
import { Question, Answer } from '../types';
import './Quiz.css';

const Quiz: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const [questions, setQuestions] = useState<Question[]>([]);
  const [answers, setAnswers] = useState<Record<string, string | number[]>>({});
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);
  const [results, setResults] = useState<Answer[] | null>(null);
  const [attemptId, setAttemptId] = useState<string | null>(null);
  const [error, setError] = useState('');

  useEffect(() => {
    if (!id) return;

    const initializeQuiz = async () => {
      try {
        // Start attempt
        const attempt = await attemptsApi.startAttempt(id);
        setAttemptId(attempt.id);

        // Load questions
        const questionsData = await modulesApi.getModuleQuestions(id);
        setQuestions(questionsData);
      } catch (err: any) {
        setError(err.response?.data?.error || 'Failed to initialize quiz');
      } finally {
        setLoading(false);
      }
    };

    initializeQuiz();
  }, [id]);

  const handleAnswerChange = (questionId: string, value: string | number) => {
    setAnswers((prev) => {
      const question = questions.find((q) => q.id === questionId);
      if (question?.type === 'mcq') {
        // For MCQ, store as array of selected indices
        const current = (prev[questionId] as number[]) || [];
        const index = value as number;
        if (current.includes(index)) {
          return { ...prev, [questionId]: current.filter((i) => i !== index) };
        } else {
          return { ...prev, [questionId]: [...current, index] };
        }
      } else {
        // Free-text questions should always store a string value
        return { ...prev, [questionId]: String(value) };
      }
    });
  };

  const handleSubmit = async () => {
    if (!attemptId) return;

    // Check all questions answered
    const unanswered = questions.filter((q) => !answers[q.id]);
    if (unanswered.length > 0) {
      if (!window.confirm(`You have ${unanswered.length} unanswered questions. Submit anyway?`)) {
        return;
      }
    }

    setSubmitting(true);
    setError('');

    try {
      const answersArray = questions.map((q) => ({
        question_id: q.id,
        user_response: answers[q.id] || (q.type === 'mcq' ? [] : ''),
      }));

      const submission = await attemptsApi.submitAttempt(attemptId, answersArray);
      setResults(submission.answers);
    } catch (err: any) {
      setError(err.response?.data?.error || 'Failed to submit quiz');
    } finally {
      setSubmitting(false);
    }
  };

  const getCorrectnessIcon = (isCorrect?: string) => {
    switch (isCorrect) {
      case 'correct':
        return '✓';
      case 'partial':
        return '~';
      case 'incorrect':
        return '✗';
      default:
        return '';
    }
  };

  const getCorrectnessClass = (isCorrect?: string) => {
    switch (isCorrect) {
      case 'correct':
        return 'correct';
      case 'partial':
        return 'partial';
      case 'incorrect':
        return 'incorrect';
      default:
        return '';
    }
  };

  if (loading) {
    return <div className="loading">Loading quiz...</div>;
  }

  if (error && !results) {
    return <div className="error">{error}</div>;
  }

  if (results) {
    // Show results
    const totalScore = results.reduce((sum, r) => sum + (r.score || 0), 0) / results.length * 100;

    return (
      <div className="quiz-results">
        <h1>Quiz Results</h1>
        <div className="score-summary">
          <div className="score-circle">
            <span className="score-value">{Math.round(totalScore)}%</span>
          </div>
          <p className="score-label">Overall Score</p>
        </div>

        <div className="results-list">
          {results.map((result, index) => (
            <div key={result.question_id} className={`result-item ${getCorrectnessClass(result.is_correct)}`}>
              <div className="result-header">
                <span className="question-number">Question {index + 1}</span>
                <span className={`correctness-badge ${getCorrectnessClass(result.is_correct)}`}>
                  {getCorrectnessIcon(result.is_correct)}
                </span>
              </div>
              <div className="result-question">{result.question_prompt}</div>
              <div className="result-answer">
                <strong>Your answer:</strong>
                <div className="answer-text">
                  {Array.isArray(result.user_response)
                    ? result.user_response.map((idx: number) => result.options?.[idx]).join(', ')
                    : result.user_response}
                </div>
              </div>
              {result.reference_answer && (
                <div className="result-reference">
                  <strong>Reference answer:</strong>
                  <div className="answer-text">{result.reference_answer}</div>
                </div>
              )}
              {result.correct_options && (
                <div className="result-reference">
                  <strong>Correct answer:</strong>
                  <div className="answer-text">{result.correct_options.join(', ')}</div>
                </div>
              )}
              {result.explanation && (
                <div className="result-explanation">
                  <strong>Explanation:</strong>
                  <div className="explanation-text">{result.explanation}</div>
                </div>
              )}
              {result.score !== undefined && (
                <div className="result-score">Score: {Math.round(result.score * 100)}%</div>
              )}
            </div>
          ))}
        </div>

        <div className="results-actions">
          <button onClick={() => navigate(`/modules/${id}`)} className="action-button">
            Back to Module
          </button>
          <button onClick={() => navigate('/modules')} className="action-button">
            Back to Modules
          </button>
          <button
            onClick={() => {
              setResults(null);
              setAnswers({});
              setError('');
              window.location.reload();
            }}
            className="action-button primary"
          >
            Retake Quiz
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="quiz">
      <button onClick={() => navigate(`/modules/${id}`)} className="back-button">
        ← Back to Module
      </button>
      <h1>Quiz</h1>
      <div className="questions-list">
        {questions.map((question, index) => (
          <div key={question.id} className="question-card">
            <div className="question-header">
              <span className="question-number">Question {index + 1}</span>
              {question.difficulty && (
                <span className={`difficulty-badge ${question.difficulty}`}>
                  {question.difficulty}
                </span>
              )}
            </div>
            <div className="question-prompt">{question.prompt}</div>

            {question.type === 'mcq' && question.options ? (
              <div className="options-list">
                {question.options.map((option, optIndex) => {
                  const selected = (answers[question.id] as number[]) || [];
                  return (
                    <label key={optIndex} className="option-label">
                      <input
                        type="checkbox"
                        checked={selected.includes(optIndex)}
                        onChange={() => handleAnswerChange(question.id, optIndex)}
                      />
                      <span>{option}</span>
                    </label>
                  );
                })}
              </div>
            ) : (
              <textarea
                className="free-text-input"
                value={(answers[question.id] as string) || ''}
                onChange={(e) => handleAnswerChange(question.id, e.target.value)}
                placeholder="Type your answer here..."
                rows={5}
              />
            )}
          </div>
        ))}
      </div>

      {error && <div className="error-message">{error}</div>}

      <div className="quiz-actions">
        <button
          onClick={handleSubmit}
          disabled={submitting}
          className="submit-button"
        >
          {submitting ? 'Submitting...' : 'Submit Quiz'}
        </button>
      </div>
    </div>
  );
};

export default Quiz;

