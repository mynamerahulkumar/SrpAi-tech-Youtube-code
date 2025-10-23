"""
Advanced Manim Utilities for AI Hallucinations Video
====================================================

This module provides additional utilities and configurations for creating
high-quality educational animations about AI hallucinations.
"""

from manim import *
import numpy as np
from typing import List, Tuple, Optional

# Custom color palette optimized for YouTube and viral content
class AIColors:
    """Custom color palette for AI-themed animations"""
    
    # Primary colors
    AI_BLUE = "#3B82F6"      # Modern blue for AI/tech themes
    AI_GREEN = "#10B981"     # Success/correct answers
    AI_RED = "#EF4444"       # Errors/wrong answers
    AI_YELLOW = "#F59E0B"    # Warnings/attention
    AI_PURPLE = "#8B5CF6"    # Creative/advanced concepts
    AI_ORANGE = "#F97316"    # Energy/excitement
    
    # Background and neutrals
    DARK_BG = "#0F0F0F"      # Dark background
    LIGHT_TEXT = "#F8FAFC"   # Light text
    GRAY_MEDIUM = "#64748B"  # Medium gray
    GRAY_LIGHT = "#CBD5E1"   # Light gray
    
    # Accent colors
    NEON_GREEN = "#00FF88"   # High contrast green
    NEON_PINK = "#FF0080"    # High contrast pink
    CYBER_BLUE = "#00BFFF"   # Cyber/tech blue

class TextStyles:
    """Standardized text styles for consistency"""
    
    @staticmethod
    def title(text: str, color: str = AIColors.AI_YELLOW) -> Text:
        """Large title text"""
        return Text(text, font_size=48, color=color, weight=BOLD)
    
    @staticmethod
    def subtitle(text: str, color: str = AIColors.LIGHT_TEXT) -> Text:
        """Medium subtitle text"""
        return Text(text, font_size=36, color=color, weight=BOLD)
    
    @staticmethod
    def body(text: str, color: str = AIColors.LIGHT_TEXT) -> Text:
        """Regular body text"""
        return Text(text, font_size=24, color=color)
    
    @staticmethod
    def caption(text: str, color: str = AIColors.GRAY_LIGHT) -> Text:
        """Small caption text"""
        return Text(text, font_size=18, color=color)
    
    @staticmethod
    def emphasis(text: str, color: str = AIColors.AI_YELLOW) -> Text:
        """Emphasized text"""
        return Text(text, font_size=32, color=color, weight=BOLD)

class AnimationHelpers:
    """Helper functions for common animation patterns"""
    
    @staticmethod
    def safe_text_sequence(scene, texts: List[Text], wait_time: float = 2.0):
        """
        Safely animate text sequence with no overlaps
        
        Args:
            scene: Manim scene object
            texts: List of Text objects to animate
            wait_time: Time to wait between animations
        """
        for i, text in enumerate(texts):
            scene.play(Write(text))
            scene.wait(wait_time)
            if i < len(texts) - 1:  # Don't fade out the last text
                scene.play(FadeOut(text))
    
    @staticmethod
    def typing_effect(scene, text: Text, typing_speed: float = 0.05):
        """
        Create a realistic typing effect
        
        Args:
            scene: Manim scene object
            text: Text object to type
            typing_speed: Speed of typing animation
        """
        # This would need custom implementation for character-by-character typing
        # For now, using Write with slower speed
        scene.play(Write(text), run_time=len(text.text) * typing_speed)
    
    @staticmethod
    def bounce_attention(scene, mobject, scale_factor: float = 1.2):
        """
        Create a bounce effect to draw attention
        
        Args:
            scene: Manim scene object
            mobject: Object to animate
            scale_factor: How much to scale up
        """
        scene.play(
            mobject.animate.scale(scale_factor),
            run_time=0.3
        )
        scene.play(
            mobject.animate.scale(1/scale_factor),
            run_time=0.3
        )

