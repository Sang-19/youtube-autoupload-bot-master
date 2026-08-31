@echo off
net session >nul 2>&1
if %errorlevel% neq 0 (
    echo Requesting Administrator permissions so the bot can close Chrome and run...
    powershell -Command "Start-Process -FilePath '%~f0' -Verb RunAs"
    exit /b
)

cd /d "%~dp0"

if not exist "venv\Scripts\python.exe" (
    echo Creating virtual environment...
    python -m venv venv
)

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Installing dependencies...
python -m pip install --upgrade pip
pip install selenium

echo Starting bot...
python main.py

pause