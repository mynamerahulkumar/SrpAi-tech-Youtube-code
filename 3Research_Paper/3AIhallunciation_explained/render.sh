#!/bin/bash

# One-Click Render Script for AI Hallucinations Video
# ===================================================

echo "🎬 AI Hallucinations - One-Click Render"
echo "========================================"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "🔧 Setting up project..."
    ./setup.sh
fi

# Activate virtual environment
echo "🔌 Activating environment..."
source venv/bin/activate

# Check if user wants preview or high quality
echo ""
echo "Choose render quality:"
echo "1) Preview (Fast - 2-5 minutes)"
echo "2) High Quality (Slow - 8-15 minutes)"
echo "3) Test Scene 1 Only (30 seconds)"
echo ""
read -p "Enter choice (1-3): " choice

case $choice in
    1)
        echo "🎬 Rendering preview quality..."
        manim -pql ai_hallucinations.py AIHallucinationVideo
        ;;
    2)
        echo "🎬 Rendering high quality (this will take a while)..."
        manim -pqh ai_hallucinations.py AIHallucinationVideo
        ;;
    3)
        echo "🎬 Testing Scene 1 only..."
        manim -pql test_scenes.py TestScene1
        ;;
    *)
        echo "❌ Invalid choice. Defaulting to preview..."
        manim -pql ai_hallucinations.py AIHallucinationVideo
        ;;
esac

# Show output location
echo ""
echo "✅ Rendering complete!"
echo "📁 Video saved in: media/videos/"
echo "🎯 Upload to YouTube and watch it go viral! 🚀"

# Open output folder (macOS)
if command -v open &> /dev/null; then
    read -p "Open output folder? (y/n): " open_folder
    if [ "$open_folder" = "y" ]; then
        open media/videos/
    fi
fi