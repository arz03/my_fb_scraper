# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### 1. **Setup (One Time Only)**

**Windows:**
```bash
setup.bat
```

**Linux/Mac:**
```bash
chmod +x setup.sh
./setup.sh
```

### 2. **Add API Key**

Edit `.env` file:
```env
GEMINI_API_KEY=your_api_key_here
```

Get your key: https://makersuite.google.com/app/apikey

### 3. **Run Scraper**

```bash
python facebook_clean_scraper.py
```

**Note**: If Tesseract OCR is not installed, the scraper will **auto-install it** for you! 🎉

### 4. **Follow Prompts**

1. Enter your name (to filter out)
2. Paste Facebook group URL
3. Choose number of screenshots
4. Login to Facebook when browser opens
5. Navigate to group posts
6. Press ENTER to start

### 5. **View Results**

```bash
python analyze_clean_results.py
```

## 🔧 Manual Tesseract Installation (if auto-install fails)

```bash
python install_tesseract.py
```

## 📁 Output Files

- `facebook_clean_results.json` - Full data
- `facebook_clean_export.csv` - Spreadsheet format

## 🔄 Subsequent Runs

Just run `python facebook_clean_scraper.py` again - it will append new data to existing files!

## 🆘 Need Help?

Check `README.md` for detailed instructions and troubleshooting.
