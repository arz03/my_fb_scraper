#!/bin/bash
# Facebook Scraper Setup Script

echo "🚀 Setting up Facebook Group Scraper..."

# Check Python installation
if ! command -v python &> /dev/null; then
    echo "❌ Python is not installed. Please install Python 3.8+ first."
    exit 1
fi

echo "✅ Python found"

# Create virtual environment
echo "🔧 Creating virtual environment..."
python -m venv venv

# Activate virtual environment
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    source venv/Scripts/activate
else
    source venv/bin/activate
fi

echo "✅ Virtual environment activated"

# Install dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt

echo "✅ Dependencies installed"

# Install Playwright browsers
echo "🌐 Installing Playwright browsers..."
playwright install

echo "✅ Playwright browsers installed"

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "⚠️  No .env file found. Creating from template..."
    cp .env.example .env
    echo "📝 Please edit .env and add your Gemini API key"
    echo "🔑 Get your API key from: https://makersuite.google.com/app/apikey"
else
    echo "✅ .env file exists"
fi

echo ""
echo "🎉 Setup complete!"
echo ""
echo "📋 Next steps:"
echo "1. Edit .env and add your Gemini API key"
echo "2. Run: python facebook_clean_scraper.py"
echo "3. Follow the prompts to scrape a Facebook group"
echo ""
echo "📖 See README.md for detailed usage instructions"
