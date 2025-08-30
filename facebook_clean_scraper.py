"""
Facebook Enhanced AI Scraper - Clean Version
Extracts posts, comments, and replies while filtering out user's own name
"""

import time
import json
import os
import re
import hashlib
import sys
from datetime import datetime
from pathlib import Path
import asyncio
from dotenv import load_dotenv

try:
    from playwright.async_api import async_playwright
    import pytesseract
    from PIL import Image
    import google.generativeai as genai
except ImportError as e:
    print(f"Missing library: {e}")
    exit(1)

class FacebookCleanScraper:
    def __init__(self, user_name="Arjun Sarje", gemini_api_key=None):
        self.user_name = user_name.lower()
        
        # Setup Tesseract with auto-installation
        if not self.setup_tesseract():
            print("❌ Tesseract setup failed. Scraper cannot continue without OCR.")
            print("Please install Tesseract manually and restart the scraper.")
            exit(1)
            
        self.setup_gemini(gemini_api_key)
        self.screenshots_dir = Path("screenshots")
        self.screenshots_dir.mkdir(exist_ok=True)
        self.seen_content = set()
        self.extracted_data = []
        
    def setup_tesseract(self):
        """Setup Tesseract OCR with auto-installation"""
        paths = [
            r'C:\Program Files\Tesseract-OCR\tesseract.exe',
            r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe',
            r'C:\Users\%s\AppData\Local\Tesseract-OCR\tesseract.exe' % os.getenv('USERNAME', ''),
            'tesseract'  # For Linux/Mac or if in PATH
        ]
        
        # Try to find existing installation
        for path in paths:
            try:
                # Expand path for Windows user directory
                expanded_path = os.path.expandvars(path)
                if os.path.exists(expanded_path) or path == 'tesseract':
                    pytesseract.pytesseract.tesseract_cmd = expanded_path
                    # Test if it works
                    pytesseract.get_tesseract_version()
                    print(f"✅ Tesseract ready")
                    return True
            except:
                continue
        
        # If not found, attempt auto-installation
        print("⚠️  Tesseract not found. Attempting auto-installation...")
        return self.auto_install_tesseract()
    
    def auto_install_tesseract(self):
        """Auto-install Tesseract OCR"""
        try:
            import urllib.request
            import subprocess
            import webbrowser
            from pathlib import Path
            
            print("\n🔄 Auto-installing Tesseract OCR...")
            
            # Check OS
            import platform
            system = platform.system().lower()
            
            if system == "windows":
                return self._install_tesseract_windows()
            elif system == "linux":
                return self._install_tesseract_linux()
            elif system == "darwin":  # macOS
                return self._install_tesseract_macos()
            else:
                print(f"❌ Unsupported OS: {system}")
                return self._manual_install_instructions()
                
        except Exception as e:
            print(f"❌ Auto-installation failed: {e}")
            return self._manual_install_instructions()
    
    def _install_tesseract_windows(self):
        """Install Tesseract on Windows"""
        try:
            import urllib.request
            import subprocess
            
            print("🪟 Installing Tesseract for Windows...")
            
            # Download URL
            url = "https://digi.bib.uni-mannheim.de/tesseract/tesseract-ocr-w64-setup-5.3.3.20231005.exe"
            installer_path = "tesseract-installer.exe"
            
            print("📥 Downloading Tesseract installer...")
            urllib.request.urlretrieve(url, installer_path)
            print("✅ Download complete")
            
            # Try silent installation first
            print("🔧 Installing Tesseract...")
            try:
                # Silent install to default location
                result = subprocess.run([
                    installer_path, 
                    "/S",  # Silent install
                    "/D=C:\\Program Files\\Tesseract-OCR"  # Default directory
                ], capture_output=True, text=True, timeout=300)
                
                if result.returncode == 0:
                    print("✅ Silent installation successful")
                    # Test the installation
                    tesseract_path = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
                    if os.path.exists(tesseract_path):
                        pytesseract.pytesseract.tesseract_cmd = tesseract_path
                        pytesseract.get_tesseract_version()
                        print("✅ Tesseract ready")
                        return True
                else:
                    raise Exception("Silent install failed")
                    
            except Exception as e:
                print(f"⚠️  Silent install failed: {e}")
                print("🔧 Starting interactive installation...")
                
                # Start interactive installer
                subprocess.Popen([installer_path])
                
                print("\n📋 Installation Steps:")
                print("1. Follow the installer prompts")
                print("2. Use default installation path: C:\\Program Files\\Tesseract-OCR")
                print("3. Complete the installation")
                print("4. Press ENTER when installation is complete")
                
                input("\n⏸️  Press ENTER after installation completes...")
                
                # Test installation
                return self._test_tesseract_installation()
                
        except Exception as e:
            print(f"❌ Windows installation failed: {e}")
            return self._manual_install_instructions()
    
    def _install_tesseract_linux(self):
        """Install Tesseract on Linux"""
        try:
            import subprocess
            
            print("🐧 Installing Tesseract for Linux...")
            
            # Try different package managers
            commands = [
                ["sudo", "apt-get", "update", "&&", "sudo", "apt-get", "install", "-y", "tesseract-ocr"],
                ["sudo", "dnf", "install", "-y", "tesseract"],
                ["sudo", "yum", "install", "-y", "tesseract"],
                ["sudo", "pacman", "-S", "tesseract"],
            ]
            
            for cmd in commands:
                try:
                    print(f"🔧 Trying: {' '.join(cmd)}")
                    result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
                    if result.returncode == 0:
                        print("✅ Installation successful")
                        return self._test_tesseract_installation()
                except:
                    continue
            
            print("❌ Could not install automatically")
            return self._manual_install_instructions()
            
        except Exception as e:
            print(f"❌ Linux installation failed: {e}")
            return self._manual_install_instructions()
    
    def _install_tesseract_macos(self):
        """Install Tesseract on macOS"""
        try:
            import subprocess
            
            print("🍎 Installing Tesseract for macOS...")
            
            # Try Homebrew first
            try:
                print("🔧 Installing via Homebrew...")
                result = subprocess.run(
                    ["brew", "install", "tesseract"], 
                    capture_output=True, text=True, timeout=300
                )
                if result.returncode == 0:
                    print("✅ Homebrew installation successful")
                    return self._test_tesseract_installation()
            except:
                pass
            
            # Try MacPorts
            try:
                print("🔧 Installing via MacPorts...")
                result = subprocess.run(
                    ["sudo", "port", "install", "tesseract"], 
                    capture_output=True, text=True, timeout=300
                )
                if result.returncode == 0:
                    print("✅ MacPorts installation successful")
                    return self._test_tesseract_installation()
            except:
                pass
            
            print("❌ Could not install automatically")
            return self._manual_install_instructions()
            
        except Exception as e:
            print(f"❌ macOS installation failed: {e}")
            return self._manual_install_instructions()
    
    def _test_tesseract_installation(self):
        """Test if Tesseract installation was successful"""
        try:
            # Try common paths again
            paths = [
                r'C:\Program Files\Tesseract-OCR\tesseract.exe',
                r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe',
                'tesseract'
            ]
            
            for path in paths:
                try:
                    if os.path.exists(path) or path == 'tesseract':
                        pytesseract.pytesseract.tesseract_cmd = path
                        version = pytesseract.get_tesseract_version()
                        print(f"✅ Tesseract {version} ready at: {path}")
                        return True
                except:
                    continue
            
            print("❌ Tesseract installation verification failed")
            return False
            
        except Exception as e:
            print(f"❌ Installation test failed: {e}")
            return False
    
    def _manual_install_instructions(self):
        """Provide manual installation instructions"""
        import webbrowser
        
        print("\n📋 MANUAL INSTALLATION REQUIRED")
        print("="*50)
        
        import platform
        system = platform.system().lower()
        
        if system == "windows":
            print("🪟 Windows:")
            print("1. Download from: https://github.com/UB-Mannheim/tesseract/wiki")
            print("2. Install to default path: C:\\Program Files\\Tesseract-OCR")
            print("3. Restart this script")
            webbrowser.open("https://github.com/UB-Mannheim/tesseract/wiki")
            
        elif system == "linux":
            print("🐧 Linux:")
            print("   Ubuntu/Debian: sudo apt-get install tesseract-ocr")
            print("   CentOS/RHEL: sudo yum install tesseract")
            print("   Fedora: sudo dnf install tesseract")
            print("   Arch: sudo pacman -S tesseract")
            
        elif system == "darwin":
            print("🍎 macOS:")
            print("   Homebrew: brew install tesseract")
            print("   MacPorts: sudo port install tesseract")
            
        print("\n⏸️  Install Tesseract and restart the scraper")
        input("Press ENTER after installation...")
        
        return self._test_tesseract_installation()
    
    def setup_gemini(self, api_key):
        """Setup Google Gemini AI"""
        if not api_key:
            api_key = os.getenv('GEMINI_API_KEY')
        
        if not api_key:
            print("⚠️ No Gemini API key. Using local processing.")
            self.gemini_enabled = False
            return False
        
        try:
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel('gemini-1.5-flash')
            print("✅ Gemini AI ready")
            self.gemini_enabled = True
            return True
        except Exception as e:
            print(f"⚠️ Gemini setup failed: {e}")
            self.gemini_enabled = False
            return False
    
    def extract_text_from_image(self, image_path):
        """Extract text using OCR"""
        try:
            config = r'--oem 3 --psm 6'
            text = pytesseract.image_to_string(Image.open(image_path), config=config)
            return text.strip()
        except Exception as e:
            print(f"OCR failed: {e}")
            return ""
    
    def filter_user_name(self, text):
        """Remove user's own name from OCR text"""
        if not text:
            return text
        
        # Remove exact matches of user name
        text = re.sub(rf'\b{re.escape(self.user_name)}\b', '', text, flags=re.IGNORECASE)
        
        # Remove partial matches (first name, last name)
        name_parts = self.user_name.split()
        for part in name_parts:
            if len(part) > 2:  # Only filter meaningful name parts
                text = re.sub(rf'\b{re.escape(part)}\b', '', text, flags=re.IGNORECASE)
        
        # Clean up extra spaces
        text = re.sub(r'\s+', ' ', text).strip()
        return text
    
    def process_with_gemini(self, raw_text, screenshot_name):
        """Process text with Gemini AI to extract posts, comments, and replies"""
        if not self.gemini_enabled or not raw_text:
            return []
        
        # Filter out user's name first
        filtered_text = self.filter_user_name(raw_text)
        
        prompt = f"""
Analyze this OCR text from a Facebook group screenshot. Extract meaningful posts with their comments and replies.

IMPORTANT FILTERING:
- Ignore any Facebook UI elements like "Like", "Comment", "Share", "Click to join", navigation menus
- Ignore user profile navigation, timestamps like "2h", "3d" unless they're part of actual content
- Focus only on actual user posts, comments, and replies

OCR Text:
{filtered_text}

Extract data as JSON array with this structure:
[
  {{
    "post_author": "name of person who made the post (or empty string)",
    "post_content": "main post text content",
    "post_type": "product_listing, announcement, question, or general",
    "comments": [
      {{
        "comment_author": "name of commenter",
        "comment_content": "comment text",
        "replies": [
          {{
            "reply_author": "name of person replying", 
            "reply_content": "reply text"
          }}
        ]
      }}
    ]
  }}
]

Rules:
1. Only include actual meaningful posts (not UI elements)
2. Empty comments array if no comments found
3. Empty replies array if no replies found
4. Clean up OCR errors and make text readable
5. Return empty array [] if no meaningful content found

Return only the JSON array, no explanations.
"""

        try:
            response = self.model.generate_content(prompt)
            response_text = response.text.strip()
            
            # Clean response
            if '```json' in response_text:
                response_text = response_text.split('```json')[1].split('```')[0].strip()
            elif '```' in response_text:
                response_text = response_text.split('```')[1].strip()
            
            posts = json.loads(response_text)
            
            if isinstance(posts, list):
                # Add metadata
                for post in posts:
                    post['extracted_from'] = screenshot_name
                    post['extracted_at'] = datetime.now().isoformat()
                    post['extraction_method'] = 'gemini_ai'
                
                print(f"🤖 Gemini extracted {len(posts)} posts with comments")
                return posts
            
        except Exception as e:
            print(f"Gemini processing failed: {e}")
        
        return []
    
    def process_with_local_rules(self, raw_text, screenshot_name):
        """Local processing as fallback"""
        if not raw_text:
            return []
        
        # Filter user name
        filtered_text = self.filter_user_name(raw_text)
        lines = [line.strip() for line in filtered_text.split('\n') if line.strip()]
        
        # Filter out UI elements
        ui_keywords = [
            'facebook', 'like', 'comment', 'share', 'click to join',
            'public group', 'members', 'write something', 'discussion',
            'featured', 'people', 'events', 'media', 'files'
        ]
        
        clean_lines = []
        for line in lines:
            if (len(line) > 5 and 
                not any(keyword in line.lower() for keyword in ui_keywords) and
                not re.match(r'^\d+[hmd]$', line.strip())):  # Remove timestamps like "2h", "3d"
                clean_lines.append(line)
        
        if len(clean_lines) < 2:
            return []
        
        # Simple post detection
        posts = []
        current_post = {
            "post_author": "",
            "post_content": "",
            "post_type": "general",
            "comments": [],
            "extracted_from": screenshot_name,
            "extracted_at": datetime.now().isoformat(),
            "extraction_method": "local_rules"
        }
        
        product_keywords = ['available', 'order', 'size', 'price', 'whatsapp', 'contact']
        
        for i, line in enumerate(clean_lines):
            # Potential author (short line, likely name)
            if (len(line) < 30 and 
                len(line.split()) <= 3 and 
                not any(kw in line.lower() for kw in product_keywords) and
                not current_post["post_author"]):
                current_post["post_author"] = line
                continue
            
            # Potential content
            if len(line) > 15:
                if current_post["post_content"]:
                    current_post["post_content"] += " " + line
                else:
                    current_post["post_content"] = line
                
                # Check if it's a product post
                if any(kw in line.lower() for kw in product_keywords):
                    current_post["post_type"] = "product_listing"
        
        if current_post["post_content"]:
            posts.append(current_post)
        
        return posts
    
    def is_duplicate(self, post):
        """Check for duplicate content"""
        content = post.get('post_content') or ''
        content = content.lower().strip()
        if not content or len(content) < 20:
            return True
        
        # Create content hash
        content_hash = hashlib.md5(content.encode()).hexdigest()[:16]
        
        if content_hash in self.seen_content:
            return True
        
        # Check similarity with existing posts
        for existing_post in self.extracted_data:
            existing_content = existing_post.get('post_content') or ''
            existing_content = existing_content.lower().strip()
            if self.text_similarity(content, existing_content) > 0.8:
                return True
        
        self.seen_content.add(content_hash)
        return False
    
    def text_similarity(self, text1, text2):
        """Calculate text similarity"""
        if not text1 or not text2:
            return 0
        
        words1 = set(text1.split())
        words2 = set(text2.split())
        
        if not words1 or not words2:
            return 0
        
        intersection = words1.intersection(words2)
        union = words1.union(words2)
        
        return len(intersection) / len(union)
    
    async def scrape_facebook_clean(self, group_url, num_screenshots=5):
        """Main scraping method with clean output"""
        async with async_playwright() as p:
            browser = await p.chromium.launch(
                headless=False,
                args=['--start-maximized']
            )
            
            context = await browser.new_context(
                viewport={'width': 1920, 'height': 1080}
            )
            
            page = await context.new_page()
            
            try:
                print(f"🚀 Facebook Clean Scraper")
                print(f"🎯 Target: {group_url}")
                print(f"🚫 Filtering out: {self.user_name}")
                
                await page.goto(group_url, timeout=60000)
                await page.wait_for_timeout(5000)
                
                method = "Gemini AI" if self.gemini_enabled else "Local Rules"
                print(f"🧠 Processing method: {method}")
                print("🔐 Please log in and navigate to posts")
                print("Press ENTER to start extraction...")
                input()
                
                for i in range(num_screenshots):
                    print(f"\n📸 Capture {i+1}/{num_screenshots}")
                    
                    # Take screenshot
                    timestamp = int(time.time())
                    screenshot_path = self.screenshots_dir / f"capture_{i+1}_{timestamp}.png"
                    await page.screenshot(path=screenshot_path, full_page=False)
                    
                    # Extract and process text
                    raw_text = self.extract_text_from_image(screenshot_path)
                    
                    if raw_text:
                        # Save filtered raw text for debugging
                        filtered_text = self.filter_user_name(raw_text)
                        debug_file = screenshot_path.with_suffix('.txt')
                        with open(debug_file, 'w', encoding='utf-8') as f:
                            f.write(f"ORIGINAL:\n{raw_text}\n\nFILTERED:\n{filtered_text}")
                        
                        # Process with AI or local rules
                        if self.gemini_enabled:
                            posts = self.process_with_gemini(raw_text, screenshot_path.name)
                        else:
                            posts = self.process_with_local_rules(raw_text, screenshot_path.name)
                        
                        # Filter duplicates and add unique posts
                        new_posts = []
                        for post in posts:
                            if not self.is_duplicate(post):
                                post['post_id'] = f"post_{timestamp}_{len(self.extracted_data)}"
                                new_posts.append(post)
                                self.extracted_data.append(post)
                            else:
                                print(f"   🔄 Skipped duplicate")
                        
                        if new_posts:
                            print(f"✅ Found {len(new_posts)} new posts")
                            for j, post in enumerate(new_posts):
                                author = post.get('post_author', 'Unknown')[:20]
                                content = post.get('post_content', '')[:50]
                                comments_count = len(post.get('comments', []))
                                print(f"   {j+1}. {author}: {content}... ({comments_count} comments)")
                        else:
                            print("   📭 No new content")
                    
                    # Scroll for next capture
                    if i < num_screenshots - 1:
                        await page.evaluate("window.scrollBy(0, 650)")
                        await page.wait_for_timeout(2000)
                
                # Generate clean output
                clean_results = {
                    "scraping_info": {
                        "group_url": group_url,
                        "scraped_at": datetime.now().isoformat(),
                        "user_filtered": self.user_name,
                        "total_screenshots": num_screenshots,
                        "unique_posts": len(self.extracted_data),
                        "processing_method": "gemini_ai" if self.gemini_enabled else "local_rules"
                    },
                    "posts": self.extracted_data
                }
                
                # Load existing data if file exists and append new posts
                output_file = "facebook_clean_results.json"
                existing_data = {"scraping_sessions": [], "all_posts": []}
                
                if Path(output_file).exists():
                    try:
                        with open(output_file, 'r', encoding='utf-8') as f:
                            existing_data = json.load(f)
                        
                        # Handle old format (single session)
                        if "scraping_info" in existing_data and "posts" in existing_data:
                            old_session = {
                                "session_info": existing_data["scraping_info"],
                                "posts": existing_data["posts"]
                            }
                            existing_data = {
                                "scraping_sessions": [old_session],
                                "all_posts": existing_data["posts"]
                            }
                    except Exception as e:
                        print(f"⚠️ Could not load existing data: {e}")
                        existing_data = {"scraping_sessions": [], "all_posts": []}
                
                # Append new session
                new_session = {
                    "session_info": clean_results["scraping_info"],
                    "posts": clean_results["posts"]
                }
                existing_data["scraping_sessions"].append(new_session)
                
                # Merge posts (avoid duplicates by post_id)
                existing_post_ids = set()
                for post in existing_data.get("all_posts", []):
                    existing_post_ids.add(post.get("post_id", ""))
                
                # Add new posts that don't already exist
                new_posts_added = 0
                for post in clean_results["posts"]:
                    if post.get("post_id", "") not in existing_post_ids:
                        existing_data["all_posts"].append(post)
                        new_posts_added += 1
                
                # Update summary
                existing_data["summary"] = {
                    "total_sessions": len(existing_data["scraping_sessions"]),
                    "total_unique_posts": len(existing_data["all_posts"]),
                    "last_updated": datetime.now().isoformat(),
                    "last_session_new_posts": new_posts_added
                }
                
                # Save updated results
                with open(output_file, 'w', encoding='utf-8') as f:
                    json.dump(existing_data, f, indent=2, ensure_ascii=False)
                
                # Display summary
                print(f"\n🎉 Clean Extraction Complete!")
                print("="*50)
                print(f"📊 This session: {len(self.extracted_data)} posts")
                print(f"📊 New posts added: {new_posts_added}")
                print(f"📊 Total unique posts: {len(existing_data['all_posts'])}")
                print(f"📊 Total sessions: {len(existing_data['scraping_sessions'])}")
                
                # Count comments and replies from current session
                total_comments = sum(len(post.get('comments', [])) for post in self.extracted_data)
                total_replies = sum(
                    len(comment.get('replies', [])) 
                    for post in self.extracted_data 
                    for comment in post.get('comments', [])
                )
                
                print(f"💬 Comments (this session): {total_comments}")
                print(f"↩️ Replies (this session): {total_replies}")
                print(f"💾 Saved to: {output_file}")
                
                # Show sample from current session
                if self.extracted_data:
                    print(f"\n📝 Sample Post (this session):")
                    sample = self.extracted_data[0]
                    print(f"   👤 Author: {sample.get('post_author', 'Unknown')}")
                    print(f"   📝 Content: {sample.get('post_content', '')[:100]}...")
                    if sample.get('comments'):
                        print(f"   💬 Comments: {len(sample['comments'])}")
                        if sample['comments']:
                            first_comment = sample['comments'][0]
                            print(f"      - {first_comment.get('comment_author', 'Unknown')}: {first_comment.get('comment_content', '')[:50]}...")
                
                print("\n✨ Press ENTER to finish...")
                input()
                
            except Exception as e:
                print(f"❌ Error: {e}")
                
                # Emergency save
                if self.extracted_data:
                    emergency_file = f"emergency_save_{int(time.time())}.json"
                    with open(emergency_file, 'w', encoding='utf-8') as f:
                        json.dump({"posts": self.extracted_data}, f, indent=2)
                    print(f"💾 Emergency save: {emergency_file}")
            
            finally:
                await browser.close()

