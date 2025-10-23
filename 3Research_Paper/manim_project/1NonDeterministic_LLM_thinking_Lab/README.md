# Defeating Nondeterminism in LLM Inference - Manim Animation

This project creates a comprehensive animated explanation of the paper "Defeating Nondeterminism in LLM Inference" using Manim.

## 🎯 What This Animation Covers

The animation explains these key concepts through visual demonstrations:

1. **Floating-Point Non-Associativity**: The root cause of numerical differences
2. **Batch Size Dependency**: How varying server load causes nondeterminism
3. **Kernel Parallelization Strategies**: Data-parallel vs split-reduction approaches
4. **Batch-Invariant Solutions**: Technical solutions for each operation type
5. **Experimental Results**: Real-world impact and performance measurements

## 🚀 Quick Start

### 1. Install uv (if not already installed)

```sh
pip install uv
```

### 2. Create and activate a virtual environment with uv

```sh
cd manim_project
uv venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```sh
uv pip install -r requirements.txt
```

### 4. Render the animations

#### Option A: Render all scenes sequentially
```sh
python run_animation.py
```

#### Option B: Render individual scenes
```sh
# Quick preview (low quality)
manim -pql hello_manim.py TitleScene

# High quality render
manim -pqh hello_manim.py FloatingPointNonAssociativity

# All available scenes:
python run_animation.py TitleScene
python run_animation.py FloatingPointNonAssociativity
python run_animation.py FloatingPointPrecision
python run_animation.py BatchSizeNondeterminism
python run_animation.py DataParallelStrategy
python run_animation.py SplitReductionProblem
python run_animation.py BatchInvariantSolution
python run_animation.py ExperimentalResults
python run_animation.py Conclusion
```

## 📁 Project Structure

```
manim_project/
├── hello_manim.py          # Main animation scenes
├── run_animation.py        # Helper script to render scenes
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## 🎬 Scene Descriptions

### 1. TitleScene
Introduction to the topic with animated title and subtitle.

### 2. FloatingPointNonAssociativity
Demonstrates the mathematical inequality `(a+b)+c ≠ a+(b+c)` with concrete Python examples.

### 3. FloatingPointPrecision
Explains floating-point representation and why precision loss occurs when adding numbers with different exponents.

### 4. BatchSizeNondeterminism
Visualizes how server load (batch size) leads to different numerical results for identical requests.

### 5. DataParallelStrategy
Shows the preferred parallelization approach where each core handles complete reductions.

### 6. SplitReductionProblem
Illustrates why splitting reductions across cores breaks determinism.

### 7. BatchInvariantSolution
Presents the three key strategies for achieving batch invariance in RMSNorm, MatMul, and Attention.

### 8. ExperimentalResults
Displays the paper's experimental findings: 80 unique outputs reduced to 1 deterministic result.

### 9. Conclusion
Summarizes key insights and the importance of deterministic LLM inference.

## 🎨 Customization

You can modify the animations by editing `hello_manim.py`. Each scene is a separate class that can be customized:

- Adjust colors, fonts, and timing
- Add new visual elements
- Modify explanatory text
- Change animation sequences

## 🔧 Troubleshooting

If you encounter issues:

1. **Manim not found**: Ensure you've activated the virtual environment and installed dependencies
2. **LaTeX errors**: Some systems may need additional LaTeX packages for math rendering
3. **Performance issues**: Use lower quality settings (`-ql`) for faster preview renders

## 📚 References

Based on the paper:
- "Defeating Nondeterminism in LLM Inference" by Horace He and Thinking Machines Lab
- Original paper: https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/

## 🤝 Contributing

Feel free to improve the animations by:
- Adding more detailed visualizations
- Improving explanations
- Adding new scenes for related concepts
- Optimizing rendering performance
