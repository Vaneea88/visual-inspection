#!/bin/bash

# Visual Inspection Setup Script

echo "Setting up Visual Inspection Quality Control Software..."

# Create virtual environment for backend
cd backend
python3 -m venv venv
source venv/bin/activate

# Install backend dependencies
pip install -r requirements.txt

# Install frontend dependencies
cd ../frontend
npm install

echo "Setup complete!"
echo "To start the application:"
echo "1. Backend: cd backend && source venv/bin/activate && uvicorn main:app --reload"
echo "2. Frontend: cd frontend && npm start"