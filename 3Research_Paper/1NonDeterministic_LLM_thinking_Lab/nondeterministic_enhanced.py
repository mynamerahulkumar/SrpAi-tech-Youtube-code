from manim import *
import numpy as np

# Configuration for better video quality
config.frame_rate = 30
config.pixel_height = 1080
config.pixel_width = 1920

class TitleScene(Scene):
    def construct(self):
        # Animated background particles
        particles = VGroup()
        for i in range(20):
            particle = Dot(radius=0.02, color=interpolate_color(BLUE, PURPLE, np.random.random()))
            particle.move_to([
                np.random.uniform(-7, 7),
                np.random.uniform(-4, 4),
                0
            ])
            particles.add(particle)
        
        # Animate particles floating
        self.add(particles)
        particles_anim = AnimationGroup(*[
            particles[i].animate.shift([
                np.random.uniform(-2, 2),
                np.random.uniform(-2, 2),
                0
            ]).set_opacity(0.3)
            for i in range(len(particles))
        ])
        self.play(particles_anim, run_time=8, rate_func=linear)
        
        # Main title with better typography
        title = Text(
            "Defeating Nondeterminism\nin LLM Inference", 
            font_size=56, 
            color=BLUE,
            weight=BOLD,
            line_spacing=1.2
        )
        title.set_stroke(width=2, color=WHITE, opacity=0.3)
        
        # Subtitle
        subtitle = Text(
            "Understanding Why Large Language Models\nProduce Inconsistent Results", 
            font_size=24, 
            color=GRAY,
            line_spacing=1.3
        )
        subtitle.next_to(title, DOWN, buff=0.8)
        
        # Author attribution
        author = Text(
            "Based on research by Horace He and Thinking Machines Lab",
            font_size=16,
            color=GRAY
        )
        author.to_edge(DOWN, buff=1)
        
        # Animated entrance
        self.play(
            Write(title, run_time=2.5),
            particles.animate.set_opacity(0.1)
        )
        self.play(FadeIn(subtitle, shift=UP), run_time=1.5)
        self.play(FadeIn(author), run_time=1)
        self.wait(2)
        
        # Transition with scale effect
        self.play(
            title.animate.scale(0.8).to_edge(UP),
            FadeOut(subtitle),
            FadeOut(author),
            FadeOut(particles),
            run_time=2
        )
        self.wait(1)

