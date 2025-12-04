// Type definitions for the application

export interface User {
  id: string;
  email: string;
  created_at?: string;
}

export interface Module {
  id: string;
  title: string;
  slug: string;
  short_description: string;
  long_description?: string;
  reading_content: string;
  estimated_reading_time: number;
  status?: 'not_started' | 'in_progress' | 'completed';
  best_score?: number;
  last_attempt_date?: string;
  order: number;
}

export interface Question {
  id: string;
  type: 'mcq' | 'free_text';
  prompt: string;
  options?: string[];
  correct_option_indices?: number[];
  reference_answer?: string;
  explanation?: string;
  difficulty?: 'basic' | 'intermediate' | 'advanced';
  order: number;
}

export interface Attempt {
  id: string;
  module_id: string;
  started_at: string;
  completed_at?: string;
  score_percentage?: number;
}

export interface Answer {
  question_id: string;
  question_prompt: string;
  question_type: 'mcq' | 'free_text';
  user_response: string | number[];
  is_correct?: 'correct' | 'partial' | 'incorrect';
  score?: number;
  explanation?: string;
  correct_options?: string[];
  options?: string[];
  reference_answer?: string;
}

export interface QuizSubmission {
  attempt_id: string;
  score_percentage: number;
  total_questions: number;
  answers: Answer[];
}

export interface AuthResponse {
  access_token: string;
  user: User;
}

