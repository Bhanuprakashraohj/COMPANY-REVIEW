Write-Host "Starting Company Reviews Application..." -ForegroundColor Green
Write-Host ""

Write-Host "Starting Backend (FastAPI)..." -ForegroundColor Blue
$env:DATABASE_URL = "sqlite:///company_reviews.db"
Start-Process -FilePath "cmd" -ArgumentList "/k", "cd /d `"$PSScriptRoot`" && python -m backend.main" -WindowStyle Normal

Write-Host "Waiting for backend to start..."
Start-Sleep -Seconds 3

Write-Host "Starting Frontend (React)..." -ForegroundColor Blue
$env:PATH = "C:\Program Files\nodejs;" + $env:PATH
Start-Process -FilePath "cmd" -ArgumentList "/k", "cd /d `"$PSScriptRoot\companyreviews`" && npm run dev" -WindowStyle Normal

Write-Host ""
Write-Host "Both services are starting..." -ForegroundColor Green
Write-Host "Backend: http://localhost:8000"
Write-Host "Frontend: http://localhost:3000"
Write-Host ""

Write-Host "Opening application in browser..."
Start-Sleep -Seconds 5
Start-Process "http://localhost:3000"

Write-Host "Application started! Services are running in separate windows." -ForegroundColor Green
Write-Host "Keep those windows open to maintain services."
Write-Host "Press any key to exit this script..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
