#!/bin/bash

echo "Starting Company Reviews Application..."
echo

echo "Starting Backend (FastAPI)..."
DATABASE_URL="sqlite:///company_reviews.db" python -m backend.main &
BACKEND_PID=$!

echo "Waiting for backend to start..."
sleep 3

echo "Starting Frontend (React)..."
cd companyreviews
npm run dev &
FRONTEND_PID=$!

echo
echo "Both services are starting..."
echo "Backend: http://localhost:8000"
echo "Frontend: http://localhost:3000"
echo
echo "Press Ctrl+C to stop both services"

# Wait for user to stop
trap "kill $BACKEND_PID $FRONTEND_PID" INT
wait
