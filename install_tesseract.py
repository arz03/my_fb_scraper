#!/usr/bin/env python3
"""
Standalone Tesseract OCR Installer
Run this if the main scraper's auto-installation fails
"""

import os
import sys
import platform
import subprocess
import urllib.request
from pathlib import Path

def check_tesseract():
    """Check if Tesseract is already installed"""
    try:
        import pytesseract
        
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
                    print(f"✅ Tesseract {version} found at: {path}")
                    return True
            except:
                continue
        
        return False
    except ImportError:
        print("❌ pytesseract not installed. Run: pip install pytesseract")
        return False

def install_windows():
    """Install Tesseract on Windows"""
    print("🪟 Installing Tesseract for Windows...")
    
    try:
        # Download installer
        url = "https://digi.bib.uni-mannheim.de/tesseract/tesseract-ocr-w64-setup-5.3.3.20231005.exe"
        installer_path = "tesseract-installer.exe"
        
        print("📥 Downloading installer...")
        urllib.request.urlretrieve(url, installer_path)
        
        print("🚀 Starting installer...")
        subprocess.run([installer_path])
        
        print("\n📋 After installation:")
        print("1. Make sure you installed to: C:\\Program Files\\Tesseract-OCR")
        print("2. Run this script again to verify")
        
        return True
        
    except Exception as e:
        print(f"❌ Windows installation failed: {e}")
        return False

def install_linux():
    """Install Tesseract on Linux"""
    print("🐧 Installing Tesseract for Linux...")
    
    commands = [
        (["sudo", "apt-get", "update"], "Updating package list..."),
        (["sudo", "apt-get", "install", "-y", "tesseract-ocr"], "Installing Tesseract..."),
    ]
    
    try:
        for cmd, desc in commands:
            print(f"🔧 {desc}")
            result = subprocess.run(cmd, check=True)
        
        print("✅ Installation complete")
        return True
        
    except subprocess.CalledProcessError:
        print("❌ Installation failed. Try manual installation:")
        print("   Ubuntu/Debian: sudo apt-get install tesseract-ocr")
        print("   CentOS/RHEL: sudo yum install tesseract")
        print("   Fedora: sudo dnf install tesseract")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def install_macos():
    """Install Tesseract on macOS"""
    print("🍎 Installing Tesseract for macOS...")
    
    # Try Homebrew
    try:
        print("🔧 Installing via Homebrew...")
        subprocess.run(["brew", "install", "tesseract"], check=True)
        print("✅ Homebrew installation complete")
        return True
    except subprocess.CalledProcessError:
        print("❌ Homebrew installation failed")
    except FileNotFoundError:
        print("❌ Homebrew not found")
    
    # Try MacPorts
    try:
        print("🔧 Installing via MacPorts...")
        subprocess.run(["sudo", "port", "install", "tesseract"], check=True)
        print("✅ MacPorts installation complete")
        return True
    except subprocess.CalledProcessError:
        print("❌ MacPorts installation failed")
    except FileNotFoundError:
        print("❌ MacPorts not found")
    
    print("\n📋 Manual installation:")
    print("1. Install Homebrew: /bin/bash -c \"$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\"")
    print("2. Run: brew install tesseract")
    return False

def main():
    """Main installer function"""
    print("="*50)
    print("🔧 TESSERACT OCR INSTALLER")
    print("="*50)
    
    # Check if already installed
    if check_tesseract():
        print("✅ Tesseract is already installed and working!")
        return
    
    print("⚠️  Tesseract not found. Starting installation...")
    
    # Detect OS and install
    system = platform.system().lower()
    
    if system == "windows":
        success = install_windows()
    elif system == "linux":
        success = install_linux()
    elif system == "darwin":  # macOS
        success = install_macos()
    else:
        print(f"❌ Unsupported operating system: {system}")
        success = False
    
    # Verify installation
    if success:
        print("\n🔍 Verifying installation...")
        if check_tesseract():
            print("🎉 Installation successful!")
        else:
            print("❌ Installation verification failed")
    else:
        print("\n📋 Manual Installation Instructions:")
        print("Visit: https://github.com/UB-Mannheim/tesseract/wiki")

if __name__ == "__main__":
    main()
