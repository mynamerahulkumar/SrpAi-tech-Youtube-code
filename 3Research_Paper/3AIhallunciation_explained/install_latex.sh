#!/bin/bash

# Quick LaTeX Installation for macOS
# ==================================

echo "🧮 Installing LaTeX for Mathematical Formulas"
echo "============================================="

# Check if Homebrew is installed
if ! command -v brew &> /dev/null; then
    echo "❌ Homebrew not found. Please install Homebrew first:"
    echo "   /bin/bash -c \"\$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\""
    exit 1
fi

echo "📦 Installing MacTeX via Homebrew..."
echo "⚠️  Warning: This is a large download (~4GB) and may take 15-30 minutes"
echo ""

read -p "Continue with LaTeX installation? (y/n): " confirm
if [ "$confirm" = "y" ]; then
    echo "🔄 Installing MacTeX..."
    brew install --cask mactex
    
    # Add LaTeX to PATH
    echo "🔧 Adding LaTeX to PATH..."
    echo 'export PATH="/usr/local/texlive/2023/bin/universal-darwin:$PATH"' >> ~/.zshrc
    export PATH="/usr/local/texlive/2023/bin/universal-darwin:$PATH"
    
    echo ""
    echo "✅ LaTeX installation complete!"
    echo "🔄 Please restart your terminal or run: source ~/.zshrc"
    echo "📊 You can now render mathematical formulas properly in Manim"
    echo ""
    echo "🧪 Test LaTeX installation:"
    echo "   latex --version"
    echo ""
    echo "🎬 Render with mathematical formulas:"
    echo "   manim -pql ai_hallucinations.py AIHallucinationVideo"
else
    echo "❌ LaTeX installation cancelled."
    echo "📝 The animation will still work with text-based formulas."
fi

echo ""
echo "💡 Alternative: For a lighter LaTeX installation:"
echo "   brew install texlive"
echo "   (Smaller download but fewer features)"