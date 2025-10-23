"""
Animation Utilities for GPU vs CPU Manim Animation
=================================================

This module contains helper functions, custom animations, and utilities
to make the main animation more modular and reusable.

Author: AI Assistant
"""

from manim import *
import numpy as np

# Color constants
CPU_COLOR = BLUE
GPU_COLOR = GREEN
BACKGROUND_COLOR = "#1e1e1e"
ACCENT_COLOR = YELLOW
TEXT_COLOR = WHITE
SUCCESS_COLOR = "#00FF00"
ERROR_COLOR = "#FF4444"

class AnimationUtils:
    """Utility class for common animation patterns"""
    
    @staticmethod
    def create_section_title(text, color=TEXT_COLOR, font_size=40):
        """Create a standardized section title"""
        return Text(text, font_size=font_size, color=color).to_edge(UP)
    
    @staticmethod
    def create_fade_transition(scene, mobjects, duration=1):
        """Create smooth fade transition between scenes"""
        scene.play(*[FadeOut(obj) for obj in mobjects], run_time=duration)
    
    @staticmethod
    def create_progress_bar(current_section, total_sections):
        """Create a progress indicator for the video"""
        progress_bg = Rectangle(width=6, height=0.1, color=GRAY, fill_opacity=0.3)
        progress_fill = Rectangle(
            width=6 * (current_section / total_sections), 
            height=0.1, 
            color=ACCENT_COLOR, 
            fill_opacity=0.8
        ).align_to(progress_bg, LEFT)
        
        progress_text = Text(
            f"{current_section}/{total_sections}", 
            font_size=16, 
            color=TEXT_COLOR
        ).next_to(progress_bg, RIGHT, buff=0.2)
        
        return VGroup(progress_bg, progress_fill, progress_text).to_edge(DOWN, buff=0.1)
    
    @staticmethod
    def create_cpu_visualization(core_count=8, size=3):
        """Create a standardized CPU visualization"""
        cpu_outline = RoundedRectangle(
            width=size, height=size * 0.75,
            corner_radius=0.2,
            color=CPU_COLOR,
            fill_opacity=0.1
        )
        
        # Arrange cores in a grid
        rows = int(np.sqrt(core_count))
        cols = int(np.ceil(core_count / rows))
        
        cores = VGroup()
        core_radius = min(0.3, size / (max(rows, cols) * 3))
        
        for i in range(rows):
            for j in range(cols):
                if i * cols + j < core_count:
                    core = Circle(
                        radius=core_radius,
                        color=CPU_COLOR,
                        fill_opacity=0.8
                    ).move_to(cpu_outline.get_center() + 
                             np.array([
                                 (-size/2 + (j+0.5)*size/cols), 
                                 (size*0.375 - (i+0.5)*size*0.75/rows), 
                                 0
                             ]))
                    cores.add(core)
        
        cpu_label = Text("CPU", font_size=24, color=CPU_COLOR).next_to(cpu_outline, UP)
        core_count_label = Text(f"{core_count} Cores", font_size=16, color=CPU_COLOR).next_to(cpu_outline, DOWN)
        
        return VGroup(cpu_outline, cores, cpu_label, core_count_label)
    
    @staticmethod
    def create_gpu_visualization(core_count=3584, size=4):
        """Create a standardized GPU visualization with many small cores"""
        gpu_outline = RoundedRectangle(
            width=size, height=size * 0.8,
            corner_radius=0.2,
            color=GPU_COLOR,
            fill_opacity=0.1
        )
        
        # Create a grid representation (not all cores, just a sample)
        display_cores = min(400, core_count)  # Limit for visual clarity
        grid_size = int(np.sqrt(display_cores))
        
        cores = VGroup()
        core_radius = size / (grid_size * 8)  # Much smaller cores
        
        for i in range(grid_size):
            for j in range(grid_size):
                core = Circle(
                    radius=core_radius,
                    color=GPU_COLOR,
                    fill_opacity=0.6,
                    stroke_width=0.5
                ).move_to(gpu_outline.get_center() + 
                         np.array([
                             (-size/2 + (j+0.5)*size/grid_size), 
                             (size*0.4 - (i+0.5)*size*0.8/grid_size), 
                             0
                         ]))
                cores.add(core)
        
        gpu_label = Text("NVIDIA GPU", font_size=24, color=GPU_COLOR).next_to(gpu_outline, UP)
        core_count_label = Text(f"{core_count:,} CUDA Cores", font_size=16, color=GPU_COLOR).next_to(gpu_outline, DOWN)
        
        return VGroup(gpu_outline, cores, gpu_label, core_count_label)
    
    @staticmethod
    def create_performance_counter(start_value, end_value, duration=2, color=ACCENT_COLOR):
        """Create an animated performance counter"""
        counter = DecimalNumber(
            start_value,
            num_decimal_places=0,
            font_size=36,
            color=color
        )
        
        return counter, counter.animate(run_time=duration).set_value(end_value)
    
    @staticmethod
    def create_matrix_multiplication_viz():
        """Create a visual representation of matrix multiplication"""
        # Matrix A
        matrix_a = VGroup()
        for i in range(3):
            for j in range(3):
                cell = Square(side_length=0.3, color=BLUE, fill_opacity=0.3)
                cell.move_to(np.array([-2 + j*0.35, 1 - i*0.35, 0]))
                matrix_a.add(cell)
        
        # Matrix B
        matrix_b = VGroup()
        for i in range(3):
            for j in range(3):
                cell = Square(side_length=0.3, color=RED, fill_opacity=0.3)
                cell.move_to(np.array([0 + j*0.35, 1 - i*0.35, 0]))
                matrix_b.add(cell)
        
        # Result Matrix
        matrix_c = VGroup()
        for i in range(3):
            for j in range(3):
                cell = Square(side_length=0.3, color=GREEN, fill_opacity=0.3)
                cell.move_to(np.array([2 + j*0.35, 1 - i*0.35, 0]))
                matrix_c.add(cell)
        
        # Operators
        multiply_sign = Text("×", font_size=36, color=TEXT_COLOR).move_to(np.array([-0.7, 0.3, 0]))
        equals_sign = Text("=", font_size=36, color=TEXT_COLOR).move_to(np.array([1.3, 0.3, 0]))
        
        # Labels
        label_a = Text("A", font_size=24, color=BLUE).next_to(matrix_a, UP)
        label_b = Text("B", font_size=24, color=RED).next_to(matrix_b, UP)
        label_c = Text("C", font_size=24, color=GREEN).next_to(matrix_c, UP)
        
        return VGroup(matrix_a, matrix_b, matrix_c, multiply_sign, equals_sign, label_a, label_b, label_c)

