#!/bin/bash

# Setup script for initializing the database

echo "Setting up LexLearn database..."

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Initialize database
echo "Initializing database..."
flask db init 2>/dev/null || echo "Alembic already initialized"
flask db migrate -m "Initial migration"
flask db upgrade

# Seed database
echo "Seeding database with sample data..."
python seed_data.py

echo "Database setup complete!"
echo "You can now run the server with: python run.py"

