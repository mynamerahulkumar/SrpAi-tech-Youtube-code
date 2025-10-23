from manim import *
import numpy as np

# Configuration for better video quality and slower pace
config.frame_rate = 30
config.pixel_height = 1080
config.pixel_width = 1920

# Custom colors for better visibility
BRIGHT_GREEN = "#00FF41"
BRIGHT_RED = "#FF073A"
BRIGHT_BLUE = "#0080FF"
BRIGHT_YELLOW = "#FFD700"
BRIGHT_ORANGE = "#FF8C00"
BRIGHT_PURPLE = "#9966FF"
SOFT_WHITE = "#F0F0F0"
LIGHT_GRAY = "#CCCCCC"

class ComprehensiveLLMPresentation(Scene):
    """
    Complete 6-8 minute presentation covering all concepts from the blog post
    """
    def construct(self):
        # Scene 1: Title and Introduction (80 seconds - slowed down)
        self.title_section()
        
        # Scene 2: Problem Definition (60 seconds - slowed down)
        self.problem_section()
        
        # Scene 3: Floating Point Foundation (120 seconds - slowed down)
        self.floating_point_section()
        
        # Scene 4: Debunking Myths (60 seconds - slowed down)
        self.myth_busting_section()
        
        # Scene 5: The Real Culprit (160 seconds - enhanced + slowed)
        self.batch_size_section()
        
        # Scene 6: Kernel Behavior Deep Dive (80 seconds - slowed down)
        self.kernel_behavior_section()
        
        # Scene 7: Solution Architecture (200 seconds - enhanced + slowed for clarity)
        self.solution_section()
        
        # Scene 8: Experimental Results (45 seconds)
        self.results_section()
        
        # Scene 9: Real-World Impact (30 seconds)
        self.impact_section()
        
        # Scene 10: Conclusion (30 seconds)
        self.conclusion_section()

    def title_section(self):
        """Title and introduction - 80 seconds (slowed down)"""
        # Animated background
        particles = VGroup()
        for i in range(15):
            particle = Dot(radius=0.02, color=interpolate_color(BLUE, PURPLE, np.random.random()))
            particle.move_to([np.random.uniform(-7, 7), np.random.uniform(-4, 4), 0])
            particles.add(particle)
        
        self.add(particles)
        
        # Main title with better spacing
        title = Text(
            "Defeating Nondeterminism\\nin LLM Inference", 
            font_size=52, 
            color=BLUE,
            weight=BOLD,
            line_spacing=1.5
        )
        
        subtitle = Text(
            "Understanding Why AI Models\\nProduce Inconsistent Results", 
            font_size=24, 
            color=GRAY,
            line_spacing=1.5
        )
        subtitle.next_to(title, DOWN, buff=1.2)
        
        author = Text(
            "Based on research by Horace He and Thinking Machines Lab",
            font_size=16,
            color=GRAY
        )
        author.to_edge(DOWN, buff=1.5)
        
        # Slower animations
        self.play(
            Write(title, run_time=4),
            particles.animate.set_opacity(0.2),
            run_time=4
        )
        self.wait(1)
        self.play(FadeIn(subtitle, shift=UP), run_time=3)
        self.wait(1)
        self.play(FadeIn(author), run_time=2)
        self.wait(3)
        
        # Key question with better positioning
        question = Text(
            "Why do LLMs give different answers\\nto the same question?",
            font_size=32,
            color=YELLOW,
            weight=BOLD,
            line_spacing=1.4
        )
        question.move_to([0, 0, 0])
        
        self.play(
            Transform(title, question),
            FadeOut(subtitle),
            FadeOut(author),
            FadeOut(particles),
            run_time=4
        )
        self.wait(4)
        self.clear()

    def problem_section(self):
        """Problem definition with real examples - 60 seconds (slowed down)"""
        title = Text("The Problem: Inconsistent Results", font_size=36, color=BRIGHT_RED)
        title.to_edge(UP, buff=1)
        self.play(Write(title), run_time=3)
        self.wait(1)
        
        # Real example from the blog
        example_title = Text("Real Example: Richard Feynman Question", font_size=24, color=BRIGHT_BLUE)
        example_title.move_to([0, 2.5, 0])
        self.play(Write(example_title), run_time=2)
        self.wait(1)
        
        # Statistics from the blog with better spacing
        stats = VGroup(
            Text("🔬 Experiment: 1000 identical requests", font_size=20, color=SOFT_WHITE),
            Text("🌡️ Temperature: 0 (deterministic mode)", font_size=20, color=SOFT_WHITE),
            Text("📊 Result: 80 different outputs!", font_size=20, color=BRIGHT_RED, weight=BOLD),
            Text("🎯 First divergence: Token 103", font_size=18, color=BRIGHT_ORANGE),
            Text("   • 992 outputs: 'Queens, New York'", font_size=16, color=SOFT_WHITE),
            Text("   • 8 outputs: 'New York City'", font_size=16, color=SOFT_WHITE)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.6)
        stats.move_to([0, 0.3, 0])
        
        for i, stat in enumerate(stats):
            self.play(Write(stat), run_time=1.5)
            self.wait(0.7)
        
        # Impact statement with better positioning
        impact = Text(
            "This breaks scientific reproducibility!",
            font_size=28,
            color=BRIGHT_RED,
            weight=BOLD
        )
        impact.move_to([0, -2.8, 0])
        self.play(Write(impact), run_time=3)
        self.wait(4)
        self.clear()

    def floating_point_section(self):
        """Detailed floating point explanation - 120 seconds (slowed down)"""
        title = Text("Foundation: Floating-Point Non-Associativity", font_size=32, color=BRIGHT_YELLOW)
        title.to_edge(UP, buff=1)
        self.play(Write(title), run_time=3)
        self.wait(1)
        
        # Mathematical principle with better spacing
        principle = Text("In mathematics: (a + b) + c = a + (b + c)", font_size=24, color=BRIGHT_GREEN)
        principle.move_to([0, 2.8, 0])
        self.play(Write(principle), run_time=3)
        self.wait(1)
        
        broken = Text("In computers: (a + b) + c ≠ a + (b + c)", font_size=24, color=BRIGHT_RED)
        broken.move_to([0, 2.2, 0])
        self.play(Write(broken), run_time=3)
        self.wait(2)
        
        # Concrete example with clear separation
        example_title = Text("Concrete Example:", font_size=20, color=BRIGHT_BLUE)
        example_title.move_to([0, 1.4, 0])
        self.play(Write(example_title), run_time=2)
        self.wait(1)
        
        # Two calculations side by side with better spacing
        calc1_box = Rectangle(height=1.8, width=6, color=BRIGHT_GREEN, fill_opacity=0.15, stroke_width=2)
        calc1_box.move_to([-3.2, 0.2, 0])
        calc1_text = VGroup(
            Text("(0.1 + 1e20) - 1e20", font_size=16, color=BRIGHT_GREEN, weight=BOLD),
            Text("= 0.0", font_size=16, color=BRIGHT_GREEN, weight=BOLD)
        ).arrange(DOWN, buff=0.4)
        calc1_text.move_to(calc1_box.get_center())
        
        calc2_box = Rectangle(height=1.8, width=6, color=BRIGHT_ORANGE, fill_opacity=0.15, stroke_width=2)
        calc2_box.move_to([3.2, 0.2, 0])
        calc2_text = VGroup(
            Text("0.1 + (1e20 - 1e20)", font_size=16, color=BRIGHT_ORANGE, weight=BOLD),
            Text("= 0.1", font_size=16, color=BRIGHT_ORANGE, weight=BOLD)
        ).arrange(DOWN, buff=0.4)
        calc2_text.move_to(calc2_box.get_center())
        
        self.play(Create(calc1_box), Write(calc1_text), run_time=3)
        self.wait(1)
        self.play(Create(calc2_box), Write(calc2_text), run_time=3)
        self.wait(2)
        
        # Why this happens with better positioning
        why_title = Text("Why This Happens:", font_size=20, color=BRIGHT_PURPLE)
        why_title.move_to([0, -1.2, 0])
        self.play(Write(why_title), run_time=2)
        self.wait(1)
        
        explanation = VGroup(
            Text("• Floating-point format: mantissa × 10^exponent", font_size=16, color=SOFT_WHITE),
            Text("• Limited precision (e.g., 3 significant digits)", font_size=16, color=SOFT_WHITE),
            Text("• Adding different scales causes rounding", font_size=16, color=SOFT_WHITE),
            Text("• Different order = different rounding = different results", font_size=16, color=BRIGHT_YELLOW, weight=BOLD)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        explanation.move_to([0, -2.4, 0])
        
        for exp in explanation:
            self.play(Write(exp), run_time=2)
            self.wait(0.8)
        
        self.wait(4)
        self.clear()

    def myth_busting_section(self):
        """Debunking the concurrency myth - 60 seconds (slowed down)"""
        title = Text("Myth Busting: The Concurrency Fallacy", font_size=32, color=BRIGHT_PURPLE)
        title.to_edge(UP, buff=1)
        self.play(Write(title), run_time=3)
        self.wait(1)
        
        # Common misconception with better positioning
        myth = Text(
            "❌ MYTH: 'GPU concurrency + floating-point = nondeterminism'",
            font_size=20,
            color=BRIGHT_RED
        )
        myth.move_to([0, 2.5, 0])
        self.play(Write(myth), run_time=3)
        self.wait(1)
        
        # Reality check
        reality = Text("✅ REALITY CHECK:", font_size=24, color=BRIGHT_GREEN, weight=BOLD)
        reality.move_to([0, 1.7, 0])
        self.play(Write(reality), run_time=2)
        self.wait(1)
        
        # Code example with better spacing
        code_bg = Rectangle(height=3, width=12, color=BLACK, fill_opacity=0.9, stroke_color=BRIGHT_BLUE, stroke_width=2)
        code_bg.move_to([0, -0.2, 0])
        
        code = VGroup(
            Text("A = torch.randn(2048, 2048, device='cuda')", font_size=14, color=BRIGHT_GREEN),
            Text("B = torch.randn(2048, 2048, device='cuda')", font_size=14, color=BRIGHT_GREEN),
            Text("for _ in range(1000):", font_size=14, color=SOFT_WHITE),
            Text("    result = torch.mm(A, B)", font_size=14, color=BRIGHT_YELLOW),
            Text("    assert (result - reference).abs().max() == 0", font_size=14, color=BRIGHT_YELLOW),
            Text("# ✅ This passes! Same GPU, same result every time!", font_size=12, color=BRIGHT_BLUE)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        code.move_to(code_bg.get_center())
        
        self.play(FadeIn(code_bg), run_time=2)
        for line in code:
            self.play(Write(line), run_time=1.2)
            self.wait(0.3)
        
        # The real culprit with better positioning
        real_culprit = Text(
            "The REAL culprit: Batch Size Dependency!",
            font_size=28,
            color=BRIGHT_YELLOW,
            weight=BOLD
        )
        real_culprit.move_to([0, -2.8, 0])
        self.play(Write(real_culprit), run_time=3)
        self.wait(4)
        self.clear()

    def batch_size_section(self):
        """The real culprit: batch size dependency with detailed examples - 160 seconds (slowed down)"""
        title = Text("The Real Culprit: Batch Size Dependency", font_size=32, color=BRIGHT_RED)
        title.to_edge(UP, buff=1)
        self.play(Write(title), run_time=3)
        self.wait(1)
        
        # Part 1: The Setup - Why batch size matters (30s)
        setup_title = Text("Why Batch Size Creates Non-Determinism", font_size=24, color=BLUE)
        setup_title.move_to([0, 2.5, 0])
        self.play(Write(setup_title), run_time=2)
        
        # Server visualization with request queue
        server = RoundedRectangle(height=2, width=3.5, color=BLUE, fill_opacity=0.3)
        server_label = Text("LLM Server", font_size=16, color=WHITE, weight=BOLD)
        server_label.move_to(server.get_center())
        server_group = VGroup(server, server_label)
        server_group.move_to([-4, 0, 0])
        
        # Request queue
        queue_label = Text("Request Queue", font_size=14, color=WHITE)
        queue_label.move_to([0, 1, 0])
        
        requests = VGroup()
        colors = [GREEN, ORANGE, YELLOW, PURPLE, PINK, RED, BLUE]
        for i in range(7):
            req = Rectangle(height=0.4, width=0.8, color=colors[i], fill_opacity=0.7)
            req_label = Text(f"R{i+1}", font_size=10, color=WHITE)
            req_label.move_to(req.get_center())
            req_group = VGroup(req, req_label)
            req_group.move_to([i*0.9 - 2.7, 0.2, 0])
            requests.add(req_group)
        
        self.play(Create(server_group), Write(queue_label), Create(requests), run_time=3)
        
        # Batching explanation
        batch_explanation = Text("Server groups requests into batches for efficiency", font_size=16, color=WHITE)
        batch_explanation.move_to([0, -1, 0])
        self.play(Write(batch_explanation), run_time=2)
        self.wait(2)
        self.clear()
        
        # Part 2: Concrete Example - Same request, different batch sizes (40s)
        title2 = Text("Concrete Example: Same Input, Different Outcomes", font_size=28, color=ORANGE)
        title2.to_edge(UP)
        self.play(Write(title2), run_time=2)
        
        # Example request
        example_req = Text("Request: 'Explain quantum computing'", font_size=20, color=GREEN, weight=BOLD)
        example_req.move_to([0, 2.5, 0])
        self.play(Write(example_req), run_time=2)
        
        # Scenario 1: Batch size 1
        scenario1_title = Text("Scenario 1: Batch Size = 1", font_size=18, color=BLUE)
        scenario1_title.move_to([-3, 1.5, 0])
        self.play(Write(scenario1_title), run_time=1)
        
        scenario1_box = Rectangle(height=2.5, width=5, color=BLUE, fill_opacity=0.1)
        scenario1_box.move_to([-3, 0, 0])
        
        scenario1_content = VGroup(
            Text("• Single request processing", font_size=14, color=WHITE),
            Text("• GPU: 8192 cores available", font_size=14, color=WHITE),
            Text("• Strategy: Data-parallel", font_size=14, color=GREEN),
            Text("• Each core: 1 token", font_size=14, color=WHITE),
            Text("• Reduction: Linear order", font_size=14, color=GREEN),
            Text("• Result: Token A", font_size=14, color=YELLOW, weight=BOLD)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        scenario1_content.move_to(scenario1_box.get_center())
        
        self.play(Create(scenario1_box), Write(scenario1_content), run_time=3)
        
        # Scenario 2: Batch size 32
        scenario2_title = Text("Scenario 2: Batch Size = 32", font_size=18, color=RED)
        scenario2_title.move_to([3, 1.5, 0])
        self.play(Write(scenario2_title), run_time=1)
        
        scenario2_box = Rectangle(height=2.5, width=5, color=RED, fill_opacity=0.1)
        scenario2_box.move_to([3, 0, 0])
        
        scenario2_content = VGroup(
            Text("• 32 requests in batch", font_size=14, color=WHITE),
            Text("• GPU: 8192 cores available", font_size=14, color=WHITE),
            Text("• Strategy: Split-reduction", font_size=14, color=RED),
            Text("• Split into 256 chunks", font_size=14, color=WHITE),
            Text("• Reduction: Parallel, race condition", font_size=14, color=RED),
            Text("• Result: Token B", font_size=14, color=YELLOW, weight=BOLD)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        scenario2_content.move_to(scenario2_box.get_center())
        
        self.play(Create(scenario2_box), Write(scenario2_content), run_time=3)
        
        # Highlight the difference
        difference = Text("Same input → Different batch size → Different results!", 
                         font_size=20, color=RED, weight=BOLD)
        difference.move_to([0, -2.5, 0])
        self.play(Write(difference), run_time=2)
        self.wait(3)
        self.clear()
        
        # Part 3: Technical Deep Dive - Why this happens (50s)
        title3 = Text("Technical Deep Dive: The Mathematics Behind It", font_size=28, color=PURPLE)
        title3.to_edge(UP)
        self.play(Write(title3), run_time=2)
        
        # Mathematical explanation
        math_title = Text("Matrix Multiplication Example", font_size=20, color=BLUE)
        math_title.move_to([0, 2.5, 0])
        self.play(Write(math_title), run_time=1)
        
        # Show the computation difference
        computation_title = Text("Computing: A × B (where A, B are 4096×4096 matrices)", font_size=16, color=WHITE)
        computation_title.next_to(math_title, DOWN, buff=0.5)
        self.play(Write(computation_title), run_time=2)
        
        # Small batch computation
        small_batch_title = Text("Small Batch (1-4 requests):", font_size=18, color=GREEN)
        small_batch_title.move_to([-3, 1.2, 0])
        self.play(Write(small_batch_title), run_time=1)
        
        small_batch_box = Rectangle(height=2, width=5.5, color=GREEN, fill_opacity=0.1)
        small_batch_box.move_to([-3, 0, 0])
        
        small_batch_content = VGroup(
            Text("1. Use all 8192 GPU cores", font_size=12, color=WHITE),
            Text("2. Each core: complete row×column", font_size=12, color=WHITE),
            Text("3. Accumulation order: row-wise", font_size=12, color=WHITE),
            Text("4. Sum: a₁+a₂+a₃+...+a₄₀₉₆", font_size=12, color=GREEN),
            Text("5. Deterministic reduction tree", font_size=12, color=WHITE),
            Text("6. Final result: R₁", font_size=12, color=YELLOW, weight=BOLD)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        small_batch_content.move_to(small_batch_box.get_center())
        
        self.play(Create(small_batch_box), Write(small_batch_content), run_time=4)
        
        # Large batch computation
        large_batch_title = Text("Large Batch (32+ requests):", font_size=18, color=RED)
        large_batch_title.move_to([3, 1.2, 0])
        self.play(Write(large_batch_title), run_time=1)
        
        large_batch_box = Rectangle(height=2, width=5.5, color=RED, fill_opacity=0.1)
        large_batch_box.move_to([3, 0, 0])
        
        large_batch_content = VGroup(
            Text("1. Split matrix into 256 tiles", font_size=12, color=WHITE),
            Text("2. Each core: partial computation", font_size=12, color=WHITE),
            Text("3. Accumulation order: depends on timing", font_size=12, color=RED),
            Text("4. Sum: (a₁+a₂)+(a₃+a₄)+...", font_size=12, color=RED),
            Text("5. Non-deterministic reduction", font_size=12, color=WHITE),
            Text("6. Final result: R₂ ≠ R₁", font_size=12, color=YELLOW, weight=BOLD)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        large_batch_content.move_to(large_batch_box.get_center())
        
        self.play(Create(large_batch_box), Write(large_batch_content), run_time=4)
        
        # The key insight
        key_insight = Text("Key: Floating-point addition is NOT associative!", 
                          font_size=18, color=RED, weight=BOLD)
        key_insight.move_to([0, -2.2, 0])
        self.play(Write(key_insight), run_time=2)
        
        mathematical_proof = Text("(a + b) + c ≠ a + (b + c) due to rounding errors", 
                                 font_size=16, color=ORANGE)
        mathematical_proof.next_to(key_insight, DOWN, buff=0.3)
        self.play(Write(mathematical_proof), run_time=2)
        
        self.wait(4)
        self.clear()

    def kernel_behavior_section(self):
        """Deep dive into kernel behavior - 60 seconds"""
        title = Text("How Batch Size Affects Kernel Behavior", font_size=28, color=ORANGE)
        title.to_edge(UP)
        self.play(Write(title), run_time=2)
        
        # Scenario 1: Large batch
        scenario1 = Text("Large Batch: Data-Parallel Strategy", font_size=22, color=GREEN)
        scenario1.move_to([0, 2.5, 0])
        self.play(Write(scenario1), run_time=1.5)
        
        # Visual for data parallel
        cores1 = VGroup()
        data1 = VGroup()
        for i in range(4):
            core = Rectangle(height=0.6, width=1.2, color=BLUE, fill_opacity=0.3)
            core.move_to([i*1.8 - 2.7, 1.5, 0])
            core_label = Text(f"C{i+1}", font_size=12, color=WHITE)
            core_label.move_to(core.get_center())
            cores1.add(VGroup(core, core_label))
            
            data = Circle(radius=0.25, color=YELLOW, fill_opacity=0.7)
            data.move_to([i*1.8 - 2.7, 0.8, 0])
            data_label = Text(f"R{i+1}", font_size=10, color=BLACK)
            data_label.move_to(data.get_center())
            data1.add(VGroup(data, data_label))
        
        arrows1 = VGroup()
        for i in range(4):
            arrow = Arrow(data1[i].get_top(), cores1[i][0].get_bottom(), color=GREEN, stroke_width=2)
            arrows1.add(arrow)
        
        self.play(Create(cores1), Create(data1), Create(arrows1), run_time=2)
        
        explanation1 = Text("Each core: complete reduction, deterministic order", font_size=14, color=GREEN)
        explanation1.next_to(data1, DOWN, buff=0.3)
        self.play(Write(explanation1), run_time=1.5)
        self.wait(1)
        
        # Transition to scenario 2
        self.play(FadeOut(VGroup(cores1, data1, arrows1, explanation1, scenario1)), run_time=1)
        
        # Scenario 2: Small batch
        scenario2 = Text("Small Batch: Split-Reduction Strategy", font_size=22, color=RED)
        scenario2.move_to([0, 2.5, 0])
        self.play(Write(scenario2), run_time=1.5)
        
        # Visual for split reduction
        cores2 = VGroup()
        for i in range(4):
            core = Rectangle(height=0.6, width=1.2, color=BLUE, fill_opacity=0.3)
            core.move_to([i*1.8 - 2.7, 1.5, 0])
            core_label = Text(f"C{i+1}", font_size=12, color=WHITE)
            core_label.move_to(core.get_center())
            cores2.add(VGroup(core, core_label))
        
        # Only 2 data elements for 4 cores
        data2 = VGroup()
        for i in range(2):
            data = Rectangle(height=0.4, width=2, color=YELLOW, fill_opacity=0.7)
            data.move_to([i*2.5 - 1.25, 0.8, 0])
            data_label = Text(f"E{i+1}", font_size=12, color=BLACK)
            data_label.move_to(data.get_center())
            data2.add(VGroup(data, data_label))
        
        # Split arrows
        arrows2 = VGroup()
        arrow1a = Arrow(data2[0].get_top() + [-0.4, 0, 0], cores2[0][0].get_bottom(), color=RED)
        arrow1b = Arrow(data2[0].get_top() + [0.4, 0, 0], cores2[1][0].get_bottom(), color=RED)
        arrow2a = Arrow(data2[1].get_top() + [-0.4, 0, 0], cores2[2][0].get_bottom(), color=RED)
        arrow2b = Arrow(data2[1].get_top() + [0.4, 0, 0], cores2[3][0].get_bottom(), color=RED)
        arrows2.add(arrow1a, arrow1b, arrow2a, arrow2b)
        
        self.play(Create(cores2), Create(data2), Create(arrows2), run_time=2)
        
        explanation2 = Text("Split reduction: order depends on which cores finish first!", 
                          font_size=14, color=RED, weight=BOLD)
        explanation2.next_to(data2, DOWN, buff=0.3)
        self.play(Write(explanation2), run_time=2)
        self.wait(2)
        self.clear()

    def solution_section(self):
        """Batch-invariant solution architecture with clear examples - 200 seconds (slowed down)"""
        title = Text("Solution: Batch-Invariant Kernels", font_size=32, color=BRIGHT_GREEN)
        title.to_edge(UP, buff=1)
        self.play(Write(title), run_time=3)
        self.wait(1)
        
        # Part 1: The Problem Recap (40s)
        problem_title = Text("Problem Recap: Why Batch Size Matters", font_size=24, color=BRIGHT_RED)
        problem_title.move_to([0, 2.8, 0])
        self.play(Write(problem_title), run_time=3)
        self.wait(1)
        
        # Simple visual problem explanation with better spacing
        problem_box = Rectangle(height=3.5, width=13, color=BRIGHT_RED, fill_opacity=0.15, stroke_width=2)
        problem_box.move_to([0, 0.2, 0])
        
        problem_content = VGroup(
            Text("❌ CURRENT PROBLEM:", font_size=20, color=BRIGHT_RED, weight=BOLD),
            Text(" ", font_size=8),  # Larger spacer
            Text("Batch Size 1:   [1, 2, 3, 4] → Sum = ((1+2)+3)+4 = 10.000", font_size=16, color=SOFT_WHITE),
            Text(" ", font_size=4),  # Spacer
            Text("Batch Size 4:   [1, 2, 3, 4] → Sum = (1+2)+(3+4) = 9.999", font_size=16, color=SOFT_WHITE),
            Text(" ", font_size=8),  # Larger spacer
            Text("Different batch size → Different computation order → Different results!", 
                 font_size=18, color=BRIGHT_YELLOW, weight=BOLD)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        problem_content.move_to(problem_box.get_center())
        
        self.play(Create(problem_box), Write(problem_content), run_time=5)
        self.wait(3)
        self.clear()
        
        # Part 2: The Solution Principle (40s)
        solution_title = Text("Solution Principle: Fixed Computation Order", font_size=28, color=GREEN)
        solution_title.to_edge(UP)
        self.play(Write(solution_title), run_time=2)
        
        principle_text = Text(
            "Core Idea: Make computation order identical\\nregardless of batch size",
            font_size=22,
            color=GREEN,
            weight=BOLD,
            line_spacing=1.3
        )
        principle_text.move_to([0, 2.2, 0])
        self.play(Write(principle_text), run_time=3)
        
        # Before and After comparison
        before_title = Text("BEFORE (Non-Deterministic)", font_size=20, color=RED, weight=BOLD)
        before_title.move_to([-3, 1.2, 0])
        
        after_title = Text("AFTER (Batch-Invariant)", font_size=20, color=GREEN, weight=BOLD)
        after_title.move_to([3, 1.2, 0])
        
        self.play(Write(before_title), Write(after_title), run_time=2)
        
        # Before box
        before_box = Rectangle(height=2.5, width=5.5, color=RED, fill_opacity=0.1)
        before_box.move_to([-3, -0.2, 0])
        
        before_content = VGroup(
            Text("Batch 1: A+B+C+D", font_size=14, color=WHITE),
            Text("Order: ((A+B)+C)+D", font_size=14, color=WHITE),
            Text(" ", font_size=2),
            Text("Batch 4: A+B+C+D", font_size=14, color=WHITE),
            Text("Order: (A+B)+(C+D)", font_size=14, color=WHITE),
            Text(" ", font_size=2),
            Text("Result: DIFFERENT!", font_size=14, color=RED, weight=BOLD)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        before_content.move_to(before_box.get_center())
        
        # After box
        after_box = Rectangle(height=2.5, width=5.5, color=GREEN, fill_opacity=0.1)
        after_box.move_to([3, -0.2, 0])
        
        after_content = VGroup(
            Text("Batch 1: A+B+C+D", font_size=14, color=WHITE),
            Text("Order: ((A+B)+C)+D", font_size=14, color=WHITE),
            Text(" ", font_size=2),
            Text("Batch 4: A+B+C+D", font_size=14, color=WHITE),
            Text("Order: ((A+B)+C)+D", font_size=14, color=WHITE),
            Text(" ", font_size=2),
            Text("Result: IDENTICAL!", font_size=14, color=GREEN, weight=BOLD)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        after_content.move_to(after_box.get_center())
        
        self.play(Create(before_box), Write(before_content), run_time=3)
        self.wait(1)
        self.play(Create(after_box), Write(after_content), run_time=3)
        self.wait(3)
        self.clear()
        
        # Part 3: Three Critical Operations (80s)
        operations_title = Text("Three Critical Operations to Fix", font_size=28, color=BLUE)
        operations_title.to_edge(UP)
        self.play(Write(operations_title), run_time=2)
        
        # Operation 1: RMSNorm
        op1_title = Text("1. RMSNorm (Root Mean Square Normalization)", font_size=20, color=BLUE, weight=BOLD)
        op1_title.move_to([0, 2.5, 0])
        self.play(Write(op1_title), run_time=2)
        
        op1_problem = Text("Problem: Sum depends on how elements are grouped", font_size=16, color=RED)
        op1_problem.next_to(op1_title, DOWN, buff=0.3)
        self.play(Write(op1_problem), run_time=1.5)
        
        # RMSNorm example boxes
        rmsnorm_before = Rectangle(height=1.5, width=5.5, color=RED, fill_opacity=0.1)
        rmsnorm_before.move_to([-3, 0.8, 0])
        
        rmsnorm_before_content = VGroup(
            Text("BEFORE:", font_size=14, color=RED, weight=BOLD),
            Text("Batch 2: (x₁²+x₂²) + (x₃²+x₄²)", font_size=12, color=WHITE),
            Text("Batch 4: ((x₁²+x₂²)+(x₃²+x₄²))", font_size=12, color=WHITE),
            Text("Different results!", font_size=12, color=RED)
        ).arrange(DOWN, buff=0.1)
        rmsnorm_before_content.move_to(rmsnorm_before.get_center())
        
        rmsnorm_after = Rectangle(height=1.5, width=5.5, color=GREEN, fill_opacity=0.1)
        rmsnorm_after.move_to([3, 0.8, 0])
        
        rmsnorm_after_content = VGroup(
            Text("AFTER:", font_size=14, color=GREEN, weight=BOLD),
            Text("Always: x₁² + x₂² + x₃² + x₄²", font_size=12, color=WHITE),
            Text("Fixed order: left-to-right", font_size=12, color=WHITE),
            Text("Same result!", font_size=12, color=GREEN)
        ).arrange(DOWN, buff=0.1)
        rmsnorm_after_content.move_to(rmsnorm_after.get_center())
        
        self.play(Create(rmsnorm_before), Write(rmsnorm_before_content), run_time=2)
        self.play(Create(rmsnorm_after), Write(rmsnorm_after_content), run_time=2)
        self.wait(2)
        self.clear()
        
        # Operation 2: Matrix Multiplication
        op2_title = Text("2. Matrix Multiplication", font_size=24, color=ORANGE, weight=BOLD)
        op2_title.to_edge(UP)
        self.play(Write(op2_title), run_time=2)
        
        op2_explanation = Text("Problem: Split-K strategy creates race conditions", font_size=18, color=RED)
        op2_explanation.move_to([0, 2.5, 0])
        self.play(Write(op2_explanation), run_time=2)
        
        # Matrix multiplication visual
        matrix_before_title = Text("PROBLEMATIC: Split-K Strategy", font_size=16, color=RED, weight=BOLD)
        matrix_before_title.move_to([-3, 1.8, 0])
        
        matrix_after_title = Text("SOLUTION: Fixed Tile Strategy", font_size=16, color=GREEN, weight=BOLD)
        matrix_after_title.move_to([3, 1.8, 0])
        
        self.play(Write(matrix_before_title), Write(matrix_after_title), run_time=2)
        
        # Split-K problem visualization
        splitk_box = Rectangle(height=2.5, width=5.5, color=RED, fill_opacity=0.1)
        splitk_box.move_to([-3, 0.2, 0])
        
        splitk_content = VGroup(
            Text("Small batch:", font_size=14, color=WHITE),
            Text("• Split matrix into K parts", font_size=12, color=WHITE),
            Text("• Each part computed separately", font_size=12, color=WHITE),
            Text("• Final sum order: RANDOM", font_size=12, color=RED, weight=BOLD),
            Text(" ", font_size=4),
            Text("Result varies by timing!", font_size=12, color=RED)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        splitk_content.move_to(splitk_box.get_center())
        
        # Fixed tile solution
        fixed_box = Rectangle(height=2.5, width=5.5, color=GREEN, fill_opacity=0.1)
        fixed_box.move_to([3, 0.2, 0])
        
        fixed_content = VGroup(
            Text("All batches:", font_size=14, color=WHITE),
            Text("• Fixed tile size (64×64)", font_size=12, color=WHITE),
            Text("• Same computation pattern", font_size=12, color=WHITE),
            Text("• Final sum order: FIXED", font_size=12, color=GREEN, weight=BOLD),
            Text(" ", font_size=4),
            Text("Result always identical!", font_size=12, color=GREEN)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        fixed_content.move_to(fixed_box.get_center())
        
        self.play(Create(splitk_box), Write(splitk_content), run_time=3)
        self.play(Create(fixed_box), Write(fixed_content), run_time=3)
        self.wait(2)
        self.clear()
        
        # Operation 3: Attention
        op3_title = Text("3. Attention Mechanism", font_size=24, color=PURPLE, weight=BOLD)
        op3_title.to_edge(UP)
        self.play(Write(op3_title), run_time=2)
        
        attention_explanation = Text("Problem: Split-count vs Split-size strategies", font_size=18, color=RED)
        attention_explanation.move_to([0, 2.5, 0])
        self.play(Write(attention_explanation), run_time=2)
        
        # Attention comparison
        attention_before_title = Text("PROBLEMATIC: Split-Count", font_size=16, color=RED, weight=BOLD)
        attention_before_title.move_to([-3, 1.8, 0])
        
        attention_after_title = Text("SOLUTION: Split-Size", font_size=16, color=GREEN, weight=BOLD)
        attention_after_title.move_to([3, 1.8, 0])
        
        self.play(Write(attention_before_title), Write(attention_after_title), run_time=2)
        
        # Split-count problem
        splitcount_box = Rectangle(height=2.5, width=5.5, color=RED, fill_opacity=0.1)
        splitcount_box.move_to([-3, 0.2, 0])
        
        splitcount_content = VGroup(
            Text("Batch 1: 4 splits", font_size=14, color=WHITE),
            Text("Batch 8: 32 splits", font_size=14, color=WHITE),
            Text(" ", font_size=4),
            Text("Different split counts →", font_size=12, color=WHITE),
            Text("Different reduction trees →", font_size=12, color=WHITE),
            Text("Different results!", font_size=12, color=RED, weight=BOLD)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        splitcount_content.move_to(splitcount_box.get_center())
        
        # Split-size solution
        splitsize_box = Rectangle(height=2.5, width=5.5, color=GREEN, fill_opacity=0.1)
        splitsize_box.move_to([3, 0.2, 0])
        
        splitsize_content = VGroup(
            Text("All batches: 128 tokens/split", font_size=14, color=WHITE),
            Text("Fixed split size regardless", font_size=14, color=WHITE),
            Text(" ", font_size=4),
            Text("Same split size →", font_size=12, color=WHITE),
            Text("Same reduction pattern →", font_size=12, color=WHITE),
            Text("Identical results!", font_size=12, color=GREEN, weight=BOLD)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        splitsize_content.move_to(splitsize_box.get_center())
        
        self.play(Create(splitcount_box), Write(splitcount_content), run_time=3)
        self.play(Create(splitsize_box), Write(splitsize_content), run_time=3)
        self.wait(3)
        self.clear()
        
        # Part 4: Performance Trade-off and Implementation (20s)
        final_title = Text("Implementation & Performance", font_size=28, color=BLUE)
        final_title.to_edge(UP)
        self.play(Write(final_title), run_time=2)
        
        # Performance trade-off
        tradeoff_box = Rectangle(height=2.5, width=11, color=YELLOW, fill_opacity=0.1)
        tradeoff_box.move_to([0, 1, 0])
        
        tradeoff_content = VGroup(
            Text("📊 PERFORMANCE TRADE-OFF:", font_size=20, color=YELLOW, weight=BOLD),
            Text(" ", font_size=4),
            Text("✅ Benefit: Perfect determinism - 100% reproducible results", font_size=16, color=GREEN),
            Text("⚠️  Cost: ~20% slower execution (due to fixed strategies)", font_size=16, color=ORANGE),
            Text("🎯 Worth it: Scientific reproducibility > raw speed", font_size=16, color=BLUE)
        ).arrange(DOWN, buff=0.3)
        tradeoff_content.move_to(tradeoff_box.get_center())
        
        self.play(Create(tradeoff_box), Write(tradeoff_content), run_time=4)
        
        # Implementation note
        impl_note = Text(
            "🔗 Available at: github.com/thinking-machines-lab/batch-invariant-ops",
            font_size=16,
            color=GRAY
        )
        impl_note.move_to([0, -1.8, 0])
        self.play(Write(impl_note), run_time=2)
        
        self.wait(4)
        self.clear()

    def results_section(self):
        """Experimental results - 45 seconds"""
        title = Text("Experimental Validation", font_size=32, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title), run_time=2)
        
        # Before/After comparison
        before_title = Text("BEFORE (Standard vLLM)", font_size=20, color=RED, weight=BOLD)
        before_title.move_to([-3, 2, 0])
        self.play(Write(before_title), run_time=1)
        
        after_title = Text("AFTER (Batch-Invariant)", font_size=20, color=GREEN, weight=BOLD)
        after_title.move_to([3, 2, 0])
        self.play(Write(after_title), run_time=1)
        
        # Results visualization
        before_results = VGroup(
            Text("🎯 1000 requests", font_size=16, color=WHITE),
            Text("📊 80 different outputs", font_size=16, color=RED, weight=BOLD),
            Text("🔀 Inconsistent results", font_size=14, color=ORANGE),
            Text("⚡ 26 req/sec", font_size=14, color=WHITE)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        before_results.move_to([-3, 0, 0])
        
        after_results = VGroup(
            Text("🎯 1000 requests", font_size=16, color=WHITE),
            Text("📊 1 identical output", font_size=16, color=GREEN, weight=BOLD),
            Text("✅ Perfect determinism", font_size=14, color=GREEN),
            Text("⚡ 42 req/sec", font_size=14, color=YELLOW)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        after_results.move_to([3, 0, 0])
        
        self.play(Write(before_results), run_time=2)
        self.play(Write(after_results), run_time=2)
        
        # Key achievement
        achievement = Text(
            "✨ Achievement: Bitwise identical results across all requests!",
            font_size=20,
            color=GREEN,
            weight=BOLD
        )
        achievement.move_to([0, -2.5, 0])
        self.play(Write(achievement), run_time=2)
        
        self.wait(3)
        self.clear()

    def impact_section(self):
        """Real-world impact - 30 seconds"""
        title = Text("Real-World Impact", font_size=32, color=PURPLE)
        title.to_edge(UP)
        self.play(Write(title), run_time=2)
        
        impacts = VGroup(
            Text("🔬 Scientific Reproducibility", font_size=24, color=BLUE, weight=BOLD),
            Text("🤖 True On-Policy RL Training", font_size=24, color=GREEN, weight=BOLD),
            Text("📊 Consistent Model Evaluation", font_size=24, color=ORANGE, weight=BOLD),
            Text("🎯 Reliable AI Research", font_size=24, color=PURPLE, weight=BOLD)
        ).arrange(DOWN, buff=0.8)
        impacts.move_to([0, 0, 0])
        
        for impact in impacts:
            self.play(Write(impact), run_time=1.5)
            self.wait(0.5)
        
        self.wait(2)
        self.clear()

    def conclusion_section(self):
        """Final conclusion - 30 seconds"""
        title = Text("Conclusion", font_size=36, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title), run_time=2)
        
        conclusions = VGroup(
            Text("✅ Non-determinism is NOT inevitable", font_size=22, color=GREEN, weight=BOLD),
            Text("🔍 Root cause: Batch size affects reduction order", font_size=18, color=WHITE),
            Text("💡 Solution: Batch-invariant kernel design", font_size=18, color=WHITE),
            Text("⚡ Cost: Only ~20% performance penalty", font_size=18, color=YELLOW),
            Text("🚀 Benefit: Perfect reproducibility", font_size=18, color=GREEN)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        conclusions.move_to([0, 0.5, 0])
        
        for conclusion in conclusions:
            self.play(Write(conclusion), run_time=1.5)
            self.wait(0.3)
        
        # Final message
        final_message = Text(
            "The future of AI demands reproducible results!",
            font_size=24,
            color=YELLOW,
            weight=BOLD
        )
        final_message.move_to([0, -2.5, 0])
        self.play(Write(final_message), run_time=2)
        
        self.wait(3)
        
        # Credits
        credits = Text(
            "Research by Horace He & Thinking Machines Lab\\nAnimation created for educational purposes",
            font_size=14,
            color=GRAY,
            line_spacing=1.3
        )
        credits.to_edge(DOWN)
        self.play(FadeIn(credits), run_time=2)
        
        self.wait(3)
        
        # Final fade
        self.play(FadeOut(Group(*self.mobjects)), run_time=3)

# Total estimated time: ~900 seconds (15 minutes)
# Breakdown (slowed down 0.75x speed for better readability):
# 1. Title: 80s (was 60s)
# 2. Problem: 60s (was 45s)
# 3. Floating Point: 120s (was 90s)
# 4. Myth Busting: 60s (was 45s)
# 5. Batch Size: 160s (enhanced + slowed)
# 6. Kernel Behavior: 80s (was 60s)
# 7. Solution: 200s (enhanced + slowed for clarity)
# 8. Results: 60s (was 45s)
# 9. Impact: 40s (was 30s)
# 10. Conclusion: 40s (was 30s)