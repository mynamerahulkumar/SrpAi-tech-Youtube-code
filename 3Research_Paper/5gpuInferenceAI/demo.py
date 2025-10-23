#!/usr/bin/env python3
"""
Demo Script for GPU vs CPU Animation
===================================

This script demonstrates how to render different scenes and provides
examples of customization and usage.

Usage:
    python demo.py --scene Introduction --quality low
    python demo.py --scene FullAnimation --quality high
    python demo.py --help
"""

import argparse
import subprocess
import sys
import os
from pathlib import Path

# Available scenes
SCENES = [
    "Introduction",
    "CPUBasics", 
    "GPUBasics",
    "AIInferenceExample",
    "RealWorldApplications",
    "MemoryAndArchitecture",
    "WhenToUseWhat",
    "Conclusion",
    "FullAnimation"
]

# Quality presets
QUALITY_PRESETS = {
    "low": "-pql",      # 480p, 15fps
    "medium": "-pqm",   # 720p, 30fps  
    "high": "-pqh",     # 1080p, 60fps
    "4k": "-pqk"        # 2160p, 60fps
}

def get_python_path():
    """Get the correct Python path for the virtual environment"""
    venv_python = Path(".venv/bin/python")
    if venv_python.exists():
        return str(venv_python)
    return "python"

def render_scene(scene_name, quality="medium", preview=True):
    """Render a specific scene with given quality settings"""
    
    if scene_name not in SCENES:
        print(f"❌ Error: Scene '{scene_name}' not found.")
        print(f"Available scenes: {', '.join(SCENES)}")
        return False
    
    if quality not in QUALITY_PRESETS:
        print(f"❌ Error: Quality '{quality}' not recognized.")
        print(f"Available qualities: {', '.join(QUALITY_PRESETS.keys())}")
        return False
    
    python_path = get_python_path()
    quality_flag = QUALITY_PRESETS[quality]
    preview_flag = "-p" if preview else ""
    
    command = [
        python_path, "-m", "manim",
        "gpu_vs_cpu_animation.py",
        scene_name,
        quality_flag
    ]
    
    if preview:
        command.append("-p")
    
    print(f"🎬 Rendering {scene_name} with {quality} quality...")
    print(f"Command: {' '.join(command)}")
    
    try:
        result = subprocess.run(command, check=True, capture_output=True, text=True)
        print("✅ Rendering completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Rendering failed with error code {e.returncode}")
        print(f"Error output: {e.stderr}")
        return False
    except FileNotFoundError:
        print("❌ Error: Python or Manim not found. Make sure your environment is set up correctly.")
        return False

def list_scenes():
    """List all available scenes with descriptions"""
    scene_descriptions = {
        "Introduction": "Title, hook, and AI inference definition (30s)",
        "CPUBasics": "CPU architecture and sequential processing (60s)",
        "GPUBasics": "GPU architecture and parallel processing (60s)", 
        "AIInferenceExample": "Matrix multiplication performance comparison (90s)",
        "RealWorldApplications": "ChatGPT, image recognition examples (90s)",
        "MemoryAndArchitecture": "Memory bandwidth and core comparisons (60s)",
        "WhenToUseWhat": "Decision tree for CPU vs GPU choice (60s)",
        "Conclusion": "Key takeaways and call to action (30s)",
        "FullAnimation": "Complete 6-8 minute animation (all scenes)"
    }
    
    print("\n📋 Available Scenes:")
    print("=" * 60)
    for scene in SCENES:
        description = scene_descriptions.get(scene, "No description available")
        print(f"• {scene:<20} - {description}")
    print()

def show_examples():
    """Show usage examples"""
    print("\n💡 Usage Examples:")
    print("=" * 50)
    print("# Quick test render:")
    print("python demo.py --scene Introduction --quality low")
    print()
    print("# High quality single scene:")
    print("python demo.py --scene CPUBasics --quality high")
    print()
    print("# Full animation for YouTube:")
    print("python demo.py --scene FullAnimation --quality high --no-preview")
    print()
    print("# 4K quality for production:")
    print("python demo.py --scene FullAnimation --quality 4k --no-preview")
    print()

def check_dependencies():
    """Check if all required dependencies are installed"""
    print("🔍 Checking dependencies...")
    
    # Check Python
    python_path = get_python_path()
    try:
        result = subprocess.run([python_path, "--version"], capture_output=True, text=True)
        print(f"✅ Python: {result.stdout.strip()}")
    except FileNotFoundError:
        print("❌ Python not found")
        return False
    
    # Check Manim
    try:
        result = subprocess.run([python_path, "-c", "import manim; print(f'Manim {manim.__version__}')"], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ {result.stdout.strip()}")
        else:
            print("❌ Manim not installed or not working")
            return False
    except Exception:
        print("❌ Error checking Manim")
        return False
    
    # Check FFmpeg
    try:
        result = subprocess.run(["ffmpeg", "-version"], capture_output=True, text=True)
        if result.returncode == 0:
            version_line = result.stdout.split('\n')[0]
            print(f"✅ {version_line}")
        else:
            print("⚠️  FFmpeg not found (may cause rendering issues)")
    except FileNotFoundError:
        print("⚠️  FFmpeg not found (may cause rendering issues)")
    
    print("✅ Dependency check completed!")
    return True

def main():
    parser = argparse.ArgumentParser(
        description="Demo script for GPU vs CPU Manim Animation",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python demo.py --scene Introduction --quality low
  python demo.py --scene FullAnimation --quality high --no-preview
  python demo.py --list-scenes
  python demo.py --check-deps
        """
    )
    
    parser.add_argument("--scene", "-s", choices=SCENES,
                       help="Scene to render")
    parser.add_argument("--quality", "-q", choices=list(QUALITY_PRESETS.keys()),
                       default="medium", help="Rendering quality (default: medium)")
    parser.add_argument("--no-preview", action="store_true",
                       help="Don't open preview after rendering")
    parser.add_argument("--list-scenes", action="store_true",
                       help="List all available scenes")
    parser.add_argument("--check-deps", action="store_true",
                       help="Check if dependencies are installed")
    parser.add_argument("--examples", action="store_true",
                       help="Show usage examples")
    
    args = parser.parse_args()
    
    # Handle special commands
    if args.list_scenes:
        list_scenes()
        return
    
    if args.check_deps:
        check_dependencies()
        return
    
    if args.examples:
        show_examples()
        return
    
    # Main rendering logic
    if not args.scene:
        print("❌ Error: Please specify a scene to render.")
        print("Use --list-scenes to see available scenes.")
        print("Use --help for full usage information.")
        return
    
    # Check dependencies before rendering
    if not check_dependencies():
        print("\n❌ Dependency check failed. Please fix the issues above.")
        return
    
    # Render the scene
    preview = not args.no_preview
    success = render_scene(args.scene, args.quality, preview)
    
    if success:
        print(f"\n🎉 Successfully rendered {args.scene}!")
        print("📁 Check the 'media/videos/' directory for output files.")
        if preview:
            print("🎥 Preview should open automatically.")
    else:
        print(f"\n❌ Failed to render {args.scene}")
        sys.exit(1)

if __name__ == "__main__":
    main()