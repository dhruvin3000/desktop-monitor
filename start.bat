@echo off
REM Desktop Monitor Quick Launcher
REM Double-click this file to start the widget

cd /d "%~dp0"

REM Check if already running
tasklist /FI "IMAGENAME eq python.exe" /FI "WINDOWTITLE eq Desktop Monitor" 2>NUL | find /I /N "python.exe">NUL
if "%ERRORLEVEL%"=="0" (
    echo Desktop Monitor is already running.
    timeout /t 3
    exit /b
)

REM Launch widget
echo Starting Desktop Monitor...
start /MIN pythonw main.py

REM Wait a moment then check if it launched
timeout /t 2 >nul
tasklist /FI "IMAGENAME eq pythonw.exe" 2>NUL | find /I /N "pythonw.exe">NUL
if "%ERRORLEVEL%"=="0" (
    echo Desktop Monitor started successfully.
    echo Look for the nav bar at the top-right of your screen.
) else (
    echo Failed to start. Run: python main.py
    echo Check console output for errors.
    pause
)

timeout /t 3
