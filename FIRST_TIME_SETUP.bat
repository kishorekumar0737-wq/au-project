@echo off
title AU Smart Campus - First Time Setup
color 0B

echo.
echo  ========================================
echo   🎓 AU SMART CAMPUS ASSISTANT
echo   First Time Setup Script
echo  ========================================
echo.

set "PROJECT_DIR=%~dp0"

:: Check Node.js
echo  [1/4] Checking Node.js...
node --version > nul 2>&1
if %errorlevel% neq 0 (
    echo  ❌ Node.js not found! Please install from https://nodejs.org
    pause
    exit /b
)
echo  ✅ Node.js found!

:: Check Python
echo  [2/4] Checking Python...
python --version > nul 2>&1
if %errorlevel% neq 0 (
    echo  ❌ Python not found! Please install from https://python.org
    pause
    exit /b
)
echo  ✅ Python found!

:: Setup Backend
echo.
echo  [3/4] Setting up Backend...
cd /d "%PROJECT_DIR%backend"

echo  Creating Python virtual environment...
python -m venv venv

echo  Installing Python packages...
call venv\Scripts\activate
pip install -r requirements.txt
call deactivate

echo  ✅ Backend setup complete!

:: Setup Frontend
echo.
echo  [4/4] Setting up Frontend...
cd /d "%PROJECT_DIR%frontend"

echo  Installing Node packages (this may take 2-3 minutes)...
call npm install

echo  ✅ Frontend setup complete!

:: Done
echo.
echo  ========================================
echo   🎉 SETUP COMPLETE!
echo  ========================================
echo.
echo  Next steps:
echo  1. Setup MySQL database using schema.sql
echo  2. Run START_SERVERS.bat to launch the app
echo.
echo  Press any key to exit...
pause > nul
