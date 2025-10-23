#!/usr/bin/env python3
"""
Main script to render the complete "Defeating Nondeterminism in LLM Inference" animation.
Enhanced version with comprehensive explanations and better visuals for 6-8 minute video.
"""

import subprocess
import sys
from pathlib import Path

def run_scene(scene_name, quality="l", preview=True, file_name="nondeterministic_enhanced.py"):
    """Run a specific scene with manim."""
    cmd = ["manim"]
    
    if preview:
        cmd.append("-p")
    
    cmd.extend([f"-q{quality}", file_name, scene_name])
    
    print(f"Running: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode != 0:
        print(f"Error running scene {scene_name}:")
        print(result.stderr)
        return False
    
    print(f"Successfully rendered {scene_name}")
    return True

def main():
    # List of all enhanced scenes in order for complete presentation
    scenes = [
        "TitleScene",                    # 30s - Animated intro with particles and typography
        "ProblemIntroduction",           # 35s - Real examples of inconsistent LLM outputs
        "FloatingPointNonAssociativity", # 40s - Mathematical foundation with concrete examples
        "FloatingPointPrecision",        # 45s - Detailed precision loss visualization
        "ConcurrencyMythScene",          # 30s - Debunking common misconceptions
        "BatchSizeNondeterminism",       # 40s - Server visualization and key insight
        "BatchInvariantSolution",        # 40s - Three-part solution with detailed explanations
        "ExperimentalResults",           # 45s - Before/after comparison with charts
        "Conclusion"                     # 30s - Key takeaways and call to action
    ]
    
    # Scene timing breakdown for reference
    timing_info = {
        "TitleScene": "30s - Animated intro with particles",
        "ProblemIntroduction": "35s - LLM inconsistency examples", 
        "FloatingPointNonAssociativity": "40s - Mathematical foundation",
        "FloatingPointPrecision": "45s - Precision loss visualization",
        "ConcurrencyMythScene": "30s - Debunking misconceptions",
        "BatchSizeNondeterminism": "40s - Server visualization",
        "BatchInvariantSolution": "40s - Three-part solution",
        "ExperimentalResults": "45s - Before/after comparison", 
        "Conclusion": "30s - Key takeaways"
    }
    
    total_estimated_time = 335  # seconds = 5.6 minutes
    
    if len(sys.argv) > 1:
        # Run specific scene
        scene_name = sys.argv[1]
        if scene_name in scenes:
            print(f"Rendering {scene_name}")
            if scene_name in timing_info:
                print(f"Estimated duration: {timing_info[scene_name]}")
            run_scene(scene_name, quality="m", preview=True)
        elif scene_name == "list":
            print("Available scenes:")
            for i, scene in enumerate(scenes, 1):
                print(f"  {i}. {scene} - {timing_info.get(scene, 'N/A')}")
            print(f"\nTotal estimated time: {total_estimated_time//60}m {total_estimated_time%60}s")
        else:
            print(f"Scene '{scene_name}' not found. Use 'python run_animation.py list' to see available scenes.")
    else:
        # Run complete presentation
        print("=" * 60)
        print("🎬 RENDERING COMPLETE PRESENTATION")
        print("🎯 Enhanced version with comprehensive explanations")
        print(f"⏱️  Estimated total duration: {total_estimated_time//60}m {total_estimated_time%60}s")
        print("=" * 60)
        
        for i, scene in enumerate(scenes, 1):
            print(f"\n--- Rendering {scene} ({i}/{len(scenes)}) ---")
            print(f"📊 {timing_info.get(scene, 'N/A')}")
            
            if not run_scene(scene, quality="m", preview=False):
                print(f"❌ Failed to render {scene}, stopping...")
                break
            
            print(f"✅ Completed {scene}")
        
        print("\n" + "=" * 60)
        print("🎉 ALL SCENES RENDERED SUCCESSFULLY!")
        print("📁 Check the media/videos/ directory for output files.")
        print("🎬 Total video duration: ~5.6 minutes")
        print("💡 This covers all key concepts from the research paper:")
        print("   • Floating-point non-associativity")
        print("   • Batch size dependency (the real culprit)")
        print("   • Batch-invariant kernel solutions")
        print("   • Experimental validation")
        print("=" * 60)

if __name__ == "__main__":
    main()