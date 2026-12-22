@echo off
echo Adding Windows Firewall rule to allow coworkers on the same network to access Port 8000...
netsh advfirewall firewall add rule name="CRM Walk-in Server (Port 8000)" dir=in action=allow protocol=TCP localport=8000
if %errorlevel% equ 0 (
    echo.
    echo SUCCESS! Port 8000 is now open for your office network.
) else (
    echo.
    echo FAILED: Please right-click this file and choose "Run as administrator".
)
pause
