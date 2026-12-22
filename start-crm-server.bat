@echo off
chcp 65001 >nul
cd /d "%~dp0"
title CRM Walk-in Server (Port 8000)

echo ==================================================
echo   CRM Customer Walk-in Server (Office LAN)
echo ==================================================
echo.
echo Keep this window open while your team is using the app.
echo.

start "" http://localhost:8000
python -u server.py

pause
