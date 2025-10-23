#!/usr/bin/env python3
"""
Quick Start Guide for AI Hallucinations Manim Animation
=======================================================

This script helps you get started quickly with rendering the AI hallucinations video.
"""

import os
import sys
import subprocess
from pathlib import Path

def check_dependencies():
    """Check if required dependencies are installed"""
    print("🔍 Checking dependencies...")
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ required. Current version:", sys.version)
        return False
    
    print("✅ Python version OK:", sys.version.split()[0])
    
    # Check if we're in a virtual environment
    if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print("✅ Virtual environment detected")
    else:
        print("⚠️  Not in a virtual environment. Consider using one.")
    
    # Check if manim is installed
    try:
        import manim
        print(f"✅ Manim installed: {manim.__version__}")
        return True
    except ImportError:
        print("❌ Manim not installed. Run: pip install manim")
        return False

def show_quick_commands():
    """Show quick command options"""
    print("\n🚀 Quick Render Commands:")
    print("=" * 50)
    
    commands = [
        ("Preview (Fast)", "manim -pql ai_hallucinations.py AIHallucinationVideo"),
        ("High Quality", "manim -pqh ai_hallucinations.py AIHallucinationVideo"),
        ("No Cache (Debug)", "manim -pql --disable_caching ai_hallucinations.py AIHallucinationVideo"),
        ("Test Scene 1 Only", "manim -pql test_scenes.py TestScene1"),
        ("Test Scene 2 Only", "manim -pql test_scenes.py TestScene2"),
    ]
    
    for description, command in commands:
        print(f"\n📹 {description}:")
        print(f"   {command}")
    
    print(f"\n📁 Output folder: {Path.cwd()}/media/videos/")

def estimate_render_time():
    """Estimate rendering time"""
    print("\n⏱️  Estimated Render Times:")
    print("=" * 30)
    print("Preview Quality (-pql):  2-5 minutes")
    print("High Quality (-pqh):     8-15 minutes")
    print("Individual Scenes:       30-90 seconds each")
    print("\n💡 Tip: Always test with preview quality first!")

def show_customization_tips():
    """Show customization tips"""
    print("\n🎨 Customization Tips:")
    print("=" * 25)
    print("• Modify colors in ai_hallucinations.py (search for 'color=')")
    print("• Adjust timing by changing 'self.wait()' values")
    print("• Add your branding by modifying text content")
    print("• Test individual scenes using test_scenes.py")
    print("• Check manim.cfg for output settings")

def main():
    """Main function"""
    print("🎬 AI Hallucinations Manim Animation")
    print("====================================")
    
    if not check_dependencies():
        print("\n❌ Dependencies not met. Please install requirements first:")
        print("   pip install -r requirements.txt")
        return
    
    show_quick_commands()
    estimate_render_time()
    show_customization_tips()
    
    print("\n🎯 Ready to create viral AI education content!")
    print("Need help? Check README.md for detailed instructions.")

if __name__ == "__main__":
    main()