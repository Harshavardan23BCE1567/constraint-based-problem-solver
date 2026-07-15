@echo off
REM Quick start script for Constraint-Based Problem Solver
REM Run this file to start the application

echo.
echo ╔════════════════════════════════════════════════════════╗
echo ║   Constraint-Based Problem Solver - Quick Start        ║
echo ╚════════════════════════════════════════════════════════╝
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ✗ Python not found! Please install Python 3.8+
    pause
    exit /b 1
)

echo ✓ Python found

REM Check if virtual environment exists
if not exist "venv" (
    echo.
    echo 📦 Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ✗ Failed to create virtual environment
        pause
        exit /b 1
    )
    echo ✓ Virtual environment created
)

REM Activate virtual environment
echo.
echo 🔄 Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ✗ Failed to activate virtual environment
    pause
    exit /b 1
)
echo ✓ Virtual environment activated

REM Install dependencies
echo.
echo 📥 Checking dependencies...
pip install -r requirements.txt >nul 2>&1
if errorlevel 1 (
    echo ✗ Failed to install dependencies
    pause
    exit /b 1
)
echo ✓ Dependencies installed

REM Check Ollama status
echo.
echo 🔍 Checking Ollama status...
timeout /t 2 /nobreak >nul

REM Start the application
echo.
echo 🚀 Starting Constraint-Based Problem Solver...
echo.
echo ╔════════════════════════════════════════════════════════╗
echo ║   Application will open in your browser shortly        ║
echo ║   URL: http://localhost:5000                           ║
echo ║                                                        ║
echo ║   Make sure Ollama is running:                        ║
echo ║   Run 'ollama serve' in another terminal              ║
echo ║                                                        ║
echo ║   Press Ctrl+C to stop the server                     ║
echo ╚════════════════════════════════════════════════════════╝
echo.

REM Try to open browser
timeout /t 2 /nobreak >nul
start http://localhost:5000 >nul 2>&1

REM Run Flask app
python app.py

pause
