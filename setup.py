#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Setup Script — Rick Sanchez Chatbot
Configures Groq API key and installs dependencies.
"""
import subprocess
import sys

import os


def install_package(package):
    """Install a Python package via pip."""
    subprocess.check_call([sys.executable, "-m", "pip", "install", package, "-q"])


def check_and_install():
    """Check and install required packages."""
    print("\n📦 Checking dependencies...\n")
    
    required = {
        "requests": "requests",
        "rich": "rich",
    }
    
    for module, pip_name in required.items():
        try:
            __import__(module)
            print(f"  ✅  {pip_name} — already installed")
        except ImportError:
            print(f"  ⏳  Installing {pip_name}...")
            install_package(pip_name)
            print(f"  ✅  {pip_name} — installed")
    
    print("\n✅  All dependencies satisfied!\n")


def configure_api_key():
    """Interactively configure the Groq API key."""
    print("=" * 60)
    print("   🔑  Groq API Key Configuration")
    print("=" * 60)
    print("""
How to get your FREE Groq API key:
  1. Visit: https://console.groq.com
  2. Sign up (no credit card required!)
  3. Go to API Keys section
  4. Click "Create API Key"
  5. Copy the key and paste it below
  
Models available (free):
  • llama3-8b-8192    (fast, good quality)
  • llama3-70b-8192   (slower, better quality)  ← Recommended
  • mixtral-8x7b-32768 (32k context window)
""")
    
    api_key = input("Paste your Groq API key here: ").strip()
    
    if not api_key or api_key == "YOUR_GROQ_API_KEY_HERE":
        print("❌ No valid key entered. You can edit rick_chatbot.py manually.")
        return
    
    # Update rick_chatbot.py with the key
    chatbot_file = os.path.join(os.path.dirname(__file__), "rick_chatbot.py")
    
    try:
        with open(chatbot_file, "r") as f:
            content = f.read()
        
        content = content.replace(
            'GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "YOUR_GROQ_API_KEY_HERE")',
            f'GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "{api_key}")'
        )
        
        with open(chatbot_file, "w") as f:
            f.write(content)
        
        print("\n✅  API key saved to rick_chatbot.py!")
        
    except Exception as e:
        print(f"\n❌  Could not update file: {e}")
        print(f"   Manually set: GROQ_API_KEY = \"{api_key}\" in rick_chatbot.py line 39")
    
    # Also write a .env file for environment variable approach
    env_file = os.path.join(os.path.dirname(__file__), ".env")
    with open(env_file, "w") as f:
        f.write(f"GROQ_API_KEY={api_key}\n")
    print("✅  .env file created (for environment variable approach)")


def choose_model():
    """Let user choose the AI model."""
    print("\n" + "=" * 60)
    print("   🤖  Model Selection")
    print("=" * 60)
    print("""
Available Groq models (all FREE):
  1. llama3-8b-8192      — Fast responses (~1-2s), good quality
  2. llama3-70b-8192     — Slower (~3-5s), better Rick personality  ← Best
  3. mixtral-8x7b-32768  — Balanced, 32k context window
""")
    
    choice = input("Choose model [1/2/3] (default=1): ").strip()
    
    models = {
        "1": "llama3-8b-8192",
        "2": "llama3-70b-8192",
        "3": "mixtral-8x7b-32768"
    }
    
    chosen = models.get(choice, "llama3-8b-8192")
    
    chatbot_file = os.path.join(os.path.dirname(__file__), "rick_chatbot.py")
    try:
        with open(chatbot_file, "r") as f:
            content = f.read()
        
        # Replace current model
        for model in models.values():
            if f'MODEL_NAME   = "{model}"' in content:
                content = content.replace(
                    f'MODEL_NAME   = "{model}"',
                    f'MODEL_NAME   = "{chosen}"'
                )
                break
        
        with open(chatbot_file, "w") as f:
            f.write(content)
        
        print(f"\n✅  Model set to: {chosen}")
    except Exception as e:
        print(f"\n❌  Could not update model: {e}")


def main():
    print("\n" + "🧪" * 30)
    print("   RICK SANCHEZ CHATBOT — SETUP")
    print("🧪" * 30)
    
    # Step 1: Install dependencies
    check_and_install()
    
    # Step 2: Configure API key
    configure_api_key()
    
    # Step 3: Choose model
    choose_model()
    
    print("\n" + "=" * 60)
    print("   🚀  Setup Complete!")
    print("=" * 60)
    print("""
To start chatting with Rick:
  
  python rick_chatbot.py
  
Or run the GUI version:
  
  python rick_gui.py

Wubba lubba dub dub! 🧪
""")


if __name__ == "__main__":
    main()
