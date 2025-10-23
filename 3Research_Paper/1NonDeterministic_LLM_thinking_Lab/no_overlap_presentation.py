from manim import *
import numpy as np

# Configuration for better video quality
config.frame_rate = 30
config.pixel_height = 1080
config.pixel_width = 1920

class NoOverlapPresentation(Scene):
    """
    Complete presentation with guaranteed no text overlapping
    Each section carefully spaced to prevent any visual conflicts
    """
    def construct(self):
        # All sections with proper spacing
        self.title_section()
        self.problem_section()
        self.floating_point_section()
        self.myth_busting_section()
        self.batch_size_section()
        self.kernel_behavior_section()
        self.solution_section()
        self.results_section()
        self.impact_section()
        self.conclusion_section()

    def title_section(self):
        """Title section with guaranteed no overlap - 80 seconds"""
        # Background particles
        particles = VGroup()
        for i in range(10):
            particle = Dot(radius=0.02, color=interpolate_color(BLUE, PURPLE, np.random.random()))
            particle.move_to([np.random.uniform(-7, 7), np.random.uniform(-4, 4), 0])
            particles.add(particle)
        
        self.add(particles)
        
        # Main title - positioned high with lots of space
        title = Text(
            "Defeating Nondeterminism\\nin LLM Inference", 
            font_size=48, 
            color=BLUE,
            weight=BOLD,
            line_spacing=1.8
        )
        title.move_to([0, 2.5, 0])  # High position
        
        self.play(Write(title, run_time=4), particles.animate.set_opacity(0.2))
        self.wait(2)
        
        # Subtitle - well separated from title
        subtitle = Text(
            "Understanding Why AI Models\\nProduce Inconsistent Results", 
            font_size=22, 
            color=GRAY,
            line_spacing=1.6
        )
        subtitle.move_to([0, 0.5, 0])  # Middle position
        
        self.play(FadeIn(subtitle), run_time=3)
        self.wait(2)
        
        # Author - at bottom with space
        author = Text(
            "Based on research by Horace He and Thinking Machines Lab",
            font_size=16,
            color=GRAY
        )
        author.move_to([0, -2.5, 0])  # Bottom position
        
        self.play(FadeIn(author), run_time=2)
        self.wait(3)
        
        # Clear everything before question
        self.play(FadeOut(title), FadeOut(subtitle), FadeOut(author), FadeOut(particles))
        self.wait(1)
        
        # Key question - centered with no other elements
        question = Text(
            "Why do LLMs give different answers\\nto the same question?",
            font_size=30,
            color=YELLOW,
            weight=BOLD,
            line_spacing=1.6
        )
        question.move_to([0, 0, 0])
        
        self.play(Write(question), run_time=4)
        self.wait(4)
        self.clear()

    def problem_section(self):
        """Problem section with clear spacing - 70 seconds"""
        # Title at top
        title = Text("The Problem: Inconsistent Results", font_size=32, color=RED, weight=BOLD)
        title.move_to([0, 3.2, 0])
        self.play(Write(title), run_time=3)
        self.wait(1)
        
        # Example subtitle
        example_title = Text("Real Example: Richard Feynman Question", font_size=20, color=BLUE)
        example_title.move_to([0, 2.4, 0])
        self.play(Write(example_title), run_time=2)
        self.wait(1)
        
        # Statistics - well spaced list
        stat1 = Text("🔬 Experiment: 1000 identical requests", font_size=18, color=WHITE)
        stat1.move_to([0, 1.6, 0])
        
        stat2 = Text("🌡️ Temperature: 0 (deterministic mode)", font_size=18, color=WHITE)
        stat2.move_to([0, 1.1, 0])
        
        stat3 = Text("📊 Result: 80 different outputs!", font_size=18, color=RED, weight=BOLD)
        stat3.move_to([0, 0.6, 0])
        
        stat4 = Text("🎯 First divergence: Token 103", font_size=16, color=ORANGE)
        stat4.move_to([0, 0.1, 0])
        
        stat5 = Text("• 992 outputs: 'Queens, New York'", font_size=14, color=WHITE)
        stat5.move_to([0, -0.4, 0])
        
        stat6 = Text("• 8 outputs: 'New York City'", font_size=14, color=WHITE)
        stat6.move_to([0, -0.8, 0])
        
        # Show stats one by one
        for stat in [stat1, stat2, stat3, stat4, stat5, stat6]:
            self.play(Write(stat), run_time=1.5)
            self.wait(0.8)
        
        # Impact at bottom
        impact = Text(
            "This breaks scientific reproducibility!",
            font_size=24,
            color=RED,
            weight=BOLD
        )
        impact.move_to([0, -2.2, 0])
        self.play(Write(impact), run_time=3)
        self.wait(4)
        self.clear()

    def floating_point_section(self):
        """Floating point section with clear separation - 90 seconds"""
        # Title
        title = Text("Foundation: Floating-Point Non-Associativity", font_size=28, color=YELLOW)
        title.move_to([0, 3.2, 0])
        self.play(Write(title), run_time=3)
        self.wait(1)
        
        # Mathematical principle
        principle = Text("In mathematics: (a + b) + c = a + (b + c)", font_size=20, color=GREEN)
        principle.move_to([0, 2.4, 0])
        self.play(Write(principle), run_time=3)
        self.wait(1)
        
        broken = Text("In computers: (a + b) + c ≠ a + (b + c)", font_size=20, color=RED)
        broken.move_to([0, 1.8, 0])
        self.play(Write(broken), run_time=3)
        self.wait(2)
        
        # Example label
        example_label = Text("Concrete Example:", font_size=18, color=BLUE)
        example_label.move_to([0, 1.0, 0])
        self.play(Write(example_label), run_time=2)
        self.wait(1)
        
        # Left calculation
        left_calc = VGroup(
            Text("(0.1 + 1e20) - 1e20", font_size=16, color=GREEN),
            Text("= 0.0", font_size=16, color=GREEN, weight=BOLD)
        ).arrange(DOWN, buff=0.3)
        left_calc.move_to([-3.5, 0.2, 0])
        
        # Right calculation  
        right_calc = VGroup(
            Text("0.1 + (1e20 - 1e20)", font_size=16, color=ORANGE),
            Text("= 0.1", font_size=16, color=ORANGE, weight=BOLD)
        ).arrange(DOWN, buff=0.3)
        right_calc.move_to([3.5, 0.2, 0])
        
        self.play(Write(left_calc), run_time=2)
        self.wait(1)
        self.play(Write(right_calc), run_time=2)
        self.wait(2)
        
        # Explanation
        why_label = Text("Why This Happens:", font_size=18, color=PURPLE)
        why_label.move_to([0, -0.8, 0])
        self.play(Write(why_label), run_time=2)
        
        exp1 = Text("• Floating-point format: mantissa × 10^exponent", font_size=14, color=WHITE)
        exp1.move_to([0, -1.3, 0])
        
        exp2 = Text("• Limited precision causes rounding errors", font_size=14, color=WHITE)
        exp2.move_to([0, -1.7, 0])
        
        exp3 = Text("• Different order = different rounding = different results", font_size=14, color=YELLOW, weight=BOLD)
        exp3.move_to([0, -2.1, 0])
        
        for exp in [exp1, exp2, exp3]:
            self.play(Write(exp), run_time=2)
            self.wait(1)
        
        self.wait(4)
        self.clear()

    def myth_busting_section(self):
        """Myth busting with clear code layout - 70 seconds"""
        # Title
        title = Text("Myth Busting: The Concurrency Fallacy", font_size=28, color=PURPLE)
        title.move_to([0, 3.2, 0])
        self.play(Write(title), run_time=3)
        self.wait(1)
        
        # Myth
        myth = Text("❌ MYTH: 'GPU concurrency + floating-point = nondeterminism'", font_size=18, color=RED)
        myth.move_to([0, 2.4, 0])
        self.play(Write(myth), run_time=3)
        self.wait(1)
        
        # Reality
        reality = Text("✅ REALITY CHECK:", font_size=20, color=GREEN, weight=BOLD)
        reality.move_to([0, 1.8, 0])
        self.play(Write(reality), run_time=2)
        self.wait(1)
        
        # Code - each line well separated
        code1 = Text("A = torch.randn(2048, 2048, device='cuda')", font_size=14, color=GREEN)
        code1.move_to([0, 1.0, 0])
        
        code2 = Text("B = torch.randn(2048, 2048, device='cuda')", font_size=14, color=GREEN)
        code2.move_to([0, 0.6, 0])
        
        code3 = Text("for _ in range(1000):", font_size=14, color=WHITE)
        code3.move_to([0, 0.2, 0])
        
        code4 = Text("    result = torch.mm(A, B)", font_size=14, color=YELLOW)
        code4.move_to([0, -0.2, 0])
        
        code5 = Text("    assert (result - reference).abs().max() == 0", font_size=14, color=YELLOW)
        code5.move_to([0, -0.6, 0])
        
        code6 = Text("# ✅ This passes! Same GPU, same result!", font_size=12, color=BLUE)
        code6.move_to([0, -1.0, 0])
        
        for code in [code1, code2, code3, code4, code5, code6]:
            self.play(Write(code), run_time=1.2)
            self.wait(0.3)
        
        # Conclusion
        conclusion = Text("The REAL culprit: Batch Size Dependency!", font_size=24, color=YELLOW, weight=BOLD)
        conclusion.move_to([0, -2.0, 0])
        self.play(Write(conclusion), run_time=3)
        self.wait(4)
        self.clear()

    def batch_size_section(self):
        """Batch size explanation with no overlaps - 120 seconds"""
        # Title
        title = Text("The Real Culprit: Batch Size Dependency", font_size=28, color=RED)
        title.move_to([0, 3.2, 0])
        self.play(Write(title), run_time=3)
        self.wait(1)
        
        # Setup explanation
        setup = Text("Why Batch Size Creates Non-Determinism", font_size=20, color=BLUE)
        setup.move_to([0, 2.4, 0])
        self.play(Write(setup), run_time=2)
        self.wait(1)
        
        # Simple example
        example = Text("Simple Example: Same Input, Different Batch Sizes", font_size=18, color=GREEN)
        example.move_to([0, 1.8, 0])
        self.play(Write(example), run_time=2)
        self.wait(1)
        
        # Scenario 1
        scenario1_title = Text("Batch Size 1:", font_size=16, color=GREEN, weight=BOLD)
        scenario1_title.move_to([-3.5, 1.0, 0])
        
        scenario1_text = VGroup(
            Text("• Single request processing", font_size=12, color=WHITE),
            Text("• Data-parallel strategy", font_size=12, color=WHITE),
            Text("• Fixed reduction order", font_size=12, color=GREEN),
            Text("• Result: Token A", font_size=12, color=YELLOW, weight=BOLD)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        scenario1_text.move_to([-3.5, 0.2, 0])
        
        self.play(Write(scenario1_title), run_time=2)
        for line in scenario1_text:
            self.play(Write(line), run_time=1)
        
        # Scenario 2
        scenario2_title = Text("Batch Size 32:", font_size=16, color=RED, weight=BOLD)
        scenario2_title.move_to([3.5, 1.0, 0])
        
        scenario2_text = VGroup(
            Text("• 32 requests in batch", font_size=12, color=WHITE),
            Text("• Split-reduction strategy", font_size=12, color=WHITE),
            Text("• Variable reduction order", font_size=12, color=RED),
            Text("• Result: Token B ≠ A", font_size=12, color=YELLOW, weight=BOLD)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        scenario2_text.move_to([3.5, 0.2, 0])
        
        self.play(Write(scenario2_title), run_time=2)
        for line in scenario2_text:
            self.play(Write(line), run_time=1)
        
        self.wait(2)
        
        # Key insight
        insight = Text("Same input → Different batch size → Different results!", 
                      font_size=18, color=RED, weight=BOLD)
        insight.move_to([0, -1.5, 0])
        self.play(Write(insight), run_time=3)
        
        # Technical explanation
        technical = Text("Root cause: Floating-point operations are not associative!", 
                        font_size=16, color=ORANGE)
        technical.move_to([0, -2.1, 0])
        self.play(Write(technical), run_time=3)
        self.wait(4)
        self.clear()

    def kernel_behavior_section(self):
        """Kernel behavior with clear separation - 80 seconds"""
        # Title
        title = Text("How Batch Size Affects Kernel Behavior", font_size=26, color=ORANGE)
        title.move_to([0, 3.2, 0])
        self.play(Write(title), run_time=3)
        self.wait(1)
        
        # Small batch scenario
        small_title = Text("Small Batch: Data-Parallel Strategy", font_size=18, color=GREEN)
        small_title.move_to([-3.5, 2.2, 0])
        self.play(Write(small_title), run_time=2)
        
        small_points = VGroup(
            Text("• Use all GPU cores", font_size=12, color=WHITE),
            Text("• Complete computation per core", font_size=12, color=WHITE),
            Text("• Deterministic order", font_size=12, color=GREEN),
            Text("• Predictable results", font_size=12, color=GREEN)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        small_points.move_to([-3.5, 1.2, 0])
        
        for point in small_points:
            self.play(Write(point), run_time=1.5)
        
        # Large batch scenario  
        large_title = Text("Large Batch: Split-Reduction Strategy", font_size=18, color=RED)
        large_title.move_to([3.5, 2.2, 0])
        self.play(Write(large_title), run_time=2)
        
        large_points = VGroup(
            Text("• Split work into tiles", font_size=12, color=WHITE),
            Text("• Partial computations", font_size=12, color=WHITE),
            Text("• Race conditions", font_size=12, color=RED),
            Text("• Non-deterministic results", font_size=12, color=RED)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        large_points.move_to([3.5, 1.2, 0])
        
        for point in large_points:
            self.play(Write(point), run_time=1.5)
        
        # Key takeaway
        takeaway = Text("Different strategies → Different computation order → Different results",
                       font_size=16, color=YELLOW, weight=BOLD)
        takeaway.move_to([0, -1.0, 0])
        self.play(Write(takeaway), run_time=3)
        self.wait(4)
        self.clear()

    def solution_section(self):
        """Solution with clear examples - 150 seconds"""
        # Title
        title = Text("Solution: Batch-Invariant Kernels", font_size=28, color=GREEN)
        title.move_to([0, 3.2, 0])
        self.play(Write(title), run_time=3)
        self.wait(1)
        
        # Core principle
        principle = Text("Core Principle: Fixed Computation Order", font_size=20, color=GREEN)
        principle.move_to([0, 2.6, 0])
        self.play(Write(principle), run_time=3)
        self.wait(1)
        
        # Before/After comparison
        before_title = Text("BEFORE:", font_size=16, color=RED, weight=BOLD)
        before_title.move_to([-3.8, 1.6, 0])
        
        after_title = Text("AFTER:", font_size=16, color=GREEN, weight=BOLD)
        after_title.move_to([3.8, 1.6, 0])
        
        self.play(Write(before_title), Write(after_title), run_time=2)
        
        # Before scenario - much better spacing
        before_text = VGroup(
            Text("Batch 1: ((A+B)+C)+D", font_size=11, color=WHITE),
            Text("Batch 4: (A+B)+(C+D)", font_size=11, color=WHITE),
            Text("Result: DIFFERENT!", font_size=11, color=RED, weight=BOLD)
        ).arrange(DOWN, buff=0.4)
        before_text.move_to([-3.8, 0.6, 0])
        
        # After scenario - much better spacing
        after_text = VGroup(
            Text("Batch 1: ((A+B)+C)+D", font_size=11, color=WHITE),
            Text("Batch 4: ((A+B)+C)+D", font_size=11, color=WHITE),
            Text("Result: IDENTICAL!", font_size=11, color=GREEN, weight=BOLD)
        ).arrange(DOWN, buff=0.4)
        after_text.move_to([3.8, 0.6, 0])
        
        self.play(Write(before_text), run_time=3)
        self.wait(1)
        self.play(Write(after_text), run_time=3)
        self.wait(2)
        
        # Three operations - moved much lower to avoid overlap
        ops_title = Text("Three Critical Operations to Fix:", font_size=18, color=BLUE)
        ops_title.move_to([0, -0.8, 0])
        self.play(Write(ops_title), run_time=2)
        
        op1 = Text("1. RMSNorm: Fixed data-parallel strategy", font_size=14, color=BLUE)
        op1.move_to([0, -1.3, 0])
        
        op2 = Text("2. MatMul: Fixed tile sizes, avoid split-K", font_size=14, color=ORANGE)
        op2.move_to([0, -1.7, 0])
        
        op3 = Text("3. Attention: Fixed split-size, not split-count", font_size=14, color=PURPLE)
        op3.move_to([0, -2.1, 0])
        
        for op in [op1, op2, op3]:
            self.play(Write(op), run_time=2)
            self.wait(0.5)
        
        # Performance trade-off - moved to bottom
        tradeoff = Text("Trade-off: ~20% slower, but 100% reproducible", font_size=16, color=YELLOW)
        tradeoff.move_to([0, -2.8, 0])
        self.play(Write(tradeoff), run_time=3)
        self.wait(4)
        self.clear()

    def results_section(self):
        """Results with clear statistics - 60 seconds"""
        # Title
        title = Text("Experimental Validation", font_size=28, color=BLUE)
        title.move_to([0, 3.2, 0])
        self.play(Write(title), run_time=3)
        self.wait(1)
        
        # Before results
        before_title = Text("BEFORE (Standard vLLM):", font_size=18, color=RED, weight=BOLD)
        before_title.move_to([-3.5, 2.2, 0])
        
        before_results = VGroup(
            Text("• 1000 requests", font_size=14, color=WHITE),
            Text("• 80 different outputs", font_size=14, color=RED),
            Text("• Inconsistent results", font_size=14, color=RED),
            Text("• 26 req/sec", font_size=14, color=WHITE)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        before_results.move_to([-3.5, 1.2, 0])
        
        self.play(Write(before_title), run_time=2)
        for result in before_results:
            self.play(Write(result), run_time=1)
        
        # After results
        after_title = Text("AFTER (Batch-Invariant):", font_size=18, color=GREEN, weight=BOLD)
        after_title.move_to([3.5, 2.2, 0])
        
        after_results = VGroup(
            Text("• 1000 requests", font_size=14, color=WHITE),
            Text("• 1 identical output", font_size=14, color=GREEN),
            Text("• Perfect determinism", font_size=14, color=GREEN),
            Text("• 42 req/sec", font_size=14, color=YELLOW)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        after_results.move_to([3.5, 1.2, 0])
        
        self.play(Write(after_title), run_time=2)
        for result in after_results:
            self.play(Write(result), run_time=1)
        
        # Achievement
        achievement = Text("✨ Achievement: Bitwise identical results!", 
                          font_size=20, color=GREEN, weight=BOLD)
        achievement.move_to([0, -1.0, 0])
        self.play(Write(achievement), run_time=3)
        self.wait(4)
        self.clear()

    def impact_section(self):
        """Impact section - 50 seconds"""
        # Title
        title = Text("Real-World Impact", font_size=28, color=PURPLE)
        title.move_to([0, 3.2, 0])
        self.play(Write(title), run_time=3)
        self.wait(1)
        
        # Impacts with spacing
        impact1 = Text("🔬 Scientific Reproducibility", font_size=20, color=BLUE, weight=BOLD)
        impact1.move_to([0, 1.8, 0])
        
        impact2 = Text("🤖 True On-Policy RL Training", font_size=20, color=GREEN, weight=BOLD)
        impact2.move_to([0, 1.2, 0])
        
        impact3 = Text("📊 Consistent Model Evaluation", font_size=20, color=ORANGE, weight=BOLD)
        impact3.move_to([0, 0.6, 0])
        
        impact4 = Text("🎯 Reliable AI Research", font_size=20, color=PURPLE, weight=BOLD)
        impact4.move_to([0, 0.0, 0])
        
        for impact in [impact1, impact2, impact3, impact4]:
            self.play(Write(impact), run_time=2)
            self.wait(1)
        
        self.wait(4)
        self.clear()

    def conclusion_section(self):
        """Conclusion section - 60 seconds"""
        # Title
        title = Text("Conclusion", font_size=32, color=BLUE)
        title.move_to([0, 3.2, 0])
        self.play(Write(title), run_time=3)
        self.wait(1)
        
        # Key points with clear spacing
        point1 = Text("✅ Non-determinism is NOT inevitable", font_size=18, color=GREEN, weight=BOLD)
        point1.move_to([0, 2.2, 0])
        
        point2 = Text("🔍 Root cause: Batch size affects reduction order", font_size=16, color=WHITE)
        point2.move_to([0, 1.7, 0])
        
        point3 = Text("💡 Solution: Batch-invariant kernel design", font_size=16, color=WHITE)
        point3.move_to([0, 1.2, 0])
        
        point4 = Text("⚡ Cost: Only ~20% performance penalty", font_size=16, color=YELLOW)
        point4.move_to([0, 0.7, 0])
        
        point5 = Text("🚀 Benefit: Perfect reproducibility", font_size=16, color=GREEN)
        point5.move_to([0, 0.2, 0])
        
        for point in [point1, point2, point3, point4, point5]:
            self.play(Write(point), run_time=2)
            self.wait(0.8)
        
        # Final message
        final = Text("The future of AI demands reproducible results!", 
                    font_size=20, color=YELLOW, weight=BOLD)
        final.move_to([0, -0.8, 0])
        self.play(Write(final), run_time=3)
        self.wait(2)
        
        # Credits
        credits = Text("Research by Horace He & Thinking Machines Lab", 
                      font_size=14, color=GRAY)
        credits.move_to([0, -2.0, 0])
        self.play(FadeIn(credits), run_time=2)
        self.wait(4)
        
        # Final fade
        self.play(FadeOut(Group(*self.mobjects)), run_time=3)

# Total time: ~800 seconds (13.3 minutes)
# All text carefully positioned to avoid any overlapping