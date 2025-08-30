# Facebook Group Scraper

A powerful AI-enhanced Facebook group scraper that extracts posts, comments, and replies while bypassing anti-bot detection using screenshot-based OCR and Google Gemini AI processing.

## 🚀 Features

- **AI-Powered Extraction**: Uses Google Gemini AI for intelligent content processing
- **Anti-Bot Bypass**: Screenshot + OCR approach avoids Facebook's detection
- **Auto-Installation**: Automatically installs Tesseract OCR if not found
- **Smart Filtering**: Automatically filters out your own posts/comments
- **Duplicate Detection**: Prevents duplicate content across scraping sessions
- **Multi-Format Output**: Generates both JSON and CSV files
- **Session Tracking**: Maintains history of all scraping sessions
- **Append Mode**: New data is added to existing files without overwriting
- **Clean Structure**: Organized posts → comments → replies hierarchy
- **Cross-Platform**: Works on Windows, Linux, and macOS

## 📋 Requirements

- Python 3.8+
- Google Gemini API key
- **Tesseract OCR** (auto-installed by the scraper)
- Windows/Linux/macOS

## 🛠️ Installation

### 1. Clone and Setup

```bash
git clone github.com/arz03/my_fb_scraper
cd my_fb_scraper

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Install Playwright Browsers

```bash
playwright install
```

### 3. Configure Environment

Copy the example environment file and add your API key:

```bash
cp .env.example .env
```

Edit `.env` and add your Google Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

**Get your Gemini API key from**: https://makersuite.google.com/app/apikey

## 🎯 Usage

### Basic Scraping

1. **Run the scraper**:
   ```bash
   python facebook_clean_scraper.py
   ```

2. **Follow the prompts**:
   - Enter your name to filter out (default: Arjun Sarje)
   - Paste the Facebook group URL
   - Choose number of screenshots (more = more content)

3. **Login and Navigate**:
   - Browser will open to Facebook
   - Log in manually
   - Navigate to the group and scroll to posts
   - Press ENTER to start extraction

### Analyzing Results

```bash
python analyze_clean_results.py
```

This will:
- Show summary statistics
- Display detailed post breakdown
- Generate/update CSV export
- Show session history

## 📁 File Structure

```
my_fb_scraper/
├── 📜 facebook_clean_scraper.py     # Main scraper with auto-install
├── 📊 analyze_clean_results.py      # Analysis tool
├── 🔧 install_tesseract.py          # Standalone Tesseract installer
├── ⚙️ config.py                     # Configuration settings
├── 📋 requirements.txt              # Dependencies
├── 🔐 .env                         # Your API keys
├── 📄 .env.example                 # Template
├── 🚫 .gitignore                   # Git ignore (updated)
├── 📖 README.md                    # Documentation
├── ⚡ QUICKSTART.md                # Quick start guide
├── 🪟 setup.bat                    # Windows setup
├── 🐧 setup.sh                     # Linux/Mac setup
├── 📊 facebook_clean_results.json  # Output data
├── 📈 facebook_clean_export.csv    # CSV export
├── 📁 archive/                     # Old files including test_auto_install.py
└── 🐍 venv/                       # Virtual environment
```

## 📊 Output Format

### JSON Structure
```json
{
  "summary": {
    "total_sessions": 2,
    "total_unique_posts": 15,
    "last_updated": "2025-08-30T10:17:28",
    "last_session_new_posts": 7
  },
  "scraping_sessions": [
    {
      "session_info": {
        "group_url": "https://www.facebook.com/groups/...",
        "scraped_at": "2025-08-30T10:17:28",
        "user_filtered": "arjun sarje",
        "total_screenshots": 10,
        "processing_method": "gemini_ai"
      },
      "posts": [...]
    }
  ],
  "all_posts": [
    {
      "post_id": "unique_id",
      "post_author": "Author Name",
      "post_content": "Post content...",
      "post_type": "product_listing",
      "comments": [
        {
          "comment_author": "Commenter Name",
          "comment_content": "Comment text...",
          "replies": [
            {
              "reply_author": "Replier Name",
              "reply_content": "Reply text..."
            }
          ]
        }
      ],
      "extracted_from": "capture_1.png",
      "extracted_at": "2025-08-30T10:17:28",
      "extraction_method": "gemini_ai"
    }
  ]
}
```

### CSV Format
```csv
Post_ID,Post_Author,Post_Content,Post_Type,Comment_Author,Comment_Content,Reply_Author,Reply_Content
"post_123","John Doe","Product for sale...","product_listing","Jane Smith","Interested!","John Doe","Please message me"
```

## ⚙️ Configuration

Edit `config.py` to customize:

```python
# OCR Settings
TESSERACT_CONFIG = '--psm 6 -l eng'

# Screenshot Settings
SCREENSHOT_DELAY = 2  # seconds between screenshots
SCROLL_DISTANCE = 650  # pixels to scroll

# AI Processing
GEMINI_MODEL = 'gemini-1.5-flash'
MAX_RETRIES = 3

# Output Settings
OUTPUT_JSON = 'facebook_clean_results.json'
OUTPUT_CSV = 'facebook_clean_export.csv'
```

## 🔧 Troubleshooting

### Common Issues

1. **"Playwright not found"**
   ```bash
   playwright install
   ```

2. **"Tesseract not found"**
   ```bash
   # Let the scraper auto-install (recommended)
   python facebook_clean_scraper.py
   
   # Or manually install
   python install_tesseract.py
   
   # Platform-specific manual installation:
   # Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki
   # Linux: sudo apt-get install tesseract-ocr
   # Mac: brew install tesseract
   ```

3. **"No posts extracted"**
   - Make sure you're logged into Facebook
   - Navigate to the group posts before pressing ENTER
   - Try increasing the number of screenshots
   - Check if the group is private/restricted

4. **"Gemini API Error"**
   - Verify your API key in `.env`
   - Check API quota/billing at Google AI Studio
   - Ensure stable internet connection

### Debug Mode

Run with debug information:
```bash
python facebook_clean_scraper.py --debug
```

## 🛡️ Privacy & Ethics

- **Respect Privacy**: Only scrape public groups or groups you have permission to scrape
- **Follow Terms**: Respect Facebook's Terms of Service
- **Rate Limiting**: Built-in delays prevent overwhelming Facebook's servers
- **Data Security**: Keep your `.env` file private and never commit API keys

## 📈 Performance Tips

1. **Optimal Screenshots**: 5-10 screenshots usually capture most recent content
2. **Network**: Stable internet connection improves AI processing
3. **Group Size**: Larger groups may need more screenshots
4. **Time of Day**: Scrape when group is less active for better performance

## 🔄 Updates & Maintenance

- **Append Mode**: New runs add to existing data without overwriting
- **Session Tracking**: Each scraping session is recorded separately
- **Duplicate Prevention**: Automatic deduplication across sessions
- **Archive System**: Old scripts moved to `archive/` directory

## 📞 Support

If you encounter issues:

1. Check the troubleshooting section
2. Review the error messages
3. Check emergency saves in case of crashes
4. Verify your environment setup

## 🏷️ Version

Current Version: 2.0
- Added multi-session support
- Implemented append functionality
- Enhanced AI processing
- Improved error handling
- Clean project structure

---

**Happy Scraping!** 🎉
