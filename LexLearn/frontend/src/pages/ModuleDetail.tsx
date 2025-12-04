import React, { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import ReactMarkdown from 'react-markdown';
import { modulesApi } from '../api/modules';
import { Module } from '../types';
import './ModuleDetail.css';

const ModuleDetail: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const [module, setModule] = useState<Module | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [timerActive, setTimerActive] = useState(false);
  const [elapsedTime, setElapsedTime] = useState(0);

  useEffect(() => {
    if (!id) return;

    const fetchModule = async () => {
      try {
        const data = await modulesApi.getModule(id);
        setModule(data);
      } catch (err: any) {
        setError(err.response?.data?.error || 'Failed to load module');
      } finally {
        setLoading(false);
      }
    };

    fetchModule();
  }, [id]);

  useEffect(() => {
    let interval: NodeJS.Timeout | null = null;
    if (timerActive) {
      interval = setInterval(() => {
        setElapsedTime((prev) => prev + 1);
      }, 1000);
    }
    return () => {
      if (interval) clearInterval(interval);
    };
  }, [timerActive]);

  const formatTime = (seconds: number) => {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins}:${secs.toString().padStart(2, '0')}`;
  };

  const handleStartQuiz = () => {
    navigate(`/modules/${id}/quiz`);
  };

  if (loading) {
    return <div className="loading">Loading module...</div>;
  }

  if (error || !module) {
    return <div className="error">{error || 'Module not found'}</div>;
  }

  return (
    <div className="module-detail">
      <button onClick={() => navigate('/modules')} className="back-button">
        ← Back to Modules
      </button>
      <div className="module-header">
        <h1>{module.title}</h1>
        <div className="module-info">
          <span className="reading-time-badge">
            ⏱️ Estimated: {module.estimated_reading_time} minutes
          </span>
          {timerActive && (
            <span className="timer-display">⏱️ {formatTime(elapsedTime)}</span>
          )}
        </div>
      </div>

      <div className="timer-controls">
        <button
          onClick={() => setTimerActive(!timerActive)}
          className="timer-button"
        >
          {timerActive ? '⏸️ Pause Timer' : '▶️ Start Timer'}
        </button>
        {elapsedTime > 0 && (
          <button
            onClick={() => {
              setTimerActive(false);
              setElapsedTime(0);
            }}
            className="timer-button timer-reset"
          >
            🔄 Reset
          </button>
        )}
      </div>

      <div className="reading-content">
        <ReactMarkdown>{module.reading_content}</ReactMarkdown>
      </div>

      <div className="module-actions">
        <button onClick={handleStartQuiz} className="quiz-button">
          Start Quiz →
        </button>
      </div>
    </div>
  );
};

export default ModuleDetail;

