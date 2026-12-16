@echo off
REM Stop Desktop Monitor
echo Stopping Desktop Monitor...

taskkill /F /IM pythonw.exe 2>nul
taskkill /F /IM python.exe /FI "WINDOWTITLE eq Desktop Monitor" 2>nul

timeout /t 1 >nul
echo Desktop Monitor stopped.
timeout /t 2
