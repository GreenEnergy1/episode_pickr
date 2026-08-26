@echo off
setlocal
cd /d "%~dp0"

REM Create virtual environment if it doesn't exist
if not exist venv (
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install dependencies
pip install -r requirements.txt

REM Run the persistent Flask server in this console.
python app.py
