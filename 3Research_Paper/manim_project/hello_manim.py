from manim import *
import numpy as np

class TitleScene(Scene):
    def construct(self):
        # Title
        title = Text("Defeating Nondeterminism in LLM Inference", font_size=48, color=BLUE)
        subtitle = Text("Understanding and Solving Numerical Inconsistencies", font_size=32, color=GRAY)
        subtitle.next_to(title, DOWN, buff=0.5)
        
        # Add background
        self.add(title, subtitle)
        self.play(Write(title), run_time=2)
        self.play(Write(subtitle), run_time=1.5)
        self.wait(2)
        
        # Transition
        self.play(FadeOut(title), FadeOut(subtitle))

class FloatingPointNonAssociativity(Scene):
    def construct(self):
        # Section title
        title = Text("The Original Sin: Floating-Point Non-Associativity", font_size=36, color=RED)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(1)
        
        # Mathematical demonstration
        eq1_text = MathTex(r"(a + b) + c \neq a + (b + c)", font_size=48)
        eq1_text.set_color(YELLOW)
        self.play(Write(eq1_text))
        self.wait(2)
        
        # Concrete example
        example_title = Text("Example with Python:", font_size=24, color=WHITE)
        example_title.next_to(eq1_text, DOWN, buff=1)
        
        code_bg = Rectangle(height=2.5, width=10, color=BLACK, fill_opacity=0.8)
        code_bg.next_to(example_title, DOWN, buff=0.3)
        
        code_lines = VGroup(
            Text("(0.1 + 1e20) - 1e20 = 0", font_size=20, color=GREEN),
            Text("0.1 + (1e20 - 1e20) = 0.1", font_size=20, color=GREEN)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        code_lines.move_to(code_bg.get_center())
        
        self.play(Write(example_title))
        self.play(FadeIn(code_bg))
        self.play(Write(code_lines[0]))
        self.wait(1)
        self.play(Write(code_lines[1]))
        self.wait(2)
        
        # Highlight the difference
        difference_arrow = Arrow(
            start=code_lines[0].get_right(),
            end=code_lines[1].get_right(),
            color=RED
        )
        difference_text = Text("Different Results!", font_size=20, color=RED)
        difference_text.next_to(difference_arrow, RIGHT)
        
        self.play(Create(difference_arrow))
        self.play(Write(difference_text))
        self.wait(2)
        
        self.play(FadeOut(VGroup(*self.mobjects)))

class FloatingPointPrecision(Scene):
    def construct(self):
        title = Text("Why Floating-Point Numbers Behave This Way", font_size=32, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Floating point representation
        fp_text = Text("Floating-Point Format: mantissa × 10^exponent", font_size=24)
        fp_text.next_to(title, DOWN, buff=1)
        self.play(Write(fp_text))
        
        # Example: 3450 = 3.45 × 10³
        example1 = MathTex(r"3450 = 3.45 \times 10^3", font_size=32, color=GREEN)
        example1.next_to(fp_text, DOWN, buff=0.8)
        self.play(Write(example1))
        
        # Example: 0.486 = 4.86 × 10⁻¹
        example2 = MathTex(r"0.486 = 4.86 \times 10^{-1}", font_size=32, color=GREEN)
        example2.next_to(example1, DOWN, buff=0.5)
        self.play(Write(example2))
        self.wait(2)
        
        # Problem with different exponents
        problem_title = Text("Problem: Adding numbers with different exponents", font_size=24, color=RED)
        problem_title.next_to(example2, DOWN, buff=1)
        self.play(Write(problem_title))
        
        # Visual demonstration
        add_demo = VGroup(
            MathTex(r"1230", color=BLUE),
            MathTex(r"+", color=WHITE),
            MathTex(r"23.4", color=BLUE),
            MathTex(r"=", color=WHITE),
            MathTex(r"1253.4", color=GREEN),
            Text("(exact)", font_size=16, color=GREEN)
        ).arrange(RIGHT, buff=0.3)
        add_demo.next_to(problem_title, DOWN, buff=0.8)
        
        self.play(Write(add_demo[:5]))
        self.play(Write(add_demo[5]))
        self.wait(1)
        
        # Show precision loss
        precision_loss = VGroup(
            Text("But with 3-digit precision:", font_size=20, color=YELLOW),
            MathTex(r"1.25 \times 10^3 = 1250", color=RED),
            Text("(precision lost!)", font_size=16, color=RED)
        ).arrange(DOWN, buff=0.3)
        precision_loss.next_to(add_demo, DOWN, buff=0.8)
        
        self.play(Write(precision_loss))
        self.wait(3)
        
        self.play(FadeOut(VGroup(*self.mobjects)))

class BatchSizeNondeterminism(Scene):
    def construct(self):
        title = Text("The Real Culprit: Batch Size Dependency", font_size=36, color=RED)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Server visualization
        server = Rectangle(height=2, width=3, color=BLUE, fill_opacity=0.3)
        server_label = Text("LLM Server", font_size=20, color=WHITE)
        server_label.move_to(server.get_center())
        server_group = VGroup(server, server_label)
        server_group.to_edge(LEFT, buff=1)
        
        self.play(Create(server), Write(server_label))
        
        # Multiple users
        users = VGroup()
        for i in range(4):
            user = Circle(radius=0.3, color=GREEN, fill_opacity=0.5)
            user_label = Text(f"User {i+1}", font_size=12)
            user_label.move_to(user.get_center())
            user_group = VGroup(user, user_label)
            user_group.move_to([4, 2-i*1.2, 0])
            users.add(user_group)
        
        self.play(Create(users))
        
        # Arrows showing requests
        arrows = VGroup()
        for i, user in enumerate(users):
            arrow = Arrow(
                start=user.get_left(),
                end=server.get_right() + [0, 0.5-i*0.3, 0],
                color=YELLOW
            )
            arrows.add(arrow)
        
        self.play(Create(arrows))
        
        # Batch size text
        batch_text = Text("Batch Size Varies!", font_size=24, color=RED)
        batch_text.next_to(server_group, DOWN, buff=1)
        self.play(Write(batch_text))
        
        # Show different batch sizes
        batch_sizes = [1, 2, 3, 4]
        for i, size in enumerate(batch_sizes):
            batch_indicator = Text(f"Batch: {size}", font_size=20, color=ORANGE)
            batch_indicator.next_to(batch_text, DOWN)
            if i > 0:
                self.play(Transform(prev_indicator, batch_indicator))
            else:
                self.play(Write(batch_indicator))
                prev_indicator = batch_indicator
            self.wait(0.5)
        
        # Result: Different numerical outputs
        result_text = Text("→ Different Numerical Results for Same Input!", font_size=24, color=RED)
        result_text.next_to(batch_indicator, DOWN, buff=0.8)
        self.play(Write(result_text))
        self.wait(3)
        
        self.play(FadeOut(VGroup(*self.mobjects)))

class DataParallelStrategy(Scene):
    def construct(self):
        title = Text("Solution: Data-Parallel Strategy", font_size=36, color=GREEN)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Create cores visualization
        cores = VGroup()
        core_labels = VGroup()
        for i in range(4):
            core = Rectangle(height=1, width=1.5, color=BLUE, fill_opacity=0.3)
            core.move_to([i*2-3, 1, 0])
            label = Text(f"Core {i+1}", font_size=16)
            label.move_to(core.get_center())
            cores.add(core)
            core_labels.add(label)
        
        self.play(Create(cores), Write(core_labels))
        
        # Data elements
        data_elements = VGroup()
        for i in range(4):
            element = Circle(radius=0.3, color=YELLOW, fill_opacity=0.7)
            element.move_to([i*2-3, -0.5, 0])
            data_label = Text(f"Row {i+1}", font_size=12)
            data_label.move_to(element.get_center())
            data_elements.add(VGroup(element, data_label))
        
        self.play(Create(data_elements))
        
        # Arrows showing assignment
        assignment_arrows = VGroup()
        for i in range(4):
            arrow = Arrow(
                start=data_elements[i].get_top(),
                end=cores[i].get_bottom(),
                color=GREEN
            )
            assignment_arrows.add(arrow)
        
        self.play(Create(assignment_arrows))
        
        # Key insight
        insight = Text("Each core handles complete reduction for one element", 
                      font_size=24, color=GREEN)
        insight.next_to(data_elements, DOWN, buff=1)
        self.play(Write(insight))
        
        # Batch invariance property
        invariance = Text("→ Reduction order independent of batch size!", 
                         font_size=24, color=YELLOW)
        invariance.next_to(insight, DOWN, buff=0.5)
        self.play(Write(invariance))
        self.wait(3)
        
        self.play(FadeOut(VGroup(*self.mobjects)))

class SplitReductionProblem(Scene):
    def construct(self):
        title = Text("Problem: Split-Reduction Strategy", font_size=36, color=RED)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Small batch scenario
        scenario = Text("Scenario: Small batch size, many available cores", 
                       font_size=24, color=WHITE)
        scenario.next_to(title, DOWN, buff=0.8)
        self.play(Write(scenario))
        
        # Visual: 2 data elements, 4 cores
        data_elements = VGroup()
        for i in range(2):
            element = Rectangle(height=0.8, width=2, color=YELLOW, fill_opacity=0.5)
            element.move_to([i*3-1.5, 1, 0])
            label = Text(f"Element {i+1}", font_size=16)
            label.move_to(element.get_center())
            data_elements.add(VGroup(element, label))
        
        self.play(Create(data_elements))
        
        # Cores
        cores = VGroup()
        for i in range(4):
            core = Circle(radius=0.4, color=BLUE, fill_opacity=0.3)
            core.move_to([i*1.5-2.25, -1, 0])
            label = Text(f"C{i+1}", font_size=14)
            label.move_to(core.get_center())
            cores.add(VGroup(core, label))
        
        self.play(Create(cores))
        
        # Show split reduction
        split_arrows = VGroup()
        # Element 1 split across cores 1 and 2
        arrow1 = Arrow(data_elements[0].get_bottom(), cores[0][0].get_top(), color=RED)
        arrow2 = Arrow(data_elements[0].get_bottom(), cores[1][0].get_top(), color=RED)
        # Element 2 split across cores 3 and 4
        arrow3 = Arrow(data_elements[1].get_bottom(), cores[2][0].get_top(), color=RED)
        arrow4 = Arrow(data_elements[1].get_bottom(), cores[3][0].get_top(), color=RED)
        
        split_arrows.add(arrow1, arrow2, arrow3, arrow4)
        self.play(Create(split_arrows))
        
        # Problem explanation
        problem = VGroup(
            Text("Problem: Reduction order now depends on:", font_size=20, color=RED),
            Text("• Which cores finish first", font_size=18, color=ORANGE),
            Text("• How work is split", font_size=18, color=ORANGE),
            Text("• Batch size affects splitting strategy", font_size=18, color=ORANGE)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        problem.next_to(cores, DOWN, buff=1)
        
        self.play(Write(problem))
        self.wait(3)
        
        self.play(FadeOut(VGroup(*self.mobjects)))

class BatchInvariantSolution(Scene):
    def construct(self):
        title = Text("Solution: Batch-Invariant Kernels", font_size=36, color=GREEN)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Three key strategies
        strategies = VGroup(
            Text("1. RMSNorm: Data-parallel with fixed reduction", font_size=24, color=BLUE),
            Text("2. MatMul: Fixed tile sizes, avoid split-K", font_size=24, color=BLUE),
            Text("3. Attention: Fixed split-size (not split-count)", font_size=24, color=BLUE)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.8)
        strategies.move_to([0, 0.5, 0])
        
        self.play(Write(strategies[0]))
        self.wait(1)
        self.play(Write(strategies[1]))
        self.wait(1)
        self.play(Write(strategies[2]))
        self.wait(2)
        
        # Key principle
        principle = Text("Key Principle: Reduction order must be identical\nregardless of batch size", 
                        font_size=24, color=YELLOW, line_spacing=1.2)
        principle.next_to(strategies, DOWN, buff=1)
        self.play(Write(principle))
        
        # Performance note
        perf_note = Text("Performance cost: ~20% slower, but achieves determinism", 
                        font_size=20, color=ORANGE)
        perf_note.next_to(principle, DOWN, buff=0.8)
        self.play(Write(perf_note))
        self.wait(3)
        
        self.play(FadeOut(VGroup(*self.mobjects)))

class ExperimentalResults(Scene):
    def construct(self):
        title = Text("Experimental Results", font_size=36, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Before fix
        before_title = Text("Before Fix (Standard vLLM):", font_size=28, color=RED)
        before_title.move_to([-3, 1.5, 0])
        self.play(Write(before_title))
        
        before_results = VGroup(
            Text("1000 requests → 80 unique outputs", font_size=20, color=ORANGE),
            Text("First divergence at token 103", font_size=20, color=ORANGE),
            Text("992 said 'Queens, New York'", font_size=18, color=WHITE),
            Text("8 said 'New York City'", font_size=18, color=WHITE)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        before_results.next_to(before_title, DOWN, buff=0.5)
        
        self.play(Write(before_results))
        self.wait(2)
        
        # After fix
        after_title = Text("After Fix (Batch-Invariant):", font_size=28, color=GREEN)
        after_title.move_to([3, 1.5, 0])
        self.play(Write(after_title))
        
        after_results = VGroup(
            Text("1000 requests → 1 unique output", font_size=20, color=GREEN),
            Text("Perfect determinism achieved", font_size=20, color=GREEN),
            Text("All outputs identical", font_size=18, color=WHITE)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        after_results.next_to(after_title, DOWN, buff=0.5)
        
        self.play(Write(after_results))
        self.wait(2)
        
        # Performance comparison
        perf_title = Text("Performance Impact:", font_size=24, color=YELLOW)
        perf_title.next_to(before_results, DOWN, buff=1)
        
        perf_table = VGroup(
            Text("vLLM default: 26 req/sec", font_size=18, color=WHITE),
            Text("Deterministic: 42 req/sec", font_size=18, color=GREEN),
            Text("(~40% slower but usable)", font_size=16, color=GRAY)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        perf_table.next_to(perf_title, DOWN, buff=0.3)
        
        self.play(Write(perf_title))
        self.play(Write(perf_table))
        self.wait(3)
        
        self.play(FadeOut(VGroup(*self.mobjects)))

class Conclusion(Scene):
    def construct(self):
        title = Text("Conclusion: Defeating Nondeterminism", font_size=36, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Key insights
        insights = VGroup(
            Text("✓ Root cause: Batch size affects reduction order", font_size=24, color=GREEN),
            Text("✓ Solution: Batch-invariant kernel implementations", font_size=24, color=GREEN),
            Text("✓ Impact: True reproducibility in LLM inference", font_size=24, color=GREEN),
            Text("✓ Applications: On-policy RL, scientific reproducibility", font_size=24, color=GREEN)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.8)
        insights.move_to([0, 0, 0])
        
        for insight in insights:
            self.play(Write(insight))
            self.wait(0.8)
        
        # Final message
        final_msg = Text("Determinism is achievable with the right kernel design!", 
                        font_size=28, color=YELLOW)
        final_msg.next_to(insights, DOWN, buff=1.5)
        self.play(Write(final_msg))
        self.wait(3)
        
        # Credits
        credits = Text("Based on 'Defeating Nondeterminism in LLM Inference'\nby Horace He and Thinking Machines Lab", 
                      font_size=18, color=GRAY, line_spacing=1.2)
        credits.to_edge(DOWN)
        self.play(Write(credits))
        self.wait(3)
