# LexLearn – Energy Trading Counsel Tutor

Capstone Learning App – Task Plan

## Phase 0 – Planning & Setup

- [x] Confirm tech stack: React + TypeScript (frontend), Flask + Python (backend), Postgres or SQLite.
- [x] Create repo structure:
  - [x] `/backend` for Flask app
  - [x] `/frontend` for React app
- [x] Set up basic tooling:
  - [x] Python venv + requirements.txt
  - [x] Node + package.json
  - [x] Prettier/ESLint for frontend, Black/Flake8 for backend

---

## Phase 1 – Backend Skeleton (Flask)

- [x] Initialize Flask app (`backend/app.py` or `backend/main.py`).
- [x] Configure basic routes and JSON responses.
- [x] Add config for environments (dev, prod).
- [x] Set up database:
  - [x] Choose ORM (SQLAlchemy).
  - [x] Define models:
    - [x] User
    - [x] Module
    - [x] Question
    - [x] Attempt
    - [x] Answer
  - [x] Create migration scripts (e.g., Alembic).
- [x] Implement auth:
  - [x] Registration endpoint
  - [x] Login endpoint
  - [x] Auth middleware/JWT verification

---

## Phase 2 – Content Model & Seeding

- [x] Define schema for modules & questions (aligned with models).
- [x] Create initial seed script:
  - [x] Reads JSON/fixture file with:
    - Module metadata
    - Reading content
    - Questions (type, options, correct answers, reference answers)
  - [x] Inserts into DB.
- [x] Seed at least:
  - [x] 3–5 modules
  - [x] 5–10 questions per module (mix of MCQ + free-text)

---

## Phase 3 – AI Grading Service

- [x] Create `ai_grading.py` or similar module.
- [x] Implement wrapper around LLM API:
  - [x] Function: `grade_answer(question_prompt, reference_answer, user_answer) -> { classification, score, explanation }`
  - [x] Design prompt template for grading with system + user message.
- [x] Add caching strategy:
  - [x] Store graded results in Answer table
  - [x] If same user_answer for same question exists, reuse stored grading.
- [x] Add error handling:
  - [x] Retry logic for transient errors
  - [x] Fallback result if API fails

---

## Phase 4 – Quiz & Attempt Logic (Backend)

- [x] Implement endpoint: `POST /api/modules/<module_id>/attempts`
  - [x] Create Attempt row with `started_at`.
- [x] Implement endpoint: `POST /api/attempts/<attempt_id>/submit`
  - [x] Validate request body (answers).
  - [x] Grade MCQs locally.
  - [x] Call AI Grading Service for free-text questions.
  - [x] Insert Answer rows.
  - [x] Compute total score.
  - [x] Update Attempt with `completed_at` and `score_percentage`.
- [x] Implement endpoint: `GET /api/attempts/<attempt_id>`
  - [x] Return full attempt data including per-question outcomes.
- [x] Implement endpoint: `GET /api/modules/<module_id>/attempts/latest`
  - [x] Return last attempt summary.

---

## Phase 5 – Frontend – Basic Layout & Routing

- [ ] Initialize React app with TypeScript.
- [ ] Set up routing (React Router):
  - [ ] `/login`
  - [ ] `/register`
  - [ ] `/modules`
  - [ ] `/modules/:id`
  - [ ] `/modules/:id/quiz`
- [ ] Create basic layout components:
  - [ ] NavBar with login/logout and user info
  - [ ] Container layout

---

## Phase 6 – Frontend – Auth & API Client

- [ ] Create API client (`/src/api/client.ts`):
  - [ ] Generic `GET`, `POST` helpers including auth header.
- [ ] Implement login/register pages:
  - [ ] Forms with validation
  - [ ] Store JWT token in memory (or localStorage) securely
  - [ ] Redirect to `/modules` on success

---

## Phase 7 – Frontend – Module List & Detail

- [ ] Module List Page:
  - [ ] Fetch `/api/modules`
  - [ ] Display cards with:
    - Title
    - Description
    - Status
    - Estimated reading time
  - [ ] Click → Module Detail
- [ ] Module Detail Page:
  - [ ] Fetch `/api/modules/:id`
  - [ ] Render `reading_content` (Markdown or HTML)
  - [ ] Show estimated reading time badge
  - [ ] Implement timer:
    - [ ] Start/stop button
    - [ ] Display elapsed time
  - [ ] "Start Quiz" button → `/modules/:id/quiz`

---

## Phase 8 – Frontend – Quiz UI & Feedback

- [ ] Quiz Page:
  - [ ] Fetch questions for module
  - [ ] Render:
    - [ ] MCQ questions with radio buttons
    - [ ] Free-text questions with textareas
  - [ ] "Submit Quiz" button
  - [ ] On submit:
    - [ ] POST answers to `/api/attempts/:attempt_id/submit`
    - [ ] Show loading indicator while grading (AI call in progress)
- [ ] Results View:
  - [ ] Show per question:
    - [ ] User answer
    - [ ] Correct answer
    - [ ] Correctness indicator (✓ / ✗ / ~)
    - [ ] Explanation
  - [ ] Show overall score
  - [ ] Include "Retake quiz" button
  - [ ] Include "Back to modules" button

---

## Phase 9 – Progress & Dashboard

- [ ] Dashboard view (`/modules` enhanced):
  - [ ] Display per module:
    - [ ] Status
    - [ ] Best score
    - [ ] Last attempt date
- [ ] Logic to map scores → status:
  - [ ] Not started
  - [ ] In progress (< threshold)
  - [ ] Completed (>= threshold)

---

## Phase 10 – Testing & Polish

- [ ] Write unit tests for:
  - [ ] AI grading wrapper (mock API responses)
  - [ ] Quiz grading logic
- [ ] Manual UX testing:
  - [ ] Full flow: register → modules → read → quiz → see feedback
- [ ] Improve UI:
  - [ ] Spacing, typography, responsive layout
  - [ ] Clear error and loading states

---

## Phase 11 – Deployment (Optional for Capstone)

- [ ] Containerize backend (Dockerfile).
- [ ] Build frontend for production.
- [ ] Deploy to a PaaS (Render, Railway, etc.) or simple VPS.
- [ ] Configure environment variables for:
  - [ ] DB URL
  - [ ] AI API keys
  - [ ] JWT secret

