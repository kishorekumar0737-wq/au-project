@echo off
title AU Smart Campus - Server Launcher
color 0A

echo.
echo  ========================================
echo   🎓 AU SMART CAMPUS ASSISTANT
echo   Server Launcher for Windows
echo  ========================================
echo.

:: Get the directory where this script is located
set "PROJECT_DIR=%~dp0"

:: Find local IP address
for /f "tokens=2 delims=:" %%a in ('ipconfig ^| findstr /c:"IPv4"') do (
    for /f "tokens=1" %%b in ("%%a") do set "LOCAL_IP=%%b"
)

echo  📍 Your Local IP: %LOCAL_IP%
echo.
echo  After servers start, access from:
echo  💻 This PC:     http://localhost:3000
echo  📱 Other Device: http://%LOCAL_IP%:3000
echo.
echo  ========================================
echo.

:: Start Backend Server in new window
echo  🐍 Starting Backend Server...
start "Backend Server" cmd /k "cd /d %PROJECT_DIR%backend && IF EXIST venv\Scripts\activate.bat (call venv\Scripts\activate && python app.py) ELSE (python app.py)"

:: Wait a moment for backend to initialize
timeout /t 3 /nobreak > nul

:: Start Frontend Server in new window  
echo  ⚛️  Starting Frontend Server...
start "Frontend Server" cmd /k "cd /d %PROJECT_DIR%frontend && set HOST=0.0.0.0 && npm start"

echo.
echo  ✅ Both servers are starting!
echo.
echo  📌 Keep the server windows open.
echo  📌 Press any key to close this launcher.
echo.
pause > nul
