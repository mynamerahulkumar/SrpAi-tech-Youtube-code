from manim import *
import numpy as np

# Configuration for better video quality
config.frame_rate = 30
config.pixel_height = 1080
config.pixel_width = 1920

class ComprehensiveLLMPresentation(Scene):
    """
    Complete 6-8 minute presentation covering all concepts from the blog post
    """
    def construct(self):
        # Scene 1: Title and Introduction (60 seconds)
        self.title_section()
        
        # Scene 2: Problem Definition (45 seconds)
        self.problem_section()
        
        # Scene 3: Floating Point Foundation (90 seconds)
        self.floating_point_section()
        
        # Scene 4: Debunking Myths (45 seconds)
        self.myth_busting_section()
        
        # Scene 5: The Real Culprit (75 seconds)
        self.batch_size_section()
        
        # Scene 6: Kernel Behavior Deep Dive (60 seconds)
        self.kernel_behavior_section()
        
        # Scene 7: Solution Architecture (75 seconds)
        self.solution_section()
        
        # Scene 8: Experimental Results (45 seconds)
        self.results_section()
        
        # Scene 9: Real-World Impact (30 seconds)
        self.impact_section()
        
        # Scene 10: Conclusion (30 seconds)
        self.conclusion_section()

    def title_section(self):
        """Title and introduction - 60 seconds"""
        # Animated background
        particles = VGroup()
        for i in range(15):
            particle = Dot(radius=0.02, color=interpolate_color(BLUE, PURPLE, np.random.random()))
            particle.move_to([np.random.uniform(-7, 7), np.random.uniform(-4, 4), 0])
            particles.add(particle)
        
        self.add(particles)
        
        # Main title
        title = Text(
            "Defeating Nondeterminism\\nin LLM Inference", 
            font_size=52, 
            color=BLUE,
            weight=BOLD,
            line_spacing=1.2
        )
        
        subtitle = Text(
            "Understanding Why AI Models\\nProduce Inconsistent Results", 
            font_size=24, 
            color=GRAY,
            line_spacing=1.3
        )
        subtitle.next_to(title, DOWN, buff=0.8)
        
        author = Text(
            "Based on research by Horace He and Thinking Machines Lab",
            font_size=16,
            color=GRAY
        )
        author.to_edge(DOWN, buff=1)
        
        # Animations
        self.play(
            Write(title, run_time=3),
            particles.animate.set_opacity(0.2),
            run_time=3
        )
        self.play(FadeIn(subtitle, shift=UP), run_time=2)
        self.play(FadeIn(author), run_time=1.5)
        self.wait(2)
        
        # Key question
        question = Text(
            "Why do LLMs give different answers\\nto the same question?",
            font_size=32,
            color=YELLOW,
            weight=BOLD,
            line_spacing=1.2
        )
        question.move_to([0, 0, 0])
        
        self.play(
            Transform(title, question),
            FadeOut(subtitle),
            FadeOut(author),
            FadeOut(particles),
            run_time=3
        )
        self.wait(3)
        self.clear()

    def problem_section(self):
        """Problem definition with real examples - 45 seconds"""
        title = Text("The Problem: Inconsistent Results", font_size=36, color=RED)
        title.to_edge(UP)
        self.play(Write(title), run_time=2)
        
        # Real example from the blog
        example_title = Text("Real Example: Richard Feynman Question", font_size=24, color=BLUE)
        example_title.next_to(title, DOWN, buff=1)
        self.play(Write(example_title), run_time=1.5)
        
        # Statistics from the blog
        stats = VGroup(
            Text("🔬 Experiment: 1000 identical requests", font_size=20, color=WHITE),
            Text("🌡️ Temperature: 0 (deterministic mode)", font_size=20, color=WHITE),
            Text("📊 Result: 80 different outputs!", font_size=20, color=RED, weight=BOLD),
            Text("🎯 First divergence: Token 103", font_size=18, color=ORANGE),
            Text("   • 992 outputs: 'Queens, New York'", font_size=16, color=WHITE),
            Text("   • 8 outputs: 'New York City'", font_size=16, color=WHITE)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        stats.next_to(example_title, DOWN, buff=1)
        
        for stat in stats:
            self.play(Write(stat), run_time=1)
            self.wait(0.5)
        
        # Impact statement
        impact = Text(
            "This breaks scientific reproducibility!",
            font_size=28,
            color=RED,
            weight=BOLD
        )
        impact.to_edge(DOWN, buff=1)
        self.play(Write(impact), run_time=2)
        self.wait(3)
        self.clear()

    def floating_point_section(self):
        """Detailed floating point explanation - 90 seconds"""
        title = Text("Foundation: Floating-Point Non-Associativity", font_size=32, color=YELLOW)
        title.to_edge(UP)
        self.play(Write(title), run_time=2)
        
        # Mathematical principle
        principle = Text("In mathematics: (a + b) + c = a + (b + c)", font_size=24, color=GREEN)
        principle.move_to([0, 2, 0])
        self.play(Write(principle), run_time=2)
        
        broken = Text("In computers: (a + b) + c ≠ a + (b + c)", font_size=24, color=RED)
        broken.next_to(principle, DOWN, buff=0.8)
        self.play(Write(broken), run_time=2)
        self.wait(1)
        
        # Concrete example
        example_title = Text("Concrete Example:", font_size=20, color=BLUE)
        example_title.next_to(broken, DOWN, buff=1)
        self.play(Write(example_title), run_time=1)
        
        # Two calculations side by side
        calc1_box = Rectangle(height=1.2, width=5.5, color=GREEN, fill_opacity=0.1)
        calc1_box.move_to([-3, -0.5, 0])
        calc1_text = VGroup(
            Text("(0.1 + 1e20) - 1e20", font_size=16, color=GREEN),
            Text("= 0.0", font_size=16, color=GREEN, weight=BOLD)
        ).arrange(DOWN, buff=0.2)
        calc1_text.move_to(calc1_box.get_center())
        
        calc2_box = Rectangle(height=1.2, width=5.5, color=ORANGE, fill_opacity=0.1)
        calc2_box.move_to([3, -0.5, 0])
        calc2_text = VGroup(
            Text("0.1 + (1e20 - 1e20)", font_size=16, color=ORANGE),
            Text("= 0.1", font_size=16, color=ORANGE, weight=BOLD)
        ).arrange(DOWN, buff=0.2)
        calc2_text.move_to(calc2_box.get_center())
        
        self.play(Create(calc1_box), Write(calc1_text), run_time=2)
        self.wait(1)
        self.play(Create(calc2_box), Write(calc2_text), run_time=2)
        self.wait(1)
        
        # Why this happens
        why_title = Text("Why This Happens:", font_size=20, color=PURPLE)
        why_title.move_to([0, -2, 0])
        self.play(Write(why_title), run_time=1)
        
        explanation = VGroup(
            Text("• Floating-point format: mantissa × 10^exponent", font_size=16, color=WHITE),
            Text("• Limited precision (e.g., 3 significant digits)", font_size=16, color=WHITE),
            Text("• Adding different scales causes rounding", font_size=16, color=WHITE),
            Text("• Different order = different rounding = different results", font_size=16, color=YELLOW, weight=BOLD)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        explanation.next_to(why_title, DOWN, buff=0.5)
        
        for exp in explanation:
            self.play(Write(exp), run_time=1.5)
            self.wait(0.5)
        
        self.wait(3)
        self.clear()

    def myth_busting_section(self):
        """Debunking the concurrency myth - 45 seconds"""
        title = Text("Myth Busting: The Concurrency Fallacy", font_size=32, color=PURPLE)
        title.to_edge(UP)
        self.play(Write(title), run_time=2)
        
        # Common misconception
        myth = Text(
            "❌ MYTH: 'GPU concurrency + floating-point = nondeterminism'",
            font_size=20,
            color=RED
        )
        myth.move_to([0, 1.5, 0])
        self.play(Write(myth), run_time=2)
        
        # Reality check
        reality = Text("✅ REALITY CHECK:", font_size=24, color=GREEN, weight=BOLD)
        reality.next_to(myth, DOWN, buff=1)
        self.play(Write(reality), run_time=1)
        
        # Code example
        code_bg = Rectangle(height=2.5, width=11, color=BLACK, fill_opacity=0.8)
        code_bg.next_to(reality, DOWN, buff=0.5)
        
        code = VGroup(
            Text("A = torch.randn(2048, 2048, device='cuda')", font_size=14, color=GREEN),
            Text("B = torch.randn(2048, 2048, device='cuda')", font_size=14, color=GREEN),
            Text("for _ in range(1000):", font_size=14, color=WHITE),
            Text("    result = torch.mm(A, B)", font_size=14, color=YELLOW),
            Text("    assert (result - reference).abs().max() == 0", font_size=14, color=YELLOW),
            Text("# ✅ This passes! Same GPU, same result every time!", font_size=12, color=BLUE)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        code.move_to(code_bg.get_center())
        
        self.play(FadeIn(code_bg), run_time=1)
        for line in code:
            self.play(Write(line), run_time=0.8)
        
        # The real culprit
        real_culprit = Text(
            "The REAL culprit: Batch Size Dependency!",
            font_size=28,
            color=YELLOW,
            weight=BOLD
        )
        real_culprit.next_to(code_bg, DOWN, buff=1)
        self.play(Write(real_culprit), run_time=2)
        self.wait(3)
        self.clear()

    def batch_size_section(self):
        """The real culprit: batch size dependency - 75 seconds"""
        title = Text("The Real Culprit: Batch Size Dependency", font_size=32, color=RED)
        title.to_edge(UP)
        self.play(Write(title), run_time=2)
        
        # Server visualization
        server = RoundedRectangle(height=2, width=3.5, color=BLUE, fill_opacity=0.3)
        server_label = Text("LLM Server", font_size=18, color=WHITE, weight=BOLD)
        server_label.move_to(server.get_center())
        server_group = VGroup(server, server_label)
        server_group.move_to([-3.5, 0, 0])
        
        self.play(Create(server_group), run_time=2)
        
        # Multiple users
        users = VGroup()
        colors = [GREEN, ORANGE, YELLOW, PURPLE, PINK]
        for i in range(5):
            user = Circle(radius=0.3, color=colors[i], fill_opacity=0.6)
            user_label = Text(f"U{i+1}", font_size=12, color=WHITE)
            user_label.move_to(user.get_center())
            user_group = VGroup(user, user_label)
            user_group.move_to([2 + (i%3)*1.5, 2.5 - (i//3)*1.5, 0])
            users.add(user_group)
        
        self.play(Create(users), run_time=2)
        
        # Show requests arriving at different times
        batch_text = Text("Requests arrive randomly:", font_size=20, color=WHITE)
        batch_text.move_to([0, -1.5, 0])
        self.play(Write(batch_text), run_time=1)
        
        # Dynamic batch size visualization
        batch_sizes = ["Batch: 1", "Batch: 3", "Batch: 2", "Batch: 5", "Batch: 4"]
        batch_display = Text(batch_sizes[0], font_size=24, color=YELLOW, weight=BOLD)
        batch_display.next_to(batch_text, DOWN, buff=0.5)
        
        self.play(Write(batch_display), run_time=1)
        
        for i in range(1, 5):
            new_batch = Text(batch_sizes[i], font_size=24, color=YELLOW, weight=BOLD)
            new_batch.move_to(batch_display.get_center())
            self.play(Transform(batch_display, new_batch), run_time=0.8)
            self.wait(0.3)
        
        # Key insight
        insight_box = Rectangle(height=2, width=12, color=RED, fill_opacity=0.1)
        insight_box.move_to([0, -3, 0])
        
        insight = VGroup(
            Text("🔑 KEY INSIGHT:", font_size=20, color=RED, weight=BOLD),
            Text("Same input + Different batch size = Different computation", font_size=18, color=WHITE),
            Text("Different batch → Different kernel strategy → Different results", font_size=16, color=YELLOW)
        ).arrange(DOWN, buff=0.3)
        insight.move_to(insight_box.get_center())
        
        self.play(Create(insight_box), Write(insight), run_time=3)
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
        """Batch-invariant solution architecture - 75 seconds"""
        title = Text("Solution: Batch-Invariant Kernels", font_size=32, color=GREEN)
        title.to_edge(UP)
        self.play(Write(title), run_time=2)
        
        # Core principle
        principle = Text(
            "Core Principle: Reduction order must be identical\\nregardless of batch size",
            font_size=20,
            color=GREEN,
            weight=BOLD,
            line_spacing=1.2
        )
        principle.move_to([0, 2.5, 0])
        self.play(Write(principle), run_time=3)
        
        # Three operations to fix
        operations_title = Text("Three Critical Operations:", font_size=22, color=WHITE)
        operations_title.next_to(principle, DOWN, buff=1)
        self.play(Write(operations_title), run_time=1.5)
        
        # Operation 1: RMSNorm
        op1_icon = Circle(radius=0.4, color=BLUE, fill_opacity=0.7)
        op1_label = Text("1", font_size=20, color=WHITE, weight=BOLD)
        op1_label.move_to(op1_icon.get_center())
        op1_group = VGroup(op1_icon, op1_label)
        op1_group.move_to([-4, 0, 0])
        
        op1_text = VGroup(
            Text("RMSNorm", font_size=18, color=BLUE, weight=BOLD),
            Text("Data-parallel strategy", font_size=14, color=WHITE),
            Text("Fixed reduction order", font_size=14, color=WHITE)
        ).arrange(DOWN, buff=0.1)
        op1_text.next_to(op1_group, RIGHT, buff=0.5)
        
        self.play(Create(op1_group), Write(op1_text), run_time=2)
        
        # Operation 2: MatMul
        op2_icon = Circle(radius=0.4, color=ORANGE, fill_opacity=0.7)
        op2_label = Text("2", font_size=20, color=WHITE, weight=BOLD)
        op2_label.move_to(op2_icon.get_center())
        op2_group = VGroup(op2_icon, op2_label)
        op2_group.move_to([0, 0, 0])
        
        op2_text = VGroup(
            Text("Matrix Multiplication", font_size=18, color=ORANGE, weight=BOLD),
            Text("Fixed tile sizes", font_size=14, color=WHITE),
            Text("Avoid split-K strategy", font_size=14, color=WHITE)
        ).arrange(DOWN, buff=0.1)
        op2_text.next_to(op2_group, RIGHT, buff=0.5)
        
        self.play(Create(op2_group), Write(op2_text), run_time=2)
        
        # Operation 3: Attention
        op3_icon = Circle(radius=0.4, color=PURPLE, fill_opacity=0.7)
        op3_label = Text("3", font_size=20, color=WHITE, weight=BOLD)
        op3_label.move_to(op3_icon.get_center())
        op3_group = VGroup(op3_icon, op3_label)
        op3_group.move_to([4, 0, 0])
        
        op3_text = VGroup(
            Text("Attention", font_size=18, color=PURPLE, weight=BOLD),
            Text("Fixed split-size", font_size=14, color=WHITE),
            Text("Not split-count", font_size=14, color=WHITE)
        ).arrange(DOWN, buff=0.1)
        op3_text.next_to(op3_group, RIGHT, buff=0.5)
        
        self.play(Create(op3_group), Write(op3_text), run_time=2)
        
        # Performance trade-off
        tradeoff = Text(
            "Performance: ~20% slower, but achieves perfect determinism",
            font_size=18,
            color=YELLOW
        )
        tradeoff.move_to([0, -2.5, 0])
        self.play(Write(tradeoff), run_time=2)
        
        # Implementation note
        impl_note = Text(
            "Available at: thinking-machines-lab/batch-invariant-ops",
            font_size=14,
            color=GRAY
        )
        impl_note.next_to(tradeoff, DOWN, buff=0.5)
        self.play(Write(impl_note), run_time=1.5)
        
        self.wait(3)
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

# Total estimated time: ~555 seconds (9.25 minutes)
# Breakdown:
# 1. Title: 60s
# 2. Problem: 45s  
# 3. Floating Point: 90s
# 4. Myth Busting: 45s
# 5. Batch Size: 75s
# 6. Kernel Behavior: 60s
# 7. Solution: 75s
# 8. Results: 45s
# 9. Impact: 30s
# 10. Conclusion: 30s