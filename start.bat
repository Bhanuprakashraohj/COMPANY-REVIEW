@echo off
echo Starting Company Reviews Application...
echo.

echo Starting Backend (FastAPI)...
start "Backend" cmd /k "cd /d \"%~dp0\" && set DATABASE_URL=sqlite:///company_reviews.db && python -m backend.main"

echo Waiting for backend to start...
timeout /t 3 /nobreak >nul

echo Starting Frontend (React)...
start "Frontend" cmd /k "cd /d \"%~dp0companyreviews\" && set PATH=C:\Program Files\nodejs;%%PATH%% && npm run dev"

echo.
echo Both services are starting...
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo.
echo Opening application in browser...
timeout /t 5 /nobreak >nul
start http://localhost:3000

echo Application started! Services are running in background.
echo Keep this window open to maintain services.
echo Press Ctrl+C to stop all services.

:loop
timeout /t 10 /nobreak >nul
goto loop
