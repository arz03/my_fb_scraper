# Facebook Clean Scraper Configuration

# Browser Settings
BROWSER_TYPE = "chromium"  # Playwright browser type
HEADLESS_MODE = False  # Set to True to run browser in background
VIEWPORT_WIDTH = 1920
VIEWPORT_HEIGHT = 1080

# Screenshot Settings
SCREENSHOT_DELAY = 2  # Seconds between screenshots
SCROLL_DISTANCE = 650  # Pixels to scroll between captures
MAX_SCREENSHOTS = 20  # Maximum screenshots per session

# OCR Settings
TESSERACT_CONFIG = '--psm 6 -l eng'  # Tesseract OCR configuration
TESSERACT_PATH = None  # Auto-detect Tesseract installation

# AI Processing Settings
GEMINI_MODEL = 'gemini-1.5-flash'
MAX_AI_RETRIES = 3
AI_TIMEOUT = 30  # Seconds to wait for AI response

# Content Filtering
MIN_POST_LENGTH = 20  # Minimum characters for a valid post
SIMILARITY_THRESHOLD = 0.8  # Text similarity threshold for duplicates

# Output Settings
OUTPUT_JSON = 'facebook_clean_results.json'
OUTPUT_CSV = 'facebook_clean_export.csv'
EMERGENCY_SAVE_PREFIX = 'emergency_save_'

# User Interface Keywords (to filter out from posts)
UI_KEYWORDS = [
    'like', 'comment', 'share', 'follow', 'add friend',
    'minutes ago', 'hours ago', 'days ago', 'weeks ago',
    'see more', 'see less', 'view replies', 'hide replies',
    'sponsored', 'promoted', 'advertisement'
]

# Product Listing Keywords (for content categorization)
PRODUCT_KEYWORDS = [
    'sale', 'sell', 'selling', 'price', 'cost', 'buy', 'purchase',
    'wholesale', 'retail', 'discount', 'offer', 'deal', 'available',
    'stock', 'inventory', 'order', 'contact', 'whatsapp', 'dm',
    'pm', 'message', 'call', 'phone', 'email'
]

# Logging Settings
LOG_FILE = "scraper.log"
DEBUG_MODE = False  # Set to True for verbose logging

# Performance Settings
DELAY_BETWEEN_SCREENSHOTS = 2  # Seconds between screenshots
DELAY_AFTER_SCROLL = 2  # Seconds to wait after scrolling
PAGE_LOAD_TIMEOUT = 60  # Seconds to wait for page load

# Advanced Settings
ENABLE_EMERGENCY_SAVES = True  # Auto-save data if scraper crashes
CLEAN_OCR_TEXT = True  # Apply text cleaning to OCR results
VALIDATE_JSON_OUTPUT = True  # Verify JSON structure before saving

# Logging Settings
LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR
LOG_FORMAT = '%(asctime)s - %(levelname)s - %(message)s'

# Text Processing Settings
REMOVE_EMOJIS = False  # Set to True to remove emojis from text
NORMALIZE_WHITESPACE = True  # Clean up extra spaces and newlines
MIN_WORD_LENGTH = 2  # Minimum word length to include in processing

# Session Management
SESSION_TIMEOUT = 3600  # Session timeout in seconds (1 hour)
AUTO_SAVE_INTERVAL = 300  # Auto-save progress every 5 minutes
