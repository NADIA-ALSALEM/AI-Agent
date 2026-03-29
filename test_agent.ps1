# Quick Start Script for AI Operations Agent
# Run this to test your agent quickly

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "AI Operations Agent - Quick Test" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if virtual environment is activated
if ($env:VIRTUAL_ENV) {
    Write-Host "[OK] Virtual environment is active" -ForegroundColor Green
} else {
    Write-Host "[WARNING] Virtual environment not detected" -ForegroundColor Yellow
    Write-Host "Run: C:\cyborg_venv\Scripts\Activate.ps1" -ForegroundColor Yellow
    Write-Host ""
}

# Check if .env file exists
if (Test-Path ".env") {
    Write-Host "[OK] .env file found" -ForegroundColor Green
} else {
    Write-Host "[ERROR] .env file not found!" -ForegroundColor Red
    exit 1
}

# Run the agent
Write-Host ""
Write-Host "Starting agent execution..." -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
python main.py
