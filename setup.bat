@echo off
echo Setting up Telegram Join Tracker Bot...
echo.

REM Create virtual environment
echo Creating virtual environment...
python -m venv venv
if %errorlevel% neq 0 (
    echo Failed to create virtual environment
    pause
    exit /b 1
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install requirements
echo Installing requirements...
pip install --upgrade pip
pip install telethon==1.42.0 gspread==6.0.2 python-dotenv==1.0.0

REM Create necessary directories
echo Creating directories...
if not exist config mkdir config
if not exist logs mkdir logs
if not exist data mkdir data

echo.
echo Setup complete!
echo.
echo Next steps:
echo 1. Get your Telegram API credentials from https://my.telegram.org
echo 2. Setup Google Sheets API credentials
echo 3. Edit the .env file with your details
echo 4. Run: python test_simple.py
echo.
pause