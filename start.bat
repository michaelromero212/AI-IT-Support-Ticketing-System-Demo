@echo off
REM Quick Start Script for AI IT Support Ticketing System (Windows)

echo ========================================
echo AI IT Support Ticketing System
echo Quick Start (Windows)
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.10+ from python.org
    pause
    exit /b 1
)

echo Python found
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
    echo Virtual environment created
) else (
    echo Virtual environment already exists
)

echo.
echo Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo Installing dependencies...
echo (This may take 5-10 minutes on first run)
python -m pip install --upgrade pip --quiet
pip install -r requirements.txt --quiet

echo.
echo Installation complete!
echo.
echo ========================================
echo Choose an option:
echo ========================================
echo.
echo 1. Start Streamlit Web Interface (Recommended)
echo 2. Test CLI with example ticket
echo 3. Run installation test
echo 4. View ticket statistics
echo 5. Exit
echo.
set /p choice="Enter your choice (1-5): "

if "%choice%"=="1" (
    echo.
    echo Starting Streamlit web interface...
    echo The app will open in your browser at http://localhost:8501
    echo.
    streamlit run ui/app.py
) else if "%choice%"=="2" (
    echo.
    echo Submitting example ticket via CLI...
    echo.
    python src/main.py submit --ticket "I cannot access my email. The login page keeps timing out."
) else if "%choice%"=="3" (
    echo.
    echo Running installation test...
    echo.
    python test_setup.py
) else if "%choice%"=="4" (
    echo.
    echo Fetching ticket statistics...
    echo.
    python src/main.py stats
) else if "%choice%"=="5" (
    echo.
    echo Goodbye!
    exit /b 0
) else (
    echo.
    echo Invalid choice. Please run the script again.
    pause
    exit /b 1
)

pause
