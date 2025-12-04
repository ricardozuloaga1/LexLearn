# LexLearn Project Structure

## Overview
This document describes the complete file and folder structure of the LexLearn application.

## Root Directory
```
LexLearn/
├── backend/              # Flask backend application
├── frontend/             # React frontend application
├── docker-compose.yml     # Docker Compose configuration
├── README.md             # Main project documentation
├── .gitignore           # Git ignore rules
└── PROJECT_STRUCTURE.md  # This file
```

## Backend Structure (`/backend`)

```
backend/
├── app/                  # Main application package
│   ├── __init__.py      # Flask app factory
│   ├── models.py        # SQLAlchemy database models
│   ├── routes/          # API route handlers
│   │   ├── __init__.py
│   │   ├── auth.py      # Authentication routes
│   │   ├── modules.py   # Module-related routes
│   │   └── attempts.py  # Quiz attempt routes
│   ├── services/        # Business logic services
│   │   ├── __init__.py
│   │   └── ai_grading.py # AI grading service
│   └── utils/           # Utility functions
│       ├── __init__.py
│       └── auth.py      # Password hashing utilities
├── migrations/          # Alembic database migrations
│   ├── env.py           # Migration environment
│   ├── script.py.mako   # Migration template
│   └── versions/        # Migration version files
├── alembic.ini          # Alembic configuration
├── config.py            # Application configuration
├── requirements.txt     # Python dependencies
├── run.py               # Application entry point
├── seed_data.py         # Database seeding script
├── setup_db.sh          # Database setup script
├── Dockerfile           # Backend Docker image
├── .flaskenv            # Flask environment variables
└── task.md              # Implementation task checklist
```

### Key Backend Files

- **`app/__init__.py`**: Creates and configures the Flask application
- **`app/models.py`**: Defines User, Module, Question, Attempt, and Answer models
- **`app/routes/auth.py`**: Handles registration, login, and user info
- **`app/routes/modules.py`**: Handles module listing and details
- **`app/routes/attempts.py`**: Handles quiz attempts and grading
- **`app/services/ai_grading.py`**: Integrates with OpenAI API for free-text grading
- **`config.py`**: Environment-based configuration (dev, prod, test)
- **`seed_data.py`**: Populates database with sample energy trading modules

## Frontend Structure (`/frontend`)

```
frontend/
├── public/
│   └── index.html       # HTML template
├── src/
│   ├── api/            # API client modules
│   │   ├── client.ts   # Axios-based API client
│   │   ├── auth.ts     # Authentication API calls
│   │   ├── modules.ts  # Module API calls
│   │   ├── attempts.ts # Attempt API calls
│   │   └── index.ts    # API exports
│   ├── components/     # Reusable React components
│   │   ├── NavBar.tsx  # Navigation bar
│   │   ├── NavBar.css
│   │   └── ProtectedRoute.tsx # Route protection
│   ├── contexts/       # React contexts
│   │   └── AuthContext.tsx # Authentication context
│   ├── pages/          # Page components
│   │   ├── Login.tsx   # Login page
│   │   ├── Register.tsx # Registration page
│   │   ├── ModuleList.tsx # Module listing page
│   │   ├── ModuleList.css
│   │   ├── ModuleDetail.tsx # Module reading view
│   │   ├── ModuleDetail.css
│   │   ├── Quiz.tsx    # Quiz taking page
│   │   ├── Quiz.css
│   │   └── Auth.css    # Shared auth styles
│   ├── types/          # TypeScript type definitions
│   │   └── index.ts    # Type exports
│   ├── App.tsx         # Main app component
│   ├── App.css         # App styles
│   ├── index.tsx       # React entry point
│   └── index.css       # Global styles
├── package.json        # Node dependencies
├── tsconfig.json       # TypeScript configuration
├── Dockerfile          # Frontend Docker image
└── .env.example        # Environment variables example
```

### Key Frontend Files

- **`src/App.tsx`**: Main application component with routing
- **`src/contexts/AuthContext.tsx`**: Manages authentication state
- **`src/api/client.ts`**: Centralized API client with auth headers
- **`src/pages/ModuleList.tsx`**: Displays all learning modules
- **`src/pages/ModuleDetail.tsx`**: Shows reading content with timer
- **`src/pages/Quiz.tsx`**: Quiz interface and results display
- **`src/types/index.ts`**: TypeScript interfaces for all data models

## Database Models

### User
- `id` (UUID)
- `email` (unique)
- `password_hash`
- `created_at`

### Module
- `id` (UUID)
- `title`
- `slug` (unique)
- `short_description`
- `long_description`
- `reading_content` (markdown/HTML)
- `order` (int)

### Question
- `id` (UUID)
- `module_id` (FK)
- `type` ('mcq' or 'free_text')
- `prompt`
- `options` (JSON array for MCQ)
- `correct_option_indices` (JSON array for MCQ)
- `reference_answer` (for free_text)
- `explanation`
- `difficulty` ('basic', 'intermediate', 'advanced')
- `order` (int)

### Attempt
- `id` (UUID)
- `user_id` (FK)
- `module_id` (FK)
- `started_at`
- `completed_at`
- `score_percentage`
- `ai_feedback_summary`

### Answer
- `id` (UUID)
- `attempt_id` (FK)
- `question_id` (FK)
- `user_response` (text or JSON)
- `is_correct` ('correct', 'partial', 'incorrect')
- `ai_score` (0.0 to 1.0)
- `ai_explanation`
- `created_at`

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/me` - Get current user (protected)

### Modules
- `GET /api/modules` - List all modules with progress (protected)
- `GET /api/modules/<id>` - Get module details (protected)
- `GET /api/modules/<id>/questions` - Get module questions (protected)

### Attempts
- `POST /api/modules/<id>/attempts` - Start new quiz attempt (protected)
- `POST /api/attempts/<id>/submit` - Submit quiz answers (protected)
- `GET /api/attempts/<id>` - Get attempt results (protected)
- `GET /api/modules/<id>/attempts/latest` - Get latest attempt (protected)

## Environment Variables

### Backend (.env)
- `FLASK_APP=run.py`
- `FLASK_ENV=development`
- `SECRET_KEY` - Flask secret key
- `DATABASE_URL` - Database connection string
- `JWT_SECRET_KEY` - JWT signing key
- `OPENAI_API_KEY` - OpenAI API key for grading
- `CORS_ORIGINS` - Comma-separated allowed origins

### Frontend (.env)
- `REACT_APP_API_URL` - Backend API URL (default: http://localhost:5000/api)

## Getting Started

1. **Backend Setup**:
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   cp .env.example .env  # Edit with your values
   ./setup_db.sh
   python run.py
   ```

2. **Frontend Setup**:
   ```bash
   cd frontend
   npm install
   cp .env.example .env  # Edit if needed
   npm start
   ```

3. **Docker Setup** (Alternative):
   ```bash
   docker-compose up
   ```

## Next Steps

See `backend/task.md` for the implementation checklist. The backend is complete; the frontend needs to be tested and potentially adjusted based on API responses.