async def main():
    print("="*60)
    print("🧹 FACEBOOK CLEAN SCRAPER")
    print("="*60)
    print("Extracts posts, comments & replies while filtering your name")
    print("="*60)
    
    # Load environment variables
    load_dotenv()
    
    # Get user's name to filter
    user_name = input("Your name to filter out (default: Arjun Sarje): ").strip()
    if not user_name:
        user_name = "Arjun Sarje"
    
    # Get Gemini API key from environment first
    gemini_key = os.getenv('GEMINI_API_KEY', '').strip()
    if gemini_key:
        print(f"✅ Gemini API key loaded from .env file")
    else:
        print("⚠️  No Gemini API key found in .env file")
        gemini_key = input("💡 Enter Gemini API key (or ENTER to skip AI processing): ").strip()
    
    scraper = FacebookCleanScraper(user_name, gemini_key)
    
    print(f"\n🎯 Ready to scrape Facebook group")
    print(f"🚫 Will filter out posts/comments by: {user_name}")
    print(f"🧠 AI Processing: {'Enabled' if gemini_key else 'Disabled (OCR only)'}")
    
    # Get group URL with better prompts
    print(f"\n📝 Enter the Facebook group URL to scrape:")
    print(f"   Example: https://www.facebook.com/groups/groupname")
    group_url = input("🔗 Group URL: ").strip()
    
    if not group_url:
        print("❌ No URL provided. Using default test group...")
        group_url = "https://www.facebook.com/groups/166636828547287"
    
    if "facebook.com/groups/" not in group_url:
        print("⚠️  Warning: This doesn't look like a Facebook group URL")
        confirm = input("Continue anyway? (y/n): ").strip().lower()
        if confirm != 'y':
            print("❌ Scraping cancelled.")
            return
    
    # Get number of screenshots
    print(f"\n📸 How many screenshots to capture?")
    print(f"   More screenshots = more content but slower processing")
    num_input = input("Screenshots (default 5): ").strip()
    num_screenshots = int(num_input) if num_input.isdigit() else 5
    
    print(f"\n🚀 Starting scraper...")
    print(f"   🎯 Target: {group_url}")
    print(f"   📸 Screenshots: {num_screenshots}")
    print(f"   🚫 User filter: {user_name}")
    print(f"   🧠 AI: {'Yes' if gemini_key else 'No'}")
    print(f"="*60)
    
    await scraper.scrape_facebook_clean(group_url, num_screenshots)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n⏹️ Stopped by user")
    except Exception as e:
        print(f"❌ Error: {e}")
