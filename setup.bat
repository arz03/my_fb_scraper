@echo off
REM Facebook Scraper Setup Script for Windows

echo 🚀 Setting up Facebook Group Scraper...

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.8+ first.
    pause
    exit /b 1
)

echo ✅ Python found

REM Create virtual environment
echo 🔧 Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo 🔄 Activating virtual environment...
call venv\Scripts\activate.bat

echo ✅ Virtual environment activated

REM Install dependencies
echo 📦 Installing dependencies...
pip install -r requirements.txt

echo ✅ Dependencies installed

REM Install Playwright browsers
echo 🌐 Installing Playwright browsers...
playwright install

echo ✅ Playwright browsers installed

REM Check if .env exists
if not exist ".env" (
    echo ⚠️  No .env file found. Creating from template...
    copy .env.example .env
    echo 📝 Please edit .env and add your Gemini API key
    echo 🔑 Get your API key from: https://makersuite.google.com/app/apikey
) else (
    echo ✅ .env file exists
)

echo.
echo 🎉 Setup complete!
echo.
echo 📋 Next steps:
echo 1. Edit .env and add your Gemini API key
echo 2. Run: python facebook_clean_scraper.py
echo 3. Follow the prompts to scrape a Facebook group
echo.
echo 📖 See README.md for detailed usage instructions
pause
