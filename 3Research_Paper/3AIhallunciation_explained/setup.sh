#!/bin/bash

# AI Hallucinations Manim Video - Setup Script
# ============================================

echo "🎬 Setting up AI Hallucinations Manim Animation Project"
echo "======================================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed."
    echo "Please install Python 3.8+ and try again."
    exit 1
fi

echo "✅ Python found: $(python3 --version)"

# Check for LaTeX (needed for mathematical formulas)
if ! command -v latex &> /dev/null; then
    echo "⚠️  LaTeX not found. Mathematical formulas will use text rendering."
    echo "   For better math rendering, install LaTeX:"
    echo "   • macOS: brew install --cask mactex"
    echo "   • Linux: sudo apt-get install texlive-full"
    echo "   • Windows: Download from https://miktex.org/"
    echo ""
else
    echo "✅ LaTeX found - mathematical formulas will render properly"
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "🔧 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "📦 Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "📚 Installing dependencies..."
pip install -r requirements.txt

# Install additional dependencies for better video quality
echo "🎨 Installing additional video dependencies..."
pip install ffmpeg-python

echo ""
echo "✅ Setup complete! 🎉"
echo ""
echo "📋 Mathematical Formulas Note:"
echo "   • With LaTeX: Full mathematical notation rendering"
echo "   • Without LaTeX: Text-based formulas (still functional)"
echo ""
echo "🚀 To render the video:"
echo "   1. Activate the virtual environment: source venv/bin/activate"
echo "   2. For high quality: manim -pqh ai_hallucinations.py AIHallucinationVideo"
echo "   3. For preview: manim -pql ai_hallucinations.py AIHallucinationVideo"
echo ""
echo "📁 Output will be in: media/videos/ai_hallucinations/1080p60/"
echo ""
echo "⚡ Quick preview render:"
echo "   manim -pql --disable_caching ai_hallucinations.py AIHallucinationVideo"
echo ""
echo "🎯 For specific scenes only (faster testing):"
echo "   manim -pql ai_hallucinations.py AIHallucinationVideo --section_from scene_1_hook_introduction --section_to scene_1_hook_introduction"