import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { modulesApi } from '../api/modules';
import { Module } from '../types';
import './ModuleList.css';

const ModuleList: React.FC = () => {
  const [modules, setModules] = useState<Module[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    const fetchModules = async () => {
      try {
        const data = await modulesApi.listModules();
        setModules(data);
      } catch (err: any) {
        setError(err.response?.data?.error || 'Failed to load modules');
      } finally {
        setLoading(false);
      }
    };

    fetchModules();
  }, []);

  const getStatusBadge = (status?: string) => {
    switch (status) {
      case 'completed':
        return <span className="badge badge-success">Completed</span>;
      case 'in_progress':
        return <span className="badge badge-warning">In Progress</span>;
      default:
        return <span className="badge badge-default">Not Started</span>;
    }
  };

  if (loading) {
    return <div className="loading">Loading modules...</div>;
  }

  if (error) {
    return <div className="error">{error}</div>;
  }

  return (
    <div className="module-list">
      <h1>Learning Modules</h1>
      <div className="modules-grid">
        {modules.map((module) => (
          <Link key={module.id} to={`/modules/${module.id}`} className="module-card">
            <h2>{module.title}</h2>
            <p className="module-description">{module.short_description}</p>
            <div className="module-meta">
              <span className="reading-time">
                ⏱️ {module.estimated_reading_time} min read
              </span>
              {getStatusBadge(module.status)}
            </div>
            {module.best_score !== null && module.best_score !== undefined && (
              <div className="module-score">
                Best Score: {Math.round(module.best_score)}%
              </div>
            )}
          </Link>
        ))}
      </div>
    </div>
  );
};

export default ModuleList;