class ViralOptimization:
    """Features specifically designed for viral YouTube content"""
    
    @staticmethod
    def create_progress_bar(current: int, total: int, width: float = 12) -> VGroup:
        """
        Create an engaging progress bar
        
        Args:
            current: Current progress (0 to total)
            total: Total number of steps
            width: Width of progress bar
            
        Returns:
            VGroup containing progress bar elements
        """
        # Background bar
        bg_bar = Rectangle(
            width=width, height=0.3, 
            color=AIColors.GRAY_MEDIUM, 
            fill_opacity=0.3,
            stroke_width=0
        )
        
        # Progress fill
        progress_width = width * (current / total)
        progress_fill = Rectangle(
            width=progress_width, height=0.3,
            color=AIColors.AI_BLUE,
            fill_opacity=0.9,
            stroke_width=0
        ).align_to(bg_bar, LEFT)
        
        # Progress text
        progress_text = Text(
            f"{current}/{total}",
            font_size=16,
            color=AIColors.LIGHT_TEXT
        ).next_to(bg_bar, RIGHT, buff=0.3)
        
        # Animated dots for engagement
        dots = VGroup(*[
            Dot(radius=0.05, color=AIColors.AI_YELLOW).shift(RIGHT * i * 0.2)
            for i in range(3)
        ]).next_to(progress_text, RIGHT, buff=0.3)
        
        return VGroup(bg_bar, progress_fill, progress_text, dots)
    
    @staticmethod
    def create_engagement_prompt(text: str) -> VGroup:
        """
        Create an engaging call-to-action prompt
        
        Args:
            text: The prompt text
            
        Returns:
            VGroup with styled engagement prompt
        """
        # Main prompt
        prompt = TextStyles.subtitle(text, AIColors.AI_YELLOW)
        
        # Decorative elements
        left_arrow = Text("👈", font_size=36).next_to(prompt, LEFT, buff=0.5)
        right_arrow = Text("👉", font_size=36).next_to(prompt, RIGHT, buff=0.5)
        
        # Background highlight
        bg_rect = RoundedRectangle(
            width=prompt.width + 2,
            height=prompt.height + 0.5,
            corner_radius=0.3,
            color=AIColors.AI_BLUE,
            fill_opacity=0.2,
            stroke_width=2,
            stroke_color=AIColors.AI_BLUE
        ).move_to(prompt)
        
        return VGroup(bg_rect, prompt, left_arrow, right_arrow)