class ProblemIntroduction(Scene):
    def construct(self):
        title = Text("The Problem: Inconsistent Results", font_size=36, color=RED)
        title.to_edge(UP)
        self.play(Write(title))
        
        # ChatGPT examples
        chatgpt_icon = Circle(radius=0.5, color=GREEN, fill_opacity=0.8)
        chatgpt_label = Text("LLM", font_size=16, color=WHITE, weight=BOLD)
        chatgpt_label.move_to(chatgpt_icon.get_center())
        chatgpt = VGroup(chatgpt_icon, chatgpt_label)
        chatgpt.to_edge(LEFT, buff=2)
        
        self.play(Create(chatgpt))
        
        # Question
        question = Text(
            '"Tell me about Richard Feynman"',
            font_size=20,
            color=BLUE
        )
        question.next_to(chatgpt, RIGHT, buff=1)
        
        self.play(Write(question))
        
        # Multiple different responses
        responses = VGroup(
            Text("Response 1: 'Feynman was born on May 11, 1918, in Queens, New York...'", 
                 font_size=14, color=GREEN),
            Text("Response 2: 'Feynman was born on May 11, 1918, in New York City...'", 
                 font_size=14, color=ORANGE),
            Text("Response 3: 'Richard Feynman was born in Queens, NY in 1918...'", 
                 font_size=14, color=YELLOW),
            Text("...(80 different variations from 1000 requests!)", 
                 font_size=12, color=RED)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        responses.next_to(question, DOWN, buff=1)
        
        for i, response in enumerate(responses):
            self.play(Write(response), run_time=1.2)
            if i < 3:
                self.wait(0.5)
        
        self.wait(1)
        
        # The mystery
        mystery = Text(
            "Even with temperature=0 (deterministic sampling)!",
            font_size=24,
            color=RED,
            weight=BOLD
        )
        mystery.next_to(responses, DOWN, buff=1)
        self.play(Write(mystery))
        
        self.wait(2)
        self.play(FadeOut(chatgpt), FadeOut(question), FadeOut(responses), FadeOut(mystery))

class FloatingPointNonAssociativity(Scene):
    def construct(self):
        # Section title with animation
        title = Text("The Foundation: Floating-Point Non-Associativity", font_size=32, color=YELLOW)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Mathematical law that's broken
        normal_math = Text("In normal mathematics:", font_size=24, color=WHITE)
        normal_math.move_to([0, 2, 0])
        self.play(Write(normal_math))
        
        eq_normal = MathTex(r"(a + b) + c = a + (b + c)", font_size=40, color=GREEN)
        eq_normal.next_to(normal_math, DOWN, buff=0.5)
        self.play(Write(eq_normal))
        
        # But in computer arithmetic
        computer_math = Text("But with floating-point numbers:", font_size=24, color=RED)
        computer_math.next_to(eq_normal, DOWN, buff=1)
        self.play(Write(computer_math))
        
        eq_computer = MathTex(r"(a + b) + c \\neq a + (b + c)", font_size=40, color=RED)
        eq_computer.next_to(computer_math, DOWN, buff=0.5)
        self.play(Write(eq_computer))
        
        self.wait(1.5)
        
        # Practical example with step-by-step visualization
        example_title = Text("Concrete Example:", font_size=24, color=BLUE)
        example_title.next_to(eq_computer, DOWN, buff=1)
        self.play(Write(example_title))
        
        # Create boxes for each calculation
        calc1_box = Rectangle(height=1, width=6, color=GREEN, fill_opacity=0.1)
        calc1_box.move_to([-2, -1.5, 0])
        calc1_label = Text("(0.1 + 1e20) - 1e20", font_size=18, color=GREEN)
        calc1_label.move_to(calc1_box.get_center() + [0, 0.2, 0])
        calc1_result = Text("= 0.0", font_size=18, color=GREEN, weight=BOLD)
        calc1_result.move_to(calc1_box.get_center() + [0, -0.2, 0])
        
        calc2_box = Rectangle(height=1, width=6, color=ORANGE, fill_opacity=0.1)
        calc2_box.move_to([2, -1.5, 0])
        calc2_label = Text("0.1 + (1e20 - 1e20)", font_size=18, color=ORANGE)
        calc2_label.move_to(calc2_box.get_center() + [0, 0.2, 0])
        calc2_result = Text("= 0.1", font_size=18, color=ORANGE, weight=BOLD)
        calc2_result.move_to(calc2_box.get_center() + [0, -0.2, 0])
        
        self.play(Create(calc1_box), Write(calc1_label))
        self.play(Write(calc1_result))
        self.wait(0.5)
        
        self.play(Create(calc2_box), Write(calc2_label))
        self.play(Write(calc2_result))
        self.wait(1)
        
        # Highlight the problem
        problem_arrow = DoubleArrow(calc1_box.get_right(), calc2_box.get_left(), color=RED)
        problem_text = Text("Different Results!", font_size=20, color=RED, weight=BOLD)
        problem_text.next_to(problem_arrow, DOWN)
        
        self.play(Create(problem_arrow))
        self.play(Write(problem_text))
        self.wait(2)
        
        self.clear()

class FloatingPointPrecision(Scene):
    def construct(self):
        title = Text("Why This Happens: Limited Precision", font_size=32, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Floating point format explanation
        format_text = Text("Floating-Point Format:", font_size=24, color=WHITE)
        format_text.move_to([0, 2.5, 0])
        self.play(Write(format_text))
        
        format_eq = MathTex(r"\\text{mantissa} \\times 10^{\\text{exponent}}", font_size=36, color=YELLOW)
        format_eq.next_to(format_text, DOWN, buff=0.5)
        self.play(Write(format_eq))
        
        # Examples with visual representation
        examples_title = Text("Examples (using 3-digit mantissa):", font_size=20, color=WHITE)
        examples_title.next_to(format_eq, DOWN, buff=1)
        self.play(Write(examples_title))
        
        # Visual examples
        ex1 = VGroup(
            MathTex(r"3450 = 3.45 \\times 10^3", color=GREEN),
            MathTex(r"0.486 = 4.86 \\times 10^{-1}", color=GREEN)
        ).arrange(DOWN, buff=0.5)
        ex1.next_to(examples_title, DOWN, buff=0.5)
        
        for example in ex1:
            self.play(Write(example))
            self.wait(0.5)
        
        # The precision loss problem
        problem_title = Text("The Problem: Adding Different Scales", font_size=20, color=RED)
        problem_title.next_to(ex1, DOWN, buff=1)
        self.play(Write(problem_title))
        
        # Step-by-step addition visualization
        addition_demo = VGroup()
        
        # Step 1: Original numbers
        step1 = VGroup(
            Text("Step 1: Original numbers", font_size=16, color=WHITE),
            MathTex(r"1230 = 1.23 \\times 10^3", color=BLUE),
            MathTex(r"23.4 = 2.34 \\times 10^1", color=BLUE)
        ).arrange(DOWN, buff=0.2)
        step1.move_to([-3, -1.5, 0])
        
        # Step 2: Align exponents
        step2 = VGroup(
            Text("Step 2: Align exponents", font_size=16, color=WHITE),
            MathTex(r"1.23 \\times 10^3", color=BLUE),
            MathTex(r"0.234 \\times 10^3", color=BLUE)
        ).arrange(DOWN, buff=0.2)
        step2.move_to([0, -1.5, 0])
        
        # Step 3: Add and lose precision
        step3 = VGroup(
            Text("Step 3: Add (lose precision!)", font_size=16, color=RED),
            MathTex(r"1.464 \\times 10^3", color=ORANGE),
            MathTex(r"\\rightarrow 1.46 \\times 10^3", color=RED),
            Text("(rounded to 3 digits)", font_size=12, color=RED)
        ).arrange(DOWN, buff=0.2)
        step3.move_to([3, -1.5, 0])
        
        for step in [step1, step2, step3]:
            self.play(Write(step))
            self.wait(1)
        
        # Key insight
        insight = Text(
            "Different addition orders → Different rounding → Different results",
            font_size=20,
            color=YELLOW,
            weight=BOLD
        )
        insight.to_edge(DOWN, buff=1)
        self.play(Write(insight))
        
        self.wait(3)
        self.clear()

class ConcurrencyMythScene(Scene):
    def construct(self):
        title = Text("Debunking the Concurrency Myth", font_size=32, color=PURPLE)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Common misconception
        myth_title = Text("Common Belief:", font_size=24, color=RED)
        myth_title.move_to([0, 2, 0])
        self.play(Write(myth_title))
        
        myth_text = Text(
            '"GPU concurrency + floating-point = nondeterminism"',
            font_size=20,
            color=RED
        )
        myth_text.next_to(myth_title, DOWN, buff=0.5)
        self.play(Write(myth_text))
        
        # Reality check
        reality_title = Text("Reality Check:", font_size=24, color=GREEN)
        reality_title.next_to(myth_text, DOWN, buff=1)
        self.play(Write(reality_title))
        
        # Code demonstration
        code_bg = Rectangle(height=2, width=10, color=BLACK, fill_opacity=0.8)
        code_bg.next_to(reality_title, DOWN, buff=0.5)
        
        code_text = VGroup(
            Text("A = torch.randn(2048, 2048, device='cuda')", font_size=14, color=GREEN),
            Text("B = torch.randn(2048, 2048, device='cuda')", font_size=14, color=GREEN),
            Text("for _ in range(1000):", font_size=14, color=WHITE),
            Text("    assert (torch.mm(A, B) - ref).abs().max() == 0", font_size=14, color=YELLOW),
            Text("# This PASSES! Same GPU, same concurrency, deterministic!", font_size=12, color=BLUE)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        code_text.move_to(code_bg.get_center())
        
        self.play(FadeIn(code_bg))
        for line in code_text:
            self.play(Write(line), run_time=0.8)
        
        self.wait(1)
        
        # The real culprit
        real_culprit = Text("The Real Culprit: BATCH SIZE DEPENDENCY", 
                           font_size=28, color=YELLOW, weight=BOLD)
        real_culprit.next_to(code_bg, DOWN, buff=1)
        self.play(Write(real_culprit))
        
        self.wait(2)
        self.clear()

class BatchSizeNondeterminism(Scene):
    def construct(self):
        title = Text("The Real Problem: Batch Size Dependency", font_size=32, color=RED)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Server visualization
        server_rect = RoundedRectangle(height=2.5, width=4, color=BLUE, fill_opacity=0.3)
        server_label = Text("LLM Inference\\nServer", font_size=20, color=WHITE, line_spacing=1.2)
        server_label.move_to(server_rect.get_center())
        server = VGroup(server_rect, server_label)
        server.move_to([-3, 0, 0])
        
        self.play(Create(server))
        
        # Multiple users sending requests
        users = VGroup()
        user_colors = [GREEN, ORANGE, YELLOW, PURPLE]
        for i in range(4):
            user_circle = Circle(radius=0.4, color=user_colors[i], fill_opacity=0.6)
            user_label = Text(f"User\\n{i+1}", font_size=12, color=WHITE)
            user_label.move_to(user_circle.get_center())
            user = VGroup(user_circle, user_label)
            user.move_to([3, 2.5 - i*1.5, 0])
            users.add(user)
        
        self.play(Create(users))
        
        # Animated request arrows
        arrows = VGroup()
        for i, user in enumerate(users):
            arrow = Arrow(
                start=user.get_left(),
                end=server.get_right() + [0, 0.8 - i*0.4, 0],
                color=user_colors[i],
                stroke_width=3
            )
            arrows.add(arrow)
        
        # Animate requests arriving at different times
        self.play(Create(arrows[0]))
        self.wait(0.3)
        self.play(Create(arrows[1]))
        self.wait(0.5)
        self.play(Create(arrows[2]))
        self.wait(0.2)
        self.play(Create(arrows[3]))
        
        # Batch size indicator
        batch_indicator = Text("Dynamic Batch Size:", font_size=20, color=WHITE)
        batch_indicator.move_to([0, -2, 0])
        self.play(Write(batch_indicator))
        
        # Show changing batch sizes
        batch_sizes = ["Batch: 1", "Batch: 2", "Batch: 3", "Batch: 4"]
        batch_display = Text(batch_sizes[0], font_size=24, color=YELLOW)
        batch_display.next_to(batch_indicator, DOWN, buff=0.3)
        
        self.play(Write(batch_display))
        
        for i in range(1, 4):
            new_batch = Text(batch_sizes[i], font_size=24, color=YELLOW)
            new_batch.move_to(batch_display.get_center())
            self.play(Transform(batch_display, new_batch), run_time=0.8)
        
        # The key insight
        insight_box = Rectangle(height=1.5, width=12, color=RED, fill_opacity=0.1)
        insight_box.move_to([0, -3.5, 0])
        
        insight_text = Text(
            "Same input + Different batch size = Different kernel behavior\\n→ Different reduction orders → Different numerical results!",
            font_size=18,
            color=RED,
            line_spacing=1.2,
            weight=BOLD
        )
        insight_text.move_to(insight_box.get_center())
        
        self.play(Create(insight_box))
        self.play(Write(insight_text))
        
        self.wait(3)
        self.clear()

class BatchInvariantSolution(Scene):
    def construct(self):
        title = Text("Solution: Batch-Invariant Kernels", font_size=36, color=GREEN)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Core principle
        principle_box = Rectangle(height=1.5, width=12, color=GREEN, fill_opacity=0.1)
        principle_box.move_to([0, 2, 0])
        
        principle_text = Text(
            "Core Principle: Reduction order must be identical\\nregardless of batch size",
            font_size=22,
            color=GREEN,
            weight=BOLD,
            line_spacing=1.3
        )
        principle_text.move_to(principle_box.get_center())
        
        self.play(Create(principle_box))
        self.play(Write(principle_text))
        self.wait(1.5)
        
        # Three key operations to fix
        operations_title = Text("Three Critical Operations to Fix:", font_size=24, color=WHITE)
        operations_title.next_to(principle_box, DOWN, buff=1)
        self.play(Write(operations_title))
        
        # RMSNorm solution
        rmsnorm_icon = Circle(radius=0.3, color=BLUE, fill_opacity=0.7)
        rmsnorm_label = Text("1", font_size=16, color=WHITE, weight=BOLD)
        rmsnorm_label.move_to(rmsnorm_icon.get_center())
        rmsnorm_icon_group = VGroup(rmsnorm_icon, rmsnorm_label)
        rmsnorm_icon_group.move_to([-4, 0, 0])
        
        rmsnorm_text = Text(
            "RMSNorm:\\nData-parallel with\\nfixed reduction order",
            font_size=16,
            color=BLUE,
            line_spacing=1.2
        )
        rmsnorm_text.next_to(rmsnorm_icon_group, RIGHT, buff=0.5)
        
        self.play(Create(rmsnorm_icon_group))
        self.play(Write(rmsnorm_text))
        self.wait(1)
        
        # MatMul solution
        matmul_icon = Circle(radius=0.3, color=ORANGE, fill_opacity=0.7)
        matmul_label = Text("2", font_size=16, color=WHITE, weight=BOLD)
        matmul_label.move_to(matmul_icon.get_center())
        matmul_icon_group = VGroup(matmul_icon, matmul_label)
        matmul_icon_group.move_to([0, 0, 0])
        
        matmul_text = Text(
            "Matrix Multiplication:\\nFixed tile sizes,\\navoid split-K",
            font_size=16,
            color=ORANGE,
            line_spacing=1.2
        )
        matmul_text.next_to(matmul_icon_group, RIGHT, buff=0.5)
        
        self.play(Create(matmul_icon_group))
        self.play(Write(matmul_text))
        self.wait(1)
        
        # Attention solution
        attention_icon = Circle(radius=0.3, color=PURPLE, fill_opacity=0.7)
        attention_label = Text("3", font_size=16, color=WHITE, weight=BOLD)
        attention_label.move_to(attention_icon.get_center())
        attention_icon_group = VGroup(attention_icon, attention_label)
        attention_icon_group.move_to([4, 0, 0])
        
        attention_text = Text(
            "Attention:\\nFixed split-size\\n(not split-count)",
            font_size=16,
            color=PURPLE,
            line_spacing=1.2
        )
        attention_text.next_to(attention_icon_group, RIGHT, buff=0.5)
        
        self.play(Create(attention_icon_group))
        self.play(Write(attention_text))
        self.wait(1.5)
        
        # Performance trade-off
        tradeoff_text = Text(
            "Performance trade-off: ~20% slower, but achieves perfect determinism",
            font_size=20,
            color=YELLOW
        )
        tradeoff_text.next_to(operations_title, DOWN, buff=3)
        self.play(Write(tradeoff_text))
        
        self.wait(3)
        self.clear()

class ExperimentalResults(Scene):
    def construct(self):
        title = Text("Experimental Results: Before vs After", font_size=32, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Create comparison layout
        divider = Line([0, 3, 0], [0, -3, 0], color=GRAY)
        self.play(Create(divider))
        
        # Before section
        before_title = Text("BEFORE: Standard vLLM", font_size=24, color=RED, weight=BOLD)
        before_title.move_to([-3, 2.5, 0])
        self.play(Write(before_title))
        
        # Animated bar chart for outputs
        before_data = VGroup()
        bar_heights = [2, 0.3, 0.2, 0.15, 0.1]  # Representing frequency distribution
        bar_colors = [RED, ORANGE, YELLOW, GREEN, BLUE]
        
        for i, (height, color) in enumerate(zip(bar_heights, bar_colors)):
            bar = Rectangle(height=height, width=0.4, color=color, fill_opacity=0.7)
            bar.move_to([-5 + i*0.8, 0.5 - height/2, 0])
            label = Text(f"{i+1}", font_size=12, color=WHITE)
            label.next_to(bar, DOWN, buff=0.1)
            before_data.add(VGroup(bar, label))
        
        before_chart_label = Text("80 Different Outputs\\nfrom 1000 Requests", 
                                 font_size=16, color=RED, line_spacing=1.2)
        before_chart_label.next_to(before_data, DOWN, buff=0.5)
        
        self.play(Create(before_data))
        self.play(Write(before_chart_label))
        
        # Divergence point
        divergence_text = Text(
            "First divergence at\\ntoken 103:\\n• 992: 'Queens, NY'\\n• 8: 'New York City'",
            font_size=14,
            color=ORANGE,
            line_spacing=1.2
        )
        divergence_text.next_to(before_chart_label, DOWN, buff=0.5)
        self.play(Write(divergence_text))
        
        # After section
        after_title = Text("AFTER: Batch-Invariant", font_size=24, color=GREEN, weight=BOLD)
        after_title.move_to([3, 2.5, 0])
        self.play(Write(after_title))
        
        # Single bar for deterministic output
        after_bar = Rectangle(height=2.5, width=1, color=GREEN, fill_opacity=0.7)
        after_bar.move_to([3, 0.75, 0])
        after_label = Text("1", font_size=16, color=WHITE, weight=BOLD)
        after_label.move_to(after_bar.get_center())
        
        self.play(Create(after_bar), Write(after_label))
        
        after_chart_label = Text("1 Identical Output\\nfrom 1000 Requests", 
                                font_size=16, color=GREEN, line_spacing=1.2)
        after_chart_label.next_to(after_bar, DOWN, buff=0.5)
        self.play(Write(after_chart_label))
        
        # Perfect determinism
        perfect_text = Text(
            "Perfect determinism:\\nBitwise identical\\nresults every time",
            font_size=14,
            color=GREEN,
            line_spacing=1.2
        )
        perfect_text.next_to(after_chart_label, DOWN, buff=0.5)
        self.play(Write(perfect_text))
        
        # Performance comparison
        perf_title = Text("Performance Comparison:", font_size=20, color=YELLOW)
        perf_title.move_to([0, -2.5, 0])
        self.play(Write(perf_title))
        
        perf_data = VGroup(
            Text("• Standard vLLM: 26 req/sec", font_size=16, color=RED),
            Text("• Batch-Invariant: 42 req/sec", font_size=16, color=GREEN),
            Text("• Only ~40% slower, fully usable!", font_size=16, color=YELLOW)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        perf_data.next_to(perf_title, DOWN, buff=0.3)
        
        for item in perf_data:
            self.play(Write(item), run_time=0.8)
        
        self.wait(3)
        self.clear()

class Conclusion(Scene):
    def construct(self):
        title = Text("Conclusion: Reproducible AI is Possible", font_size=36, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Key takeaways
        takeaways = VGroup(
            Text("✓ Non-determinism is NOT inevitable", font_size=24, color=GREEN, weight=BOLD),
            Text("✓ Root cause: batch size affects kernel reduction order", font_size=20, color=WHITE),
            Text("✓ Solution: batch-invariant kernel implementations", font_size=20, color=WHITE),
            Text("✓ Performance cost: modest (~20% slower)", font_size=20, color=WHITE),
            Text("✓ Benefits: perfect reproducibility, better science", font_size=20, color=WHITE)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.6)
        takeaways.move_to([0, 0.5, 0])
        
        for takeaway in takeaways:
            self.play(Write(takeaway), run_time=1.2)
            self.wait(0.5)
        
        # Call to action
        cta_box = Rectangle(height=1.5, width=10, color=YELLOW, fill_opacity=0.1)
        cta_box.move_to([0, -2.5, 0])
        
        cta_text = Text(
            "The future of AI requires reproducible results.\\nBatch-invariant kernels are the key!",
            font_size=20,
            color=YELLOW,
            weight=BOLD,
            line_spacing=1.3
        )
        cta_text.move_to(cta_box.get_center())
        
        self.play(Create(cta_box))
        self.play(Write(cta_text))
        
        self.wait(2)
        
        # Final credits
        credits = Text(
            "Implementation available at:\\nthinking-machines-lab/batch-invariant-ops\\n\\nBased on research by Horace He\\nand Thinking Machines Lab",
            font_size=14,
            color=GRAY,
            line_spacing=1.3
        )
        credits.to_edge(DOWN)
        self.play(FadeIn(credits))
        
        self.wait(4)
        
        # Final fade out
        self.clear()

# Summary of timing (approximate):
# TitleScene: 30 seconds
# ProblemIntroduction: 35 seconds  
# FloatingPointNonAssociativity: 40 seconds
# FloatingPointPrecision: 45 seconds
# ConcurrencyMythScene: 30 seconds
# BatchSizeNondeterminism: 40 seconds
# BatchInvariantSolution: 40 seconds
# ExperimentalResults: 45 seconds
# Conclusion: 30 seconds
# Total: ~335 seconds (5.6 minutes)