class CustomAnimations:
    """Custom animation classes for specific effects"""
    
    @staticmethod
    def wave_creation(mobjects, wave_speed=0.1):
        """Create a wave effect for multiple objects"""
        animations = []
        for i, obj in enumerate(mobjects):
            animations.append(
                AnimationGroup(
                    Wait(i * wave_speed),
                    Create(obj),
                    lag_ratio=0
                )
            )
        return animations
    
    @staticmethod
    def parallel_highlight(cores, problems, highlight_color=ACCENT_COLOR):
        """Highlight multiple cores and problems simultaneously"""
        core_animations = [core.animate.set_color(highlight_color) for core in cores]
        problem_animations = [problem.animate.set_color(highlight_color) for problem in problems]
        return core_animations + problem_animations

class PerformanceMetrics:
    """Class for handling performance data and visualizations"""
    
    # Real-world performance data based on research
    METRICS = {
        'matrix_multiplication': {
            'cpu_time_ms': 200,
            'gpu_time_ms': 2,
            'speedup': 100
        },
        'inference_throughput': {
            'cpu_requests_per_sec': 10,
            'gpu_requests_per_sec': 1000,
            'speedup': 100
        },
        'memory_bandwidth': {
            'cpu_gb_per_sec': 100,
            'gpu_gb_per_sec': 1500,
            'speedup': 15
        },
        'core_count': {
            'cpu_cores': 16,
            'gpu_cores': 3584,
            'ratio': 224
        }
    }
    
    @staticmethod
    def get_metric(category, metric_type):
        """Get specific performance metric"""
        return PerformanceMetrics.METRICS.get(category, {}).get(metric_type, 0)
    
    @staticmethod
    def create_comparison_chart(category, position=ORIGIN):
        """Create a visual comparison chart for metrics"""
        data = PerformanceMetrics.METRICS.get(category, {})
        
        if not data:
            return VGroup()
        
        # Get CPU and GPU values
        cpu_key = [k for k in data.keys() if 'cpu' in k][0]
        gpu_key = [k for k in data.keys() if 'gpu' in k][0]
        
        cpu_value = data[cpu_key]
        gpu_value = data[gpu_key]
        
        # Create bars
        max_value = max(cpu_value, gpu_value)
        cpu_height = (cpu_value / max_value) * 2
        gpu_height = (gpu_value / max_value) * 2
        
        cpu_bar = Rectangle(width=0.8, height=cpu_height, color=CPU_COLOR, fill_opacity=0.8)
        gpu_bar = Rectangle(width=0.8, height=gpu_height, color=GPU_COLOR, fill_opacity=0.8)
        
        cpu_bar.align_to(ORIGIN, DOWN).shift(LEFT * 1.5)
        gpu_bar.align_to(ORIGIN, DOWN).shift(RIGHT * 1.5)
        
        # Labels
        cpu_label = Text(f"CPU\n{cpu_value}", font_size=16, color=CPU_COLOR).next_to(cpu_bar, DOWN)
        gpu_label = Text(f"GPU\n{gpu_value}", font_size=16, color=GPU_COLOR).next_to(gpu_bar, DOWN)
        
        chart = VGroup(cpu_bar, gpu_bar, cpu_label, gpu_label).move_to(position)
        
        return chart

class TextEffects:
    """Special text effects and formatting"""
    
    @staticmethod
    def create_highlight_text(text, highlight_color=ACCENT_COLOR, font_size=32):
        """Create text with highlighting effect"""
        return Text(text, font_size=font_size, color=highlight_color, weight=BOLD)
    
    @staticmethod
    def create_typewriter_effect(scene, text, position=ORIGIN, run_time=2):
        """Create typewriter effect for text"""
        chars = Text("")
        full_text = text
        
        scene.add(chars.move_to(position))
        
        for i in range(len(full_text) + 1):
            new_chars = Text(full_text[:i])
            new_chars.move_to(position)
            scene.play(Transform(chars, new_chars), run_time=run_time/len(full_text))
        
        return chars
    
    @staticmethod
    def create_bullet_points(points, color=TEXT_COLOR, font_size=20):
        """Create formatted bullet points"""
        bullet_group = VGroup()
        
        for point in points:
            bullet = Text(f"• {point}", font_size=font_size, color=color)
            bullet_group.add(bullet)
        
        bullet_group.arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        return bullet_group

# Export all utilities
__all__ = [
    'AnimationUtils',
    'CustomAnimations', 
    'PerformanceMetrics',
    'TextEffects',
    'CPU_COLOR',
    'GPU_COLOR',
    'BACKGROUND_COLOR',
    'ACCENT_COLOR',
    'TEXT_COLOR',
    'SUCCESS_COLOR',
    'ERROR_COLOR'
]