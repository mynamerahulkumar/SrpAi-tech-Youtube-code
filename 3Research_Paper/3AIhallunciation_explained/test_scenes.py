"""
Scene-by-Scene Testing Script for AI Hallucinations Video
=========================================================

This script allows you to test individual scenes quickly during development.
Useful for debugging and iterating on specific parts of the animation.
"""

from manim import *
import numpy as np

class TestScene1(Scene):
    """Test Scene 1: Hook & Introduction"""
    def construct(self):
        self.camera.background_color = "#0F0F0F"
        
        # Copy the scene_1_hook_introduction logic here
        # Clear screen
        self.clear()
        
        # 1. Shocking ChatGPT interface
        chatgpt_box = RoundedRectangle(
            width=10, height=6, corner_radius=0.3, 
            color=WHITE, fill_opacity=0.1, stroke_width=2
        )
        
        # ChatGPT header
        header = Rectangle(width=10, height=1, color=GREEN, fill_opacity=0.8).to_edge(UP, buff=0).shift(UP*2.5)
        chatgpt_text = Text("ChatGPT", font_size=24, color=WHITE).move_to(header)
        
        # Question
        question = Text(
            "How many Rs are in 'Strawberry'?", 
            font_size=28, color=WHITE
        ).shift(UP*1)
        
        # Wrong confident answer
        answer = Text(
            "There are 2 Rs in 'Strawberry'", 
            font_size=28, color=YELLOW
        ).shift(DOWN*0.5)
        
        confident_indicator = Text(
            "✓ Confident", 
            font_size=20, color=GREEN
        ).shift(DOWN*1.5)
        
        # Build the interface
        self.play(FadeIn(chatgpt_box))
        self.play(FadeIn(header), Write(chatgpt_text))
        self.wait(0.5)
        
        self.play(Write(question))
        self.wait(1)
        
        self.play(Write(answer))
        self.play(Write(confident_indicator))
        self.wait(2)
        
        # Show it's wrong
        wrong_marker = Text("WRONG! (There are 3 Rs)", font_size=32, color=RED).shift(DOWN*2.5)
        self.play(Write(wrong_marker))
        self.wait(2)

class TestScene2(Scene):
    """Test Scene 2: Real Examples"""
    def construct(self):
        self.camera.background_color = "#0F0F0F"
        video = AIHallucinationVideo()
        video.camera = self.camera
        video.scene_2_real_examples()

class TestScene3(Scene):
    """Test Scene 3: Human Analogy"""
    def construct(self):
        self.camera.background_color = "#0F0F0F"
        video = AIHallucinationVideo()
        video.camera = self.camera
        video.scene_3_human_analogy()

class TestScene4(Scene):
    """Test Scene 4: How AI Works"""
    def construct(self):
        self.camera.background_color = "#0F0F0F"
        video = AIHallucinationVideo()
        video.camera = self.camera
        video.scene_4_how_ai_works()

class TestScene5(Scene):
    """Test Scene 5: Why Hallucinations Happen"""
    def construct(self):
        self.camera.background_color = "#0F0F0F"
        video = AIHallucinationVideo()
        video.camera = self.camera
        video.scene_5_why_hallucinations()

class TestScene6(Scene):
    """Test Scene 6: Impact & Solutions"""
    def construct(self):
        self.camera.background_color = "#0F0F0F"
        video = AIHallucinationVideo()
        video.camera = self.camera
        video.scene_6_impact_solutions()

# Quick test commands:
# manim -pql test_scenes.py TestScene1
# manim -pql test_scenes.py TestScene2
# manim -pql test_scenes.py TestScene3
# manim -pql test_scenes.py TestScene4
# manim -pql test_scenes.py TestScene5
# manim -pql test_scenes.py TestScene6