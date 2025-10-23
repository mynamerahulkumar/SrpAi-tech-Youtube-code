"""
Test script to render a sample section of the GPU vs CPU animation
"""

from gpu_vs_cpu_animation import Introduction
from manim import *

class TestScene(Scene):
    """Quick test scene to verify animation functionality"""
    def construct(self):
        self.camera.background_color = "#1e1e1e"
        
        # Simple test animation
        title = Text("GPU vs CPU Animation Test", font_size=36, color=WHITE)
        subtitle = Text("Animation system is working!", font_size=24, color=GREEN)
        
        self.play(Write(title))
        self.play(Write(subtitle.next_to(title, DOWN)))
        self.wait(1)
        
        # Test colors
        cpu_text = Text("CPU", font_size=32, color=BLUE)
        gpu_text = Text("GPU", font_size=32, color=GREEN)
        
        self.play(
            Transform(title, cpu_text.shift(LEFT * 2)),
            Transform(subtitle, gpu_text.shift(RIGHT * 2))
        )
        self.wait(2)

if __name__ == "__main__":
    # This would be used to render: manim test_animation.py TestScene -pql
    pass