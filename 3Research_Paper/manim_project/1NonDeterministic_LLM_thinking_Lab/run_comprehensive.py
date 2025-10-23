#!/usr/bin/env python3
"""
Comprehensive LLM Non-determinism Presentation Runner
Creates a complete 9+ minute educational video covering all aspects of the blog post
"""

import subprocess
import sys
import time
from pathlib import Path

def run_manim_command(scene_class, output_name=None, quality="medium_quality"):
    """Run manim command with proper error handling"""
    if output_name:
        cmd = [
            "manim", 
            "-p",  # Preview after rendering
            f"--{quality}",
            "comprehensive_presentation.py",
            scene_class,
            "-o", f"{output_name}.mp4"
        ]
    else:
        cmd = [
            "manim", 
            "-p",  # Preview after rendering
            f"--{quality}",
            "comprehensive_presentation.py",
            scene_class
        ]
    
    print(f"🎬 Running: {' '.join(cmd)}")
    print(f"⏱️  Starting render at: {time.strftime('%H:%M:%S')}")
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=1800)  # 30 min timeout
        
        if result.returncode == 0:
            print(f"✅ Successfully rendered {scene_class}")
            print(f"⏱️  Completed at: {time.strftime('%H:%M:%S')}")
            return True
        else:
            print(f"❌ Error rendering {scene_class}")
            print(f"STDOUT: {result.stdout}")
            print(f"STDERR: {result.stderr}")
            return False
            
    except subprocess.TimeoutExpired:
        print(f"⏰ Timeout rendering {scene_class} (30 minutes)")
        return False
    except Exception as e:
        print(f"🚨 Exception rendering {scene_class}: {e}")
        return False

def main():
    """Main execution function"""
    print("🎯 Comprehensive LLM Non-determinism Presentation")
    print("📊 Estimated duration: 9+ minutes")
    print("🎨 Quality: 1080p30 with professional animations")
    print("=" * 60)
    
    # Check if files exist
    script_path = Path("comprehensive_presentation.py")
    if not script_path.exists():
        print("❌ Script file not found: comprehensive_presentation.py")
        return 1
    
    config_path = Path("manim.cfg")
    if not config_path.exists():
        print("⚠️  Config file not found: manim.cfg")
        print("Using default Manim configuration")
    
    # Scene information
    scenes_info = {
        "ComprehensiveLLMPresentation": {
            "description": "Complete 9+ minute presentation covering all concepts",
            "estimated_time": "9.25 minutes",
            "content": [
                "1. Title & Introduction (60s)",
                "2. Problem Definition with real examples (45s)", 
                "3. Floating-point mathematics foundation (90s)",
                "4. Debunking concurrency myths (45s)",
                "5. Batch size dependency analysis (75s)",
                "6. Kernel behavior deep dive (60s)",
                "7. Solution architecture (75s)",
                "8. Experimental validation (45s)",
                "9. Real-world impact (30s)",
                "10. Conclusion & credits (30s)"
            ]
        }
    }
    
    # Display scene options
    print("📋 Available scenes:")
    for scene, info in scenes_info.items():
        print(f"\n🎬 {scene}")
        print(f"   ⏱️  Duration: {info['estimated_time']}")
        print(f"   📝 Description: {info['description']}")
        print("   📚 Content sections:")
        for content in info['content']:
            print(f"      • {content}")
    
    print("\n" + "=" * 60)
    
    # Get user choice
    choice = input("Enter scene name (or 'complete' for full presentation): ").strip()
    
    if choice.lower() == 'complete' or choice == 'ComprehensiveLLMPresentation':
        scene_name = 'ComprehensiveLLMPresentation'
        output_name = 'comprehensive_llm_nondeterminism'
    elif choice in scenes_info:
        scene_name = choice
        output_name = choice.lower()
    else:
        print(f"❌ Invalid choice: {choice}")
        print(f"Available options: {list(scenes_info.keys())} or 'complete'")
        return 1
    
    # Quality selection
    quality_choice = input("Quality (low/medium/high) [medium]: ").strip().lower()
    quality_map = {
        'low': 'low_quality',
        'medium': 'medium_quality', 
        'high': 'high_quality',
        '': 'medium_quality'
    }
    quality = quality_map.get(quality_choice, 'medium_quality')
    
    print(f"\n🚀 Starting render of {scene_name}")
    print(f"📺 Quality: {quality}")
    print(f"💾 Output: {output_name}.mp4")
    print("⏳ This may take several minutes...")
    print("=" * 60)
    
    # Start timing
    start_time = time.time()
    
    # Render the scene
    success = run_manim_command(scene_name, output_name, quality)
    
    # Calculate duration
    end_time = time.time()
    duration = end_time - start_time
    duration_mins = duration / 60
    
    print("\n" + "=" * 60)
    if success:
        print(f"🎉 Render completed successfully!")
        print(f"⏱️  Total render time: {duration_mins:.1f} minutes")
        print(f"📁 Output location: videos/{quality}/{output_name}.mp4")
        print(f"🎬 Video content: {scenes_info[scene_name]['description']}")
        print(f"📏 Expected duration: {scenes_info[scene_name]['estimated_time']}")
        
        # Check if video file exists
        video_path = Path(f"videos/{quality}/{output_name}.mp4")
        if video_path.exists():
            file_size = video_path.stat().st_size / (1024 * 1024)  # MB
            print(f"📊 File size: {file_size:.1f} MB")
        
        print("\n🔍 Concepts covered:")
        for content in scenes_info[scene_name]['content']:
            print(f"   ✅ {content}")
            
        return 0
    else:
        print(f"💥 Render failed after {duration_mins:.1f} minutes")
        print("🔧 Try checking:")
        print("   • Python environment is configured")
        print("   • All dependencies are installed") 
        print("   • manim.cfg is properly formatted")
        print("   • System has sufficient memory")
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)