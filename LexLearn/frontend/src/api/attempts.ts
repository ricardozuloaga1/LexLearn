import { apiClient } from './client';
import { Attempt, QuizSubmission } from '../types';

export interface StartAttemptResponse {
  id: string;
  module_id: string;
  started_at: string;
}

export interface SubmitAnswersRequest {
  answers: Array<{
    question_id: string;
    user_response: string | number[];
  }>;
}

export const attemptsApi = {
  startAttempt: async (moduleId: string): Promise<StartAttemptResponse> => {
    return apiClient.post<StartAttemptResponse>(`/modules/${moduleId}/attempts`);
  },

  submitAttempt: async (
    attemptId: string,
    answers: SubmitAnswersRequest['answers']
  ): Promise<QuizSubmission> => {
    return apiClient.post<QuizSubmission>(`/attempts/${attemptId}/submit`, { answers });
  },

  getAttempt: async (attemptId: string): Promise<QuizSubmission> => {
    return apiClient.get<QuizSubmission>(`/attempts/${attemptId}`);
  },

  getLatestAttempt: async (moduleId: string): Promise<Attempt> => {
    return apiClient.get<Attempt>(`/modules/${moduleId}/attempts/latest`);
  },
};

