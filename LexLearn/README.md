# LexLearn – Energy Trading Counsel Tutor

A self-paced, AI-assisted learning platform for mastering complex legal and technical domains.

## Tech Stack

- **Frontend**: React + TypeScript
- **Backend**: Flask + Python
- **Database**: PostgreSQL (SQLite for local dev)
- **AI**: OpenAI API for free-text answer grading

## Project Structure

```
LexLearn/
├── backend/          # Flask API
├── frontend/         # React app
├── README.md
└── .gitignore
```

## Getting Started

### Backend Setup

1. Navigate to backend directory:
   ```bash
   cd backend
   ```

2. Create virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. Initialize database:
   ```bash
   flask db upgrade
   python seed_data.py
   ```

6. Run the server:
   ```bash
   python run.py
   ```

### Frontend Setup

1. Navigate to frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your API URL
   ```

4. Run development server:
   ```bash
   npm start
   ```

## Features

- Module-based learning with reading materials
- Estimated reading time calculation
- Multiple choice and free-text questions
- AI-powered grading for free-text answers
- Progress tracking and score summaries
- User authentication and session management

## Development

See `backend/task.md` for detailed implementation phases and task breakdown.