class AIVisualMetaphors:
    """Pre-built visual metaphors for AI concepts"""
    
    @staticmethod
    def create_ai_brain(radius: float = 2.0, color: str = AIColors.AI_BLUE) -> VGroup:
        """
        Create an AI brain visualization with neural network
        
        Args:
            radius: Size of the brain
            color: Primary color for the brain
            
        Returns:
            VGroup containing brain visualization
        """
        # Brain outline
        brain = Circle(radius=radius, color=color, fill_opacity=0.2, stroke_width=3)
        
        # Neural network nodes
        nodes = []
        for i in range(20):
            angle = i * 2 * PI / 20
            x = (radius * 0.8) * np.cos(angle)
            y = (radius * 0.8) * np.sin(angle)
            node = Dot(point=[x, y, 0], color=AIColors.LIGHT_TEXT, radius=0.05)
            nodes.append(node)
        
        # Neural connections
        connections = []
        for i in range(len(nodes)):
            for j in range(i+1, len(nodes)):
                if np.random.random() < 0.3:  # 30% connection probability
                    line = Line(
                        nodes[i].get_center(), 
                        nodes[j].get_center(),
                        color=color,
                        stroke_width=1,
                        stroke_opacity=0.4
                    )
                    connections.append(line)
        
        return VGroup(brain, *nodes, *connections)
    
    @staticmethod
    def create_data_flow(start_point: np.ndarray, end_point: np.ndarray, 
                        num_particles: int = 10) -> VGroup:
        """
        Create animated data flow visualization
        
        Args:
            start_point: Starting point of flow
            end_point: Ending point of flow
            num_particles: Number of data particles
            
        Returns:
            VGroup containing flow particles
        """
        particles = []
        for i in range(num_particles):
            # Stagger particles along the path
            t = i / num_particles
            position = start_point + t * (end_point - start_point)
            
            particle = Dot(
                point=position,
                color=AIColors.CYBER_BLUE,
                radius=0.08
            )
            particles.append(particle)
        
        return VGroup(*particles)
    
    @staticmethod
    def create_confidence_meter(confidence: float, width: float = 3.0) -> VGroup:
        """
        Create a confidence level meter
        
        Args:
            confidence: Confidence level (0.0 to 1.0)
            width: Width of the meter
            
        Returns:
            VGroup containing confidence meter
        """
        # Background bar
        bg_bar = Rectangle(
            width=width, height=0.4,
            color=AIColors.GRAY_MEDIUM,
            fill_opacity=0.3,
            stroke_width=2
        )
        
        # Confidence fill (color changes based on level)
        if confidence < 0.5:
            fill_color = AIColors.AI_RED
        elif confidence < 0.8:
            fill_color = AIColors.AI_YELLOW
        else:
            fill_color = AIColors.AI_GREEN
        
        confidence_fill = Rectangle(
            width=width * confidence, height=0.4,
            color=fill_color,
            fill_opacity=0.8,
            stroke_width=0
        ).align_to(bg_bar, LEFT)
        
        # Percentage label
        percentage = Text(
            f"{int(confidence * 100)}%",
            font_size=20,
            color=AIColors.LIGHT_TEXT
        ).move_to(bg_bar)
        
        # Confidence label
        conf_label = Text(
            "Confidence",
            font_size=16,
            color=AIColors.GRAY_LIGHT
        ).next_to(bg_bar, UP, buff=0.2)
        
        return VGroup(bg_bar, confidence_fill, percentage, conf_label)

# Timing utilities for perfect synchronization
class TimingManager:
    """Manage timing to prevent text overlaps and ensure smooth flow"""
    
    def __init__(self):
        self.current_time = 0
        self.scene_times = {}
    
    def add_scene_duration(self, scene_name: str, duration: float):
        """Add expected duration for a scene"""
        self.scene_times[scene_name] = duration
        self.current_time += duration
    
    def get_total_duration(self) -> float:
        """Get total video duration"""
        return sum(self.scene_times.values())
    
    def get_scene_progress(self, scene_name: str) -> float:
        """Get progress percentage for a scene"""
        completed_time = sum([
            duration for name, duration in self.scene_times.items()
            if name != scene_name
        ])
        return completed_time / self.get_total_duration()

# Scene templates for consistency
class SceneTemplate:
    """Base template for consistent scene structure"""
    
    @staticmethod
    def standard_intro(scene, title: str, subtitle: str = ""):
        """Standard scene introduction"""
        title_text = TextStyles.title(title)
        scene.play(Write(title_text))
        scene.wait(1)
        
        if subtitle:
            subtitle_text = TextStyles.subtitle(subtitle).shift(DOWN)
            scene.play(Write(subtitle_text))
            scene.wait(1.5)
            scene.play(FadeOut(VGroup(title_text, subtitle_text)))
        else:
            scene.play(FadeOut(title_text))
    
    @staticmethod
    def standard_outro(scene, next_scene_hint: str = ""):
        """Standard scene conclusion"""
        if next_scene_hint:
            hint_text = TextStyles.body(f"Coming up: {next_scene_hint}")
            scene.play(Write(hint_text))
            scene.wait(2)
            scene.play(FadeOut(hint_text))

# Export main classes for easy importing
__all__ = [
    'AIColors', 'TextStyles', 'AnimationHelpers', 'ViralOptimization',
    'AIVisualMetaphors', 'TimingManager', 'SceneTemplate'
]