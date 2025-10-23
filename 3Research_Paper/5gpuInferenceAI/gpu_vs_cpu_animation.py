"""
GPU vs CPU for AI Inference: Comprehensive Manim Animation
==========================================================

This file contains a complete 6-8 minute educational animation explaining
how GPUs help in AI inference compared to CPUs, with visual metaphors,
performance comparisons, and real-world applications.

Author: AI Assistant
Created for: Educational YouTube content
Duration: ~6-8 minutes
"""

from manim import *
import numpy as np

# Color scheme for consistent branding
CPU_COLOR = BLUE
GPU_COLOR = GREEN
BACKGROUND_COLOR = "#1e1e1e"
ACCENT_COLOR = YELLOW
TEXT_COLOR = WHITE

class Introduction(Scene):
    """
    Section 1: Introduction (30 seconds)
    - Title and hook
    - What is AI inference?
    """
    def construct(self):
        # Set background
        self.camera.background_color = BACKGROUND_COLOR
        
        # Main title animation
        title = Text(
            "GPU vs CPU for AI Inference:",
            font_size=48,
            color=TEXT_COLOR
        ).to_edge(UP, buff=1.5)
        
        subtitle = Text(
            "The Ultimate Showdown",
            font_size=42,
            color=ACCENT_COLOR,
            weight=BOLD
        ).next_to(title, DOWN, buff=0.3)
        
        # Animate title entrance
        self.play(
            Write(title),
            run_time=1.5
        )
        self.play(
            Write(subtitle),
            run_time=1.5
        )
        self.wait(1)
        
        # Hook question
        hook = Text(
            "Why does ChatGPT respond so fast?",
            font_size=36,
            color=ACCENT_COLOR
        ).to_edge(DOWN, buff=2)
        
        self.play(
            FadeIn(hook, shift=UP),
            run_time=1.5
        )
        self.wait(1)
        
        # AI Inference definition
        definition = VGroup(
            Text("AI Inference:", font_size=32, color=TEXT_COLOR),
            Text("Using trained models to make predictions", font_size=28, color=GRAY)
        ).arrange(DOWN, buff=0.3).move_to(ORIGIN)
        
        self.play(
            Transform(hook, definition),
            run_time=2
        )
        self.wait(2)
        
        # Clear screen for next scene
        self.play(
            FadeOut(title),
            FadeOut(subtitle),
            FadeOut(hook),
            run_time=1
        )

class CPUBasics(Scene):
    """
    Section 2: CPU Basics (60 seconds)
    - Show CPU with 4-8 large cores
    - Sequential processing demonstration
    """
    def construct(self):
        self.camera.background_color = BACKGROUND_COLOR
        
        # Section title
        title = Text("CPU: The Sequential Processor", font_size=40, color=CPU_COLOR).to_edge(UP)
        self.play(Write(title))
        
        # Create CPU visualization
        cpu_outline = RoundedRectangle(
            width=4, height=3,
            corner_radius=0.2,
            color=CPU_COLOR,
            fill_opacity=0.1
        ).shift(LEFT * 3)
        
        cpu_label = Text("CPU", font_size=24, color=CPU_COLOR).next_to(cpu_outline, UP)
        
        # Create 8 large cores
        cores = VGroup()
        for i in range(2):
            for j in range(4):
                core = Circle(
                    radius=0.3,
                    color=CPU_COLOR,
                    fill_opacity=0.8
                ).move_to(cpu_outline.get_center() + 
                         np.array([(-1.2 + j*0.8), (0.6 - i*1.2), 0]))
                cores.add(core)
        
        self.play(
            Create(cpu_outline),
            Write(cpu_label),
            *[Create(core) for core in cores],
            run_time=2
        )
        
        # Math problems demonstration
        problems = VGroup(
            Text("8 × 7 = ?", font_size=20),
            Text("15 + 23 = ?", font_size=20),
            Text("144 ÷ 12 = ?", font_size=20),
            Text("5² × 3 = ?", font_size=20),
            Text("√64 + 2 = ?", font_size=20),
            Text("9 × 6 = ?", font_size=20),
            Text("100 - 37 = ?", font_size=20),
            Text("3 × 11 = ?", font_size=20)
        ).arrange(DOWN, buff=0.3).shift(RIGHT * 3)
        
        self.play(Write(problems), run_time=1.5)
        
        # Show sequential processing
        processing_indicator = Circle(radius=0.35, color=ACCENT_COLOR, stroke_width=4).move_to(cores[0])
        
        self.play(Create(processing_indicator))
        
        # Animate sequential processing through cores
        for i, problem in enumerate(problems):
            # Highlight current problem
            self.play(
                processing_indicator.animate.move_to(cores[min(i, 7)]),
                problem.animate.set_color(ACCENT_COLOR),
                run_time=0.5
            )
            self.wait(0.3)
            problem.set_color(GREEN)  # Mark as completed
        
        # Summary text
        summary = VGroup(
            Text("CPU Features:", font_size=28, color=CPU_COLOR),
            Text("• Few powerful cores (4-16)", font_size=22, color=TEXT_COLOR),
            Text("• Sequential processing", font_size=22, color=TEXT_COLOR),
            Text("• Great for complex tasks", font_size=22, color=TEXT_COLOR)
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).to_edge(DOWN)
        
        self.play(
            FadeOut(processing_indicator),
            Write(summary),
            run_time=2
        )
        self.wait(2)
        
        # Clear for next scene
        self.play(*[FadeOut(obj) for obj in self.mobjects])

class GPUBasics(Scene):
    """
    Section 3: GPU Basics (60 seconds)
    - Show GPU with thousands of small cores
    - Parallel processing demonstration
    """
    def construct(self):
        self.camera.background_color = BACKGROUND_COLOR
        
        # Section title
        title = Text("GPU: The Parallel Powerhouse", font_size=40, color=GPU_COLOR).to_edge(UP)
        self.play(Write(title))
        
        # Create GPU visualization
        gpu_outline = RoundedRectangle(
            width=5, height=3.5,
            corner_radius=0.2,
            color=GPU_COLOR,
            fill_opacity=0.1
        ).shift(LEFT * 2)
        
        gpu_label = Text("NVIDIA GPU", font_size=24, color=GPU_COLOR).next_to(gpu_outline, UP)
        
        # Create grid of small cores (20x15 = 300 cores visible)
        cores = VGroup()
        core_size = 0.08
        for i in range(20):
            for j in range(15):
                core = Circle(
                    radius=core_size,
                    color=GPU_COLOR,
                    fill_opacity=0.6,
                    stroke_width=0.5
                ).move_to(gpu_outline.get_center() + 
                         np.array([(-2 + i*0.2), (1.4 - j*0.2), 0]))
                cores.add(core)
        
        # Core count label
        core_count = Text("3,584 CUDA Cores", font_size=20, color=GPU_COLOR).next_to(gpu_outline, DOWN)
        
        self.play(
            Create(gpu_outline),
            Write(gpu_label),
            Write(core_count),
            run_time=1.5
        )
        
        # Animate cores appearing in waves
        for i in range(0, len(cores), 50):
            batch = cores[i:i+50]
            self.play(*[Create(core) for core in batch], run_time=0.2)
        
        # Same math problems as CPU scene
        problems = VGroup(
            Text("8 × 7 = 56", font_size=18),
            Text("15 + 23 = 38", font_size=18),
            Text("144 ÷ 12 = 12", font_size=18),
            Text("5² × 3 = 75", font_size=18),
            Text("√64 + 2 = 10", font_size=18),
            Text("9 × 6 = 54", font_size=18),
            Text("100 - 37 = 63", font_size=18),
            Text("3 × 11 = 33", font_size=18)
        ).arrange(DOWN, buff=0.25).shift(RIGHT * 3.5)
        
        self.play(Write(problems), run_time=1)
        
        # Show parallel processing - all problems solved simultaneously
        self.play(
            *[core.animate.set_color(ACCENT_COLOR) for core in cores[:8]],
            *[problem.animate.set_color(ACCENT_COLOR) for problem in problems],
            run_time=0.5
        )
        
        # All complete at once
        self.play(
            *[core.animate.set_color(GPU_COLOR) for core in cores[:8]],
            *[problem.animate.set_color(GREEN) for problem in problems],
            run_time=0.5
        )
        
        # Summary
        summary = VGroup(
            Text("GPU Features:", font_size=28, color=GPU_COLOR),
            Text("• Thousands of cores (1000+)", font_size=22, color=TEXT_COLOR),
            Text("• Massive parallel processing", font_size=22, color=TEXT_COLOR),
            Text("• Perfect for AI workloads", font_size=22, color=TEXT_COLOR)
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).to_edge(DOWN)
        
        self.play(Write(summary), run_time=2)
        self.wait(2)
        
        # Clear for next scene
        self.play(*[FadeOut(obj) for obj in self.mobjects])

class AIInferenceExample(Scene):
    """
    Section 4: AI Inference Example (90 seconds)
    - Neural network with matrix multiplications
    - CPU vs GPU performance comparison
    """
    def construct(self):
        self.camera.background_color = BACKGROUND_COLOR
        
        # Title
        title = Text("AI Inference: Matrix Multiplication", font_size=36, color=TEXT_COLOR).to_edge(UP)
        self.play(Write(title))
        
        # Create neural network visualization
        network = self.create_neural_network()
        network.shift(UP * 0.5)
        self.play(Create(network), run_time=2)
        
        # Matrix multiplication example
        matrix_example = VGroup(
            Text("Matrix Operation: A × B", font_size=24, color=TEXT_COLOR),
            Text("Size: 1000 × 1000", font_size=20, color=GRAY)
        ).arrange(DOWN).next_to(network, DOWN, buff=0.5)
        
        self.play(Write(matrix_example))
        
        # CPU processing visualization
        cpu_section = VGroup(
            Text("CPU Processing", font_size=24, color=CPU_COLOR),
            self.create_sequential_processing(),
            Text("Time: 200ms", font_size=20, color=CPU_COLOR)
        ).arrange(DOWN, buff=0.3).shift(LEFT * 3.5 + DOWN * 1.5)
        
        # GPU processing visualization  
        gpu_section = VGroup(
            Text("GPU Processing", font_size=24, color=GPU_COLOR),
            self.create_parallel_processing(),
            Text("Time: 2ms", font_size=20, color=GPU_COLOR)
        ).arrange(DOWN, buff=0.3).shift(RIGHT * 3.5 + DOWN * 1.5)
        
        # Animate CPU processing (slow)
        self.play(Write(cpu_section[0]))
        self.play(Create(cpu_section[1]), run_time=3)  # Slow animation
        self.play(Write(cpu_section[2]))
        
        # Animate GPU processing (fast)
        self.play(Write(gpu_section[0]))
        self.play(Create(gpu_section[1]), run_time=0.3)  # Fast animation
        self.play(Write(gpu_section[2]))
        
        # Performance comparison
        comparison = VGroup(
            Text("Performance Gain:", font_size=28, color=ACCENT_COLOR),
            Text("GPU is 100× FASTER!", font_size=32, color=GREEN, weight=BOLD)
        ).arrange(DOWN).to_edge(DOWN)
        
        self.play(Write(comparison), run_time=2)
        self.wait(3)
        
        # Clear for next scene
        self.play(*[FadeOut(obj) for obj in self.mobjects])
    
    def create_neural_network(self):
        """Create a simple neural network visualization"""
        layers = VGroup()
        
        # Input layer
        input_layer = VGroup(*[Circle(radius=0.15, color=BLUE, fill_opacity=0.8) 
                              for _ in range(4)]).arrange(DOWN, buff=0.3)
        
        # Hidden layer
        hidden_layer = VGroup(*[Circle(radius=0.15, color=PURPLE, fill_opacity=0.8) 
                               for _ in range(6)]).arrange(DOWN, buff=0.2).shift(RIGHT * 2)
        
        # Output layer
        output_layer = VGroup(*[Circle(radius=0.15, color=RED, fill_opacity=0.8) 
                               for _ in range(3)]).arrange(DOWN, buff=0.3).shift(RIGHT * 4)
        
        # Connections
        connections = VGroup()
        for input_node in input_layer:
            for hidden_node in hidden_layer:
                line = Line(input_node.get_center(), hidden_node.get_center(), 
                           stroke_width=1, color=GRAY, stroke_opacity=0.5)
                connections.add(line)
        
        for hidden_node in hidden_layer:
            for output_node in output_layer:
                line = Line(hidden_node.get_center(), output_node.get_center(),
                           stroke_width=1, color=GRAY, stroke_opacity=0.5)
                connections.add(line)
        
        return VGroup(connections, input_layer, hidden_layer, output_layer)
    
    def create_sequential_processing(self):
        """Create visualization of sequential processing"""
        elements = VGroup()
        for i in range(8):
            rect = Rectangle(width=0.3, height=0.2, color=CPU_COLOR, fill_opacity=0.6)
            rect.shift(RIGHT * i * 0.4)
            elements.add(rect)
        return elements
    
    def create_parallel_processing(self):
        """Create visualization of parallel processing"""
        elements = VGroup()
        for i in range(4):
            for j in range(4):
                rect = Rectangle(width=0.15, height=0.15, color=GPU_COLOR, fill_opacity=0.6)
                rect.shift(RIGHT * i * 0.2 + UP * j * 0.2)
                elements.add(rect)
        return elements

class RealWorldApplications(Scene):
    """
    Section 5: Real-world Applications (90 seconds)
    - ChatGPT/LLM inference
    - Image recognition
    - Performance metrics
    """
    def construct(self):
        self.camera.background_color = BACKGROUND_COLOR
        
        title = Text("Real-World AI Applications", font_size=40, color=TEXT_COLOR).to_edge(UP)
        self.play(Write(title))
        
        # ChatGPT example
        chatgpt_section = self.create_chatgpt_demo()
        chatgpt_section.shift(UP * 1.5 + LEFT * 3)
        
        # Image recognition example
        image_section = self.create_image_recognition_demo()
        image_section.shift(UP * 1.5 + RIGHT * 3)
        
        # Performance metrics
        metrics = self.create_performance_metrics()
        metrics.shift(DOWN * 2)
        
        # Animate sections
        self.play(Create(chatgpt_section), run_time=2)
        self.wait(1)
        self.play(Create(image_section), run_time=2)
        self.wait(1)
        self.play(Write(metrics), run_time=2)
        self.wait(3)
        
        # Clear for next scene
        self.play(*[FadeOut(obj) for obj in self.mobjects])
    
    def create_chatgpt_demo(self):
        """Create ChatGPT processing demonstration"""
        chat_box = RoundedRectangle(width=2.5, height=1.5, corner_radius=0.1, 
                                   color=BLUE, fill_opacity=0.1)
        
        chat_title = Text("ChatGPT", font_size=20, color=BLUE).next_to(chat_box, UP)
        
        user_text = Text("What is AI?", font_size=14, color=TEXT_COLOR).move_to(chat_box.get_top() + DOWN * 0.3)
        
        response_text = Text("AI is...", font_size=14, color=GREEN).move_to(chat_box.get_bottom() + UP * 0.3)
        
        return VGroup(chat_box, chat_title, user_text, response_text)
    
    def create_image_recognition_demo(self):
        """Create image recognition demonstration"""
        image_box = Square(side_length=1.5, color=GREEN, fill_opacity=0.1)
        
        image_title = Text("Image Recognition", font_size=16, color=GREEN).next_to(image_box, UP)
        
        # Simple "image" representation
        image_content = VGroup(
            Circle(radius=0.3, color=YELLOW, fill_opacity=0.8),
            Rectangle(width=0.8, height=0.4, color=BLUE, fill_opacity=0.8).shift(DOWN * 0.4)
        ).move_to(image_box)
        
        result = Text("Dog: 95%", font_size=14, color=GREEN).next_to(image_box, DOWN)
        
        return VGroup(image_box, image_title, image_content, result)
    
    def create_performance_metrics(self):
        """Create performance comparison metrics"""
        return VGroup(
            Text("Throughput Comparison:", font_size=24, color=ACCENT_COLOR),
            Text("CPU: 10 requests/second", font_size=20, color=CPU_COLOR),
            Text("GPU: 1,000 requests/second", font_size=20, color=GPU_COLOR),
            Text("100× Performance Boost!", font_size=24, color=GREEN, weight=BOLD)
        ).arrange(DOWN, buff=0.3)

class MemoryAndArchitecture(Scene):
    """
    Section 6: Memory & Architecture (60 seconds)
    - Memory bandwidth visualization
    - CUDA cores vs CPU cores
    """
    def construct(self):
        self.camera.background_color = BACKGROUND_COLOR
        
        title = Text("Memory & Architecture", font_size=40, color=TEXT_COLOR).to_edge(UP)
        self.play(Write(title))
        
        # Memory bandwidth visualization (highway metaphor)
        highway_section = self.create_highway_metaphor()
        highway_section.shift(UP * 0.5)
        
        self.play(Create(highway_section), run_time=3)
        
        # Core comparison
        core_comparison = self.create_core_comparison()
        core_comparison.shift(DOWN * 2)
        
        self.play(Write(core_comparison), run_time=2)
        self.wait(3)
        
        # Clear for next scene
        self.play(*[FadeOut(obj) for obj in self.mobjects])
    
    def create_highway_metaphor(self):
        """Create highway metaphor for memory bandwidth"""
        # CPU - single lane road
        cpu_road = Rectangle(width=4, height=0.3, color=CPU_COLOR, fill_opacity=0.3)
        cpu_road.shift(LEFT * 2 + UP * 1)
        cpu_label = Text("CPU Memory", font_size=16, color=CPU_COLOR).next_to(cpu_road, UP)
        cpu_bandwidth = Text("100 GB/s", font_size=14, color=CPU_COLOR).next_to(cpu_road, DOWN)
        
        # GPU - multi-lane highway
        gpu_roads = VGroup()
        for i in range(8):
            road = Rectangle(width=4, height=0.15, color=GPU_COLOR, fill_opacity=0.3)
            road.shift(LEFT * 2 + DOWN * 0.5 + DOWN * i * 0.2)
            gpu_roads.add(road)
        
        gpu_label = Text("GPU Memory", font_size=16, color=GPU_COLOR).next_to(gpu_roads, UP)
        gpu_bandwidth = Text("1,500 GB/s", font_size=14, color=GPU_COLOR).next_to(gpu_roads, DOWN)
        
        return VGroup(cpu_road, cpu_label, cpu_bandwidth, gpu_roads, gpu_label, gpu_bandwidth)
    
    def create_core_comparison(self):
        """Create core count comparison"""
        return VGroup(
            Text("Core Architecture:", font_size=24, color=TEXT_COLOR),
            Text("CPU: 8-64 powerful cores", font_size=20, color=CPU_COLOR),
            Text("GPU: 1,000+ specialized cores", font_size=20, color=GPU_COLOR),
            Text("Tensor Cores for AI acceleration", font_size=18, color=ACCENT_COLOR)
        ).arrange(DOWN, buff=0.3)

class WhenToUseWhat(Scene):
    """
    Section 7: When to Use What (60 seconds)
    - Decision tree for CPU vs GPU
    """
    def construct(self):
        self.camera.background_color = BACKGROUND_COLOR
        
        title = Text("When to Use CPU vs GPU?", font_size=40, color=TEXT_COLOR).to_edge(UP)
        self.play(Write(title))
        
        # Create decision tree
        decision_tree = self.create_decision_tree()
        decision_tree.shift(DOWN * 0.5)
        
        self.play(Create(decision_tree), run_time=4)
        self.wait(3)
        
        # Clear for next scene
        self.play(*[FadeOut(obj) for obj in self.mobjects])
    
    def create_decision_tree(self):
        """Create decision tree for CPU vs GPU choice"""
        # Root question
        root = Text("Model Size?", font_size=24, color=TEXT_COLOR)
        
        # Branches
        small_branch = Line(root.get_bottom(), root.get_bottom() + LEFT * 2 + DOWN * 1.5, color=WHITE)
        large_branch = Line(root.get_bottom(), root.get_bottom() + RIGHT * 2 + DOWN * 1.5, color=WHITE)
        
        # Leaves
        small_model = VGroup(
            Text("Small Model", font_size=20, color=CPU_COLOR),
            Text("< 1B parameters", font_size=16, color=GRAY),
            Text("→ CPU", font_size=18, color=CPU_COLOR, weight=BOLD),
            Text("Cost Effective", font_size=14, color=GREEN)
        ).arrange(DOWN, buff=0.1).move_to(small_branch.get_end() + DOWN * 0.8)
        
        large_model = VGroup(
            Text("Large Model", font_size=20, color=GPU_COLOR),
            Text("> 1B parameters", font_size=16, color=GRAY),
            Text("→ GPU", font_size=18, color=GPU_COLOR, weight=BOLD),
            Text("Performance Critical", font_size=14, color=GREEN)
        ).arrange(DOWN, buff=0.1).move_to(large_branch.get_end() + DOWN * 0.8)
        
        return VGroup(root, small_branch, large_branch, small_model, large_model)

class Conclusion(Scene):
    """
    Section 8: Conclusion (30 seconds)
    - Key takeaways and call to action
    """
    def construct(self):
        self.camera.background_color = BACKGROUND_COLOR
        
        # Key takeaway
        main_takeaway = VGroup(
            Text("Key Takeaway:", font_size=36, color=ACCENT_COLOR),
            Text("GPUs are Parallel Powerhouses", font_size=32, color=GPU_COLOR, weight=BOLD),
            Text("for AI Inference", font_size=32, color=GPU_COLOR, weight=BOLD)
        ).arrange(DOWN, buff=0.3)
        
        self.play(Write(main_takeaway), run_time=3)
        self.wait(1)
        
        # Summary points
        summary = VGroup(
            Text("✓ 100× faster processing", font_size=24, color=GREEN),
            Text("✓ Massive parallelization", font_size=24, color=GREEN),
            Text("✓ Perfect for AI workloads", font_size=24, color=GREEN)
        ).arrange(DOWN, buff=0.4).shift(DOWN * 1.5)
        
        self.play(Write(summary), run_time=2)
        self.wait(1)
        
        # Call to action
        cta = VGroup(
            Text("Ready to accelerate your AI?", font_size=28, color=ACCENT_COLOR),
            Text("Subscribe for more AI insights!", font_size=24, color=TEXT_COLOR)
        ).arrange(DOWN, buff=0.3).to_edge(DOWN)
        
        self.play(
            main_takeaway.animate.shift(UP * 1.5),
            Write(cta),
            run_time=2
        )
        self.wait(3)

class FullAnimation(Scene):
    """
    Complete animation combining all sections
    """
    def construct(self):
        # Run all scenes in sequence
        scenes = [
            Introduction(),
            CPUBasics(),
            GPUBasics(),
            AIInferenceExample(),
            RealWorldApplications(),
            MemoryAndArchitecture(),
            WhenToUseWhat(),
            Conclusion()
        ]
        
        for scene in scenes:
            scene.construct()

