#!/usr/bin/env python3
"""
Installation script for Voice Agent dependencies
"""

import subprocess
import sys
import os

def run_command(command, description):
    """Run a shell command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed:")
        print(f"Error: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8+ is required")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python version {version.major}.{version.minor}.{version.micro} is compatible")
    return True

def install_system_dependencies():
    """Install system dependencies based on platform"""
    import platform
    system = platform.system()
    
    if system == "Darwin":  # macOS
        print("🍎 Detected macOS")
        if subprocess.run("which brew", shell=True, capture_output=True).returncode == 0:
            return run_command("brew install portaudio", "Installing PortAudio via Homebrew")
        else:
            print("⚠️  Homebrew not found. Please install PortAudio manually:")
            print("   brew install portaudio")
            return False
    
    elif system == "Linux":
        print("🐧 Detected Linux")
        # Try different package managers
        if subprocess.run("which apt-get", shell=True, capture_output=True).returncode == 0:
            return run_command("sudo apt-get update && sudo apt-get install -y python3-pyaudio portaudio19-dev", 
                             "Installing PortAudio via apt-get")
        elif subprocess.run("which yum", shell=True, capture_output=True).returncode == 0:
            return run_command("sudo yum install -y portaudio-devel", 
                             "Installing PortAudio via yum")
        else:
            print("⚠️  Package manager not detected. Please install PortAudio manually")
            return False
    
    else:
        print(f"🖥️  Detected {system}")
        print("⚠️  Automatic installation not supported for this platform")
        print("Please install PortAudio manually for PyAudio support")
        return False

def main():
    """Main installation process"""
    print("Voice Agent Installation Script")
    print("==============================\n")
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install system dependencies
    print("\nStep 1: Installing system dependencies")
    install_system_dependencies()
    
    # Install Python dependencies
    print("\nStep 2: Installing Python dependencies")
    if not run_command("pip install -r requirements.txt", "Installing Python packages"):
        print("Trying with --user flag...")
        if not run_command("pip install --user -r requirements.txt", "Installing Python packages (user mode)"):
            print("❌ Failed to install Python dependencies")
            print("Please try manually: pip install -r requirements.txt")
            sys.exit(1)
    
    # Check OpenAI API key
    print("\nStep 3: Checking configuration")
    if os.getenv("OPENAI_API_KEY"):
        print("✅ OPENAI_API_KEY environment variable found")
    else:
        print("⚠️  OPENAI_API_KEY not found")
        print("Please set your OpenAI API key:")
        print("export OPENAI_API_KEY='your-api-key-here'")
        print("Or create a .env file with: OPENAI_API_KEY=your-api-key-here")
    
    print("\n🎉 Installation complete!")
    print("\nNext steps:")
    print("1. Set your OpenAI API key (if not already done)")
    print("2. Run: python demo.py")
    print("3. Choose voice mode or text mode to test the agent")

if __name__ == "__main__":
    main()

