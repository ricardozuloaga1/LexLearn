import { apiClient } from './client';
import { Module, Question } from '../types';

export const modulesApi = {
  listModules: async (): Promise<Module[]> => {
    return apiClient.get<Module[]>('/modules');
  },

  getModule: async (moduleId: string): Promise<Module> => {
    return apiClient.get<Module>(`/modules/${moduleId}`);
  },

  getModuleQuestions: async (moduleId: string): Promise<Question[]> => {
    return apiClient.get<Question[]>(`/modules/${moduleId}/questions`);
  },
};