# Main comprehensive animation that combines all scenes into one video
class CompleteGPUvsCPUAnimation(Scene):
    """Complete animation combining all 8 sections in sequence"""
    
    def construct(self):
        # Set consistent background
        self.camera.background_color = BACKGROUND_COLOR
        
        # Section 1: Introduction (30 seconds)
        self.section_1_introduction()
        self.clear()
        self.wait(0.5)
        
        # Section 2: CPU Basics (60 seconds)
        self.section_2_cpu_basics()
        self.clear()
        self.wait(0.5)
        
        # Section 3: GPU Basics (60 seconds)
        self.section_3_gpu_basics()
        self.clear()
        self.wait(0.5)
        
        # Section 4: AI Inference Example (90 seconds)
        self.section_4_ai_inference()
        self.clear()
        self.wait(0.5)
        
        # Section 5: Real-world Applications (90 seconds)
        self.section_5_real_world()
        self.clear()
        self.wait(0.5)
        
        # Section 6: Memory & Architecture (60 seconds)
        self.section_6_memory_architecture()
        self.clear()
        self.wait(0.5)
        
        # Section 7: When to Use What (60 seconds)
        self.section_7_decision_tree()
        self.clear()
        self.wait(0.5)
        
        # Section 8: Conclusion (30 seconds)
        self.section_8_conclusion()
    
    def section_1_introduction(self):
        """Section 1: Introduction (30 seconds)"""
        # Main title
        title = Text("GPU vs CPU for AI Inference", font_size=48, color=ACCENT_COLOR, weight=BOLD)
        subtitle = Text("The Ultimate Showdown", font_size=32, color=TEXT_COLOR)
        subtitle.next_to(title, DOWN, buff=0.3)
        
        self.play(Write(title), run_time=2)
        self.play(Write(subtitle), run_time=1.5)
        self.wait(1)
        
        # Clear and show definition
        self.play(FadeOut(title), FadeOut(subtitle))
        
        definition = Text("What is AI Inference?", font_size=36, color=CPU_COLOR, weight=BOLD)
        explanation = Text("Making predictions using trained AI models", font_size=24, color=TEXT_COLOR)
        explanation.next_to(definition, DOWN, buff=0.5)
        
        self.play(Write(definition), run_time=2)
        self.play(Write(explanation), run_time=2)
        self.wait(1)
        
        # Hook question
        self.play(FadeOut(definition), FadeOut(explanation))
        hook = Text("Why does ChatGPT respond so fast?", font_size=32, color=GPU_COLOR, weight=BOLD)
        self.play(Write(hook), run_time=2)
        self.wait(2)
        self.play(FadeOut(hook))
    
    def section_2_cpu_basics(self):
        """Section 2: CPU Basics (60 seconds)"""
        title = Text("CPU: The Sequential Processor", font_size=36, color=CPU_COLOR, weight=BOLD)
        self.play(Write(title))
        self.wait(1)
        
        # Create CPU with 8 cores
        cpu_cores = VGroup()
        for i in range(2):
            for j in range(4):
                core = RoundedRectangle(width=1, height=0.8, corner_radius=0.1, 
                                      color=CPU_COLOR, fill_opacity=0.7)
                core.move_to([j*1.3 - 2, i*1.1 - 0.5, 0])
                core_label = Text(f"Core\n{i*4+j+1}", font_size=14, color=TEXT_COLOR, weight=BOLD)
                core_label.move_to(core.get_center())
                cpu_cores.add(VGroup(core, core_label))
        
        cpu_cores.next_to(title, DOWN, buff=1)
        self.play(Create(cpu_cores), run_time=2)
        
        # Show sequential processing with tasks
        tasks = ["Math 1", "Math 2", "Math 3", "Math 4", "Math 5", "Math 6", "Math 7", "Math 8"]
        
        for i, task in enumerate(tasks):
            task_text = Text(task, font_size=14, color=ACCENT_COLOR, weight=BOLD)
            task_text.next_to(cpu_cores[i % 8][0], UP, buff=0.1)
            
            # Highlight current core
            self.play(
                cpu_cores[i % 8][0].animate.set_fill(ACCENT_COLOR, opacity=1),
                Write(task_text),
                run_time=0.4
            )
            self.wait(0.2)
            self.play(
                cpu_cores[i % 8][0].animate.set_fill(CPU_COLOR, opacity=0.7),
                FadeOut(task_text),
                run_time=0.2
            )
        
        summary = Text("CPU = Few powerful cores, sequential processing", 
                      font_size=24, color=TEXT_COLOR, weight=BOLD)
        summary.to_edge(DOWN)
        self.play(Write(summary), run_time=2)
        self.wait(2)
    
    def section_3_gpu_basics(self):
        """Section 3: GPU Basics (60 seconds)"""
        title = Text("GPU: The Parallel Powerhouse", font_size=36, color=GPU_COLOR, weight=BOLD)
        self.play(Write(title))
        self.wait(1)
        
        # Create GPU with many small cores
        gpu_cores = VGroup()
        for i in range(20):
            for j in range(40):
                if (i + j) % 3 == 0:  # Show subset for visibility
                    core = Circle(radius=0.04, color=GPU_COLOR, fill_opacity=0.8)
                    core.move_to([j*0.15 - 3, i*0.12 - 1.2, 0])
                    gpu_cores.add(core)
        
        gpu_cores.next_to(title, DOWN, buff=0.5)
        self.play(Create(gpu_cores), run_time=2)
        
        # Core count display
        core_count = Text("2000+ CUDA Cores", font_size=20, color=GPU_COLOR, weight=BOLD)
        core_count.next_to(gpu_cores, DOWN, buff=0.3)
        self.play(Write(core_count))
        
        # Parallel processing demonstration
        self.play(
            *[core.animate.set_fill(ACCENT_COLOR, opacity=1) for core in gpu_cores[:100]],
            run_time=0.5
        )
        self.wait(0.5)
        self.play(
            *[core.animate.set_fill(GPU_COLOR, opacity=0.8) for core in gpu_cores[:100]],
            run_time=0.5
        )
        
        summary = Text("GPU = Thousands of small cores, massive parallel processing", 
                      font_size=24, color=TEXT_COLOR, weight=BOLD)
        summary.to_edge(DOWN)
        self.play(Write(summary), run_time=2)
        self.wait(2)
    
    def section_4_ai_inference(self):
        """Section 4: AI Inference Example (90 seconds)"""
        title = Text("AI Inference: Matrix Operations", font_size=36, color=PURPLE, weight=BOLD)
        self.play(Write(title))
        self.wait(1)
        
        # Neural network visualization
        layers = VGroup()
        for layer_idx in range(3):
            layer = VGroup()
            nodes = 5 if layer_idx == 1 else 4
            for i in range(nodes):
                node = Circle(radius=0.25, color=BLUE, fill_opacity=0.7, stroke_width=2)
                node.move_to([layer_idx*3 - 3, i*0.8 - (nodes-1)*0.4, 0])
                layer.add(node)
            layers.add(layer)
        
        # Connections between layers
        connections = VGroup()
        for i in range(2):
            for node1 in layers[i]:
                for node2 in layers[i+1]:
                    line = Line(node1.get_center(), node2.get_center(), 
                              color=WHITE, stroke_width=1, stroke_opacity=0.6)
                    connections.add(line)
        
        network = VGroup(connections, layers)
        network.scale(0.8).next_to(title, DOWN, buff=0.5)
        self.play(Create(network), run_time=2)
        
        # Matrix operation example
        matrix_text = Text("Processing 1000×1000 Matrix", font_size=24, color=TEXT_COLOR, weight=BOLD)
        matrix_text.next_to(network, DOWN, buff=0.5)
        self.play(Write(matrix_text))
        
        # Performance comparison with animation
        vs_text = Text("Performance Comparison:", font_size=20, color=ACCENT_COLOR, weight=BOLD)
        vs_text.next_to(matrix_text, DOWN, buff=0.5)
        self.play(Write(vs_text))
        
        # CPU processing (slow)
        cpu_label = Text("CPU Processing:", font_size=18, color=CPU_COLOR, weight=BOLD)
        cpu_label.move_to([-3, -1.5, 0])
        self.play(Write(cpu_label))
        
        cpu_bar = Rectangle(width=0, height=0.3, color=CPU_COLOR, fill_opacity=0.8)
        cpu_bar.next_to(cpu_label, RIGHT, buff=0.3)
        cpu_time = Text("200ms", font_size=16, color=CPU_COLOR, weight=BOLD)
        cpu_time.next_to(cpu_bar, RIGHT, buff=0.2)
        
        self.play(cpu_bar.animate.set_width(3), Write(cpu_time), run_time=3)  # Slow
        
        # GPU processing (fast)
        gpu_label = Text("GPU Processing:", font_size=18, color=GPU_COLOR, weight=BOLD)
        gpu_label.move_to([-3, -2.2, 0])
        self.play(Write(gpu_label))
        
        gpu_bar = Rectangle(width=0, height=0.3, color=GPU_COLOR, fill_opacity=0.8)
        gpu_bar.next_to(gpu_label, RIGHT, buff=0.3)
        gpu_time = Text("2ms", font_size=16, color=GPU_COLOR, weight=BOLD)
        gpu_time.next_to(gpu_bar, RIGHT, buff=0.2)
        
        self.play(gpu_bar.animate.set_width(3), Write(gpu_time), run_time=0.3)  # Fast
        
        # Speedup highlight
        speedup = Text("100× Speedup!", font_size=28, color=ACCENT_COLOR, weight=BOLD)
        speedup.next_to(gpu_time, RIGHT, buff=0.5)
        self.play(Write(speedup), run_time=1)
        self.wait(2)
    
    def section_5_real_world(self):
        """Section 5: Real-world Applications (90 seconds)"""
        title = Text("Real-World Applications", font_size=36, color=ORANGE, weight=BOLD)
        self.play(Write(title))
        self.wait(1)
        
        # Application 1: ChatGPT
        app1_title = Text("ChatGPT / LLM Inference", font_size=24, color=BLUE, weight=BOLD)
        app1_title.move_to([0, 2, 0])
        self.play(Write(app1_title))
        
        # Throughput comparison
        throughput_title = Text("Throughput Comparison:", font_size=18, color=TEXT_COLOR, weight=BOLD)
        throughput_title.next_to(app1_title, DOWN, buff=0.3)
        self.play(Write(throughput_title))
        
        cpu_throughput = Text("CPU: 10 requests/sec", font_size=16, color=CPU_COLOR, weight=BOLD)
        gpu_throughput = Text("GPU: 1000 requests/sec", font_size=16, color=GPU_COLOR, weight=BOLD)
        
        cpu_throughput.move_to([-2, 1, 0])
        gpu_throughput.move_to([2, 1, 0])
        
        self.play(Write(cpu_throughput), Write(gpu_throughput))
        self.wait(1)
        
        # Application 2: Image Recognition
        app2_title = Text("Image Recognition", font_size=24, color=PURPLE, weight=BOLD)
        app2_title.move_to([0, 0, 0])
        self.play(Write(app2_title))
        
        # Visual representation
        image_grid = VGroup()
        for i in range(4):
            for j in range(4):
                img = Square(side_length=0.25, color=PURPLE, fill_opacity=0.6, stroke_width=1)
                img.move_to([j*0.4 - 0.6, i*0.4 - 1.8, 0])
                image_grid.add(img)
        
        self.play(Create(image_grid))
        
        # Processing animation
        self.play(*[img.animate.set_fill(ACCENT_COLOR, opacity=1) for img in image_grid], run_time=0.3)
        self.play(*[img.animate.set_fill(PURPLE, opacity=0.6) for img in image_grid], run_time=0.3)
        
        # Application 3: Video Game Rendering
        app3_title = Text("Real-time Gaming & Rendering", font_size=20, color=RED, weight=BOLD)
        app3_title.move_to([0, -2.5, 0])
        self.play(Write(app3_title))
        
        self.wait(2)
    
    def section_6_memory_architecture(self):
        """Section 6: Memory & Architecture (60 seconds)"""
        title = Text("Memory & Architecture Differences", font_size=36, color=RED, weight=BOLD)
        self.play(Write(title))
        self.wait(1)
        
        # Memory bandwidth visualization
        bandwidth_title = Text("Memory Bandwidth Comparison", font_size=24, color=TEXT_COLOR, weight=BOLD)
        bandwidth_title.move_to([0, 2, 0])
        self.play(Write(bandwidth_title))
        
        # CPU highway (narrow)
        cpu_highway = Rectangle(width=3, height=0.5, color=CPU_COLOR, fill_opacity=0.7)
        cpu_highway.move_to([-2, 0.5, 0])
        cpu_label = Text("CPU Memory\n100 GB/s", font_size=14, color=CPU_COLOR, weight=BOLD)
        cpu_label.next_to(cpu_highway, DOWN, buff=0.2)
        
        # GPU highway (wide)
        gpu_highway = Rectangle(width=5, height=0.8, color=GPU_COLOR, fill_opacity=0.7)
        gpu_highway.move_to([2, 0.5, 0])
        gpu_label = Text("GPU Memory\n1000+ GB/s", font_size=14, color=GPU_COLOR, weight=BOLD)
        gpu_label.next_to(gpu_highway, DOWN, buff=0.2)
        
        self.play(Create(cpu_highway), Create(gpu_highway))
        self.play(Write(cpu_label), Write(gpu_label))
        
        # Data flow animation
        # CPU data flow (single stream)
        cpu_data = Circle(radius=0.1, color=ACCENT_COLOR, fill_opacity=1)
        cpu_data.move_to(cpu_highway.get_left())
        self.play(cpu_data.animate.move_to(cpu_highway.get_right()), run_time=1)
        self.remove(cpu_data)
        
        # GPU data flow (multiple streams)
        gpu_data_streams = VGroup()
        for i in range(5):
            data = Circle(radius=0.08, color=ACCENT_COLOR, fill_opacity=1)
            start_pos = gpu_highway.get_left() + UP * (i-2) * 0.15
            data.move_to(start_pos)
            gpu_data_streams.add(data)
        
        end_positions = [gpu_highway.get_right() + UP * (i-2) * 0.15 for i in range(5)]
        self.play(*[data.animate.move_to(pos) for data, pos in zip(gpu_data_streams, end_positions)], run_time=0.4)
        
        # Architecture details
        arch_title = Text("Core Architecture", font_size=20, color=TEXT_COLOR, weight=BOLD)
        arch_title.move_to([0, -1.5, 0])
        self.play(Write(arch_title))
        
        cpu_arch = Text("CPU: 8-64 Complex Cores", font_size=16, color=CPU_COLOR, weight=BOLD)
        gpu_arch = Text("GPU: 1000+ Simple Cores", font_size=16, color=GPU_COLOR, weight=BOLD)
        tensor_note = Text("+ Tensor Cores for AI", font_size=14, color=ACCENT_COLOR, weight=BOLD)
        
        cpu_arch.move_to([-2, -2, 0])
        gpu_arch.move_to([2, -2, 0])
        tensor_note.next_to(gpu_arch, DOWN, buff=0.2)
        
        self.play(Write(cpu_arch), Write(gpu_arch))
        self.play(Write(tensor_note))
        self.wait(2)
    
    def section_7_decision_tree(self):
        """Section 7: When to Use What (60 seconds)"""
        title = Text("When to Use What?", font_size=36, color=ACCENT_COLOR, weight=BOLD)
        self.play(Write(title))
        self.wait(1)
        
        # Decision tree root
        root_question = Text("What's your use case?", font_size=24, color=TEXT_COLOR, weight=BOLD)
        root_question.move_to([0, 2, 0])
        self.play(Write(root_question))
        
        # Branch 1: Small models
        small_models = VGroup(
            Text("Small Models", font_size=18, color=CPU_COLOR, weight=BOLD),
            Text("• Simple tasks", font_size=14, color=TEXT_COLOR),
            Text("• Cost-sensitive", font_size=14, color=TEXT_COLOR),
            Text("• Low latency needs", font_size=14, color=TEXT_COLOR)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        small_models.move_to([-3, 0.5, 0])
        
        cpu_choice = Text("→ Choose CPU", font_size=16, color=CPU_COLOR, weight=BOLD)
        cpu_choice.next_to(small_models, DOWN, buff=0.3)
        
        # Branch 2: Large models
        large_models = VGroup(
            Text("Large Models", font_size=18, color=GPU_COLOR, weight=BOLD),
            Text("• Complex inference", font_size=14, color=TEXT_COLOR),
            Text("• High throughput", font_size=14, color=TEXT_COLOR),
            Text("• Batch processing", font_size=14, color=TEXT_COLOR)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        large_models.move_to([3, 0.5, 0])
        
        gpu_choice = Text("→ Choose GPU", font_size=16, color=GPU_COLOR, weight=BOLD)
        gpu_choice.next_to(large_models, DOWN, buff=0.3)
        
        # Draw decision tree
        line1 = Line(root_question.get_bottom(), small_models[0].get_top(), color=CPU_COLOR, stroke_width=3)
        line2 = Line(root_question.get_bottom(), large_models[0].get_top(), color=GPU_COLOR, stroke_width=3)
        
        self.play(Create(line1), Create(line2))
        self.play(Write(small_models), Write(large_models))
        self.play(Write(cpu_choice), Write(gpu_choice))
        
        # Key insight
        insight = Text("GPU wins for parallel workloads!", font_size=20, color=ACCENT_COLOR, weight=BOLD)
        insight.move_to([0, -2.5, 0])
        self.play(Write(insight))
        self.wait(2)
    
    def section_8_conclusion(self):
        """Section 8: Conclusion (30 seconds)"""
        title = Text("Key Takeaways", font_size=36, color=GOLD, weight=BOLD)
        self.play(Write(title))
        self.wait(1)
        
        takeaways = VGroup(
            Text("✓ GPUs excel at parallel AI inference", font_size=20, color=GPU_COLOR, weight=BOLD),
            Text("✓ CPUs better for small, simple models", font_size=20, color=CPU_COLOR, weight=BOLD),
            Text("✓ Choose based on your specific needs", font_size=20, color=TEXT_COLOR, weight=BOLD),
            Text("✓ Consider cost vs performance trade-offs", font_size=20, color=ACCENT_COLOR, weight=BOLD)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        takeaways.move_to([0, 0.5, 0])
        
        for takeaway in takeaways:
            self.play(Write(takeaway), run_time=0.8)
            self.wait(0.2)
        
        # Final message
        final_group = VGroup(
            Text("Thanks for watching!", font_size=28, color=ACCENT_COLOR, weight=BOLD),
            Text("Subscribe for more AI content!", font_size=20, color=TEXT_COLOR, weight=BOLD)
        ).arrange(DOWN, buff=0.3)
        final_group.move_to([0, -2, 0])
        
        self.play(Write(final_group[0]))
        self.play(Write(final_group[1]))
        self.wait(3)

# Configuration for rendering
if __name__ == "__main__":
    # To render: manim gpu_vs_cpu_animation.py CompleteGPUvsCPUAnimation -pql
    pass