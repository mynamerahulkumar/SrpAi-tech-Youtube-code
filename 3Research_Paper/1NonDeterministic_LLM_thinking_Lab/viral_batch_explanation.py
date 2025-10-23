from manim import *
import numpy as np

# Configuration for viral video quality
config.frame_rate = 30
config.pixel_height = 1080
config.pixel_width = 1920

class ViralBatchExplanation(Scene):
    """
    Viral-worthy explanation of the batch size problem with simple examples
    and transformer-level animations to make it go viral on YouTube!
    """
    def construct(self):
        # Hook sections for viral content
        self.viral_hook()
        self.simple_problem_demo()
        self.coffee_shop_analogy()
        self.transformer_visualization()
        self.batch_size_animation()
        self.floating_point_drama()
        self.solution_revelation()
        self.mind_blown_conclusion()

    def viral_hook(self):
        """Viral hook - 30 seconds"""
        # Dramatic opening
        hook_text = Text(
            "🤯 AI MODELS ARE LYING TO YOU!", 
            font_size=42, 
            color=RED,
            weight=BOLD
        )
        hook_text.move_to([0, 1, 0])
        
        # Add dramatic effects
        explosion = Star(outer_radius=3, color=YELLOW, fill_opacity=0.3)
        explosion.move_to([0, 1, 0])
        
        self.play(
            Write(hook_text),
            explosion.animate.scale(0.1).set_opacity(0),
            run_time=3
        )
        self.wait(1)
        
        # Shocking revelation
        revelation = Text(
            "The SAME question...\ngets DIFFERENT answers!",
            font_size=32,
            color=YELLOW,
            line_spacing=1.5,
            weight=BOLD
        )
        revelation.move_to([0, -0.5, 0])
        
        self.play(Write(revelation), run_time=3)
        self.wait(2)
        
        # Question
        question = Text(
            "How is this possible? 🤔",
            font_size=28,
            color=WHITE
        )
        question.move_to([0, -2.5, 0])
        
        self.play(FadeIn(question), run_time=2)
        self.wait(3)
        self.clear()

    def simple_problem_demo(self):
        """Super simple demonstration - 60 seconds"""
        # Title
        title = Text("The Mysterious Case of ChatGPT", font_size=36, color=BLUE, weight=BOLD)
        title.move_to([0, 3, 0])
        self.play(Write(title), run_time=3)
        self.wait(1)
        
        # Same question, different scenarios
        question_text = Text(
            'Question: "Where was Richard Feynman born?"',
            font_size=20,
            color=GREEN
        )
        question_text.move_to([0, 2, 0])
        self.play(Write(question_text), run_time=2)
        self.wait(1)
        
        # Scenario 1 - Single user
        scenario1 = VGroup(
            Text("🧑 Single User (Batch Size 1)", font_size=18, color=GREEN, weight=BOLD),
            Text("Answer: 'Queens, New York'", font_size=16, color=WHITE),
            Text("✅ Consistent every time", font_size=14, color=GREEN)
        ).arrange(DOWN, buff=0.3)
        scenario1.move_to([-3.5, 0.5, 0])
        
        # Scenario 2 - Multiple users
        scenario2 = VGroup(
            Text("👥 Multiple Users (Batch Size 32)", font_size=18, color=RED, weight=BOLD),
            Text("Answer: 'New York City'", font_size=16, color=WHITE),
            Text("❌ Different answer!", font_size=14, color=RED)
        ).arrange(DOWN, buff=0.3)
        scenario2.move_to([3.5, 0.5, 0])
        
        self.play(FadeIn(scenario1), run_time=3)
        self.wait(2)
        self.play(FadeIn(scenario2), run_time=3)
        self.wait(2)
        
        # Mind-blowing stats
        stats = Text(
            "🤯 1000 identical requests → 80 different answers!",
            font_size=24,
            color=YELLOW,
            weight=BOLD
        )
        stats.move_to([0, -2, 0])
        
        self.play(Write(stats), run_time=3)
        self.wait(3)
        self.clear()

    def coffee_shop_analogy(self):
        """Coffee shop analogy - 90 seconds"""
        # Title
        title = Text("☕ The Coffee Shop Analogy", font_size=32, color=ORANGE, weight=BOLD)
        title.move_to([0, 3.2, 0])
        self.play(Write(title), run_time=3)
        self.wait(1)
        
        # Setup
        setup = Text("Imagine AI is like a coffee shop calculating your bill...", font_size=18, color=WHITE)
        setup.move_to([0, 2.5, 0])
        self.play(Write(setup), run_time=3)
        self.wait(1)
        
        # Single customer scenario
        single_title = Text("☕ One Customer", font_size=20, color=GREEN, weight=BOLD)
        single_title.move_to([-3.5, 1.8, 0])
        
        single_calc = VGroup(
            Text("Coffee: $3.00", font_size=14, color=WHITE),
            Text("Pastry: $2.50", font_size=14, color=WHITE),
            Text("Tax: $0.55", font_size=14, color=WHITE),
            Text("────────────", font_size=12, color=GRAY),
            Text("Total: $6.05", font_size=16, color=GREEN, weight=BOLD)
        ).arrange(DOWN, buff=0.2)
        single_calc.move_to([-3.5, 0.8, 0])
        
        # Multiple customers scenario
        multi_title = Text("👥 Multiple Customers", font_size=20, color=RED, weight=BOLD)
        multi_title.move_to([3.5, 1.8, 0])
        
        multi_calc = VGroup(
            Text("Customer 1: $6.05", font_size=12, color=WHITE),
            Text("Customer 2: $4.20", font_size=12, color=WHITE),
            Text("Customer 3: $8.75", font_size=12, color=WHITE),
            Text("Sum different order!", font_size=12, color=RED),
            Text("Total: $6.06 😱", font_size=16, color=RED, weight=BOLD)
        ).arrange(DOWN, buff=0.2)
        multi_calc.move_to([3.5, 0.8, 0])
        
        self.play(Write(single_title), Write(multi_title), run_time=2)
        self.wait(1)
        
        self.play(Write(single_calc), run_time=3)
        self.wait(1)
        self.play(Write(multi_calc), run_time=3)
        self.wait(2)
        
        # Key insight
        insight = Text(
            "🔑 Same items, different order of calculation = different result!",
            font_size=20,
            color=YELLOW,
            weight=BOLD
        )
        insight.move_to([0, -2, 0])
        
        self.play(Write(insight), run_time=4)
        self.wait(3)
        self.clear()

    def transformer_visualization(self):
        """Animated transformer visualization - 120 seconds"""
        # Title
        title = Text("🧠 Inside the Transformer Brain", font_size=32, color=PURPLE, weight=BOLD)
        title.move_to([0, 3.2, 0])
        self.play(Write(title), run_time=3)
        self.wait(1)
        
        # Create transformer architecture
        # Input tokens
        tokens = VGroup(
            Rectangle(width=1, height=0.5, color=BLUE, fill_opacity=0.3),
            Rectangle(width=1, height=0.5, color=BLUE, fill_opacity=0.3),
            Rectangle(width=1, height=0.5, color=BLUE, fill_opacity=0.3),
            Rectangle(width=1, height=0.5, color=BLUE, fill_opacity=0.3)
        ).arrange(RIGHT, buff=0.2)
        tokens.move_to([0, 2, 0])
        
        token_labels = VGroup(
            Text("Where", font_size=12, color=WHITE),
            Text("was", font_size=12, color=WHITE),
            Text("Feynman", font_size=12, color=WHITE),
            Text("born?", font_size=12, color=WHITE)
        )
        
        for i, label in enumerate(token_labels):
            label.move_to(tokens[i].get_center())
        
        self.play(Create(tokens), Write(token_labels), run_time=3)
        self.wait(1)
        
        # Attention mechanism
        attention_title = Text("🎯 Attention Mechanism", font_size=18, color=YELLOW)
        attention_title.move_to([0, 1.2, 0])
        self.play(Write(attention_title), run_time=2)
        
        # Show attention connections
        attention_lines = VGroup()
        for i in range(4):
            for j in range(4):
                if i != j:
                    line = Line(
                        tokens[i].get_center() + DOWN * 0.3,
                        tokens[j].get_center() + DOWN * 0.3,
                        color=YELLOW,
                        stroke_width=2
                    )
                    attention_lines.add(line)
        
        self.play(Create(attention_lines), run_time=2)
        self.wait(1)
        
        # Processing layers
        layer1 = Rectangle(width=6, height=0.8, color=GREEN, fill_opacity=0.2)
        layer1.move_to([0, 0.2, 0])
        layer1_text = Text("Layer 1: Self-Attention + FFN", font_size=14, color=WHITE)
        layer1_text.move_to(layer1.get_center())
        
        layer2 = Rectangle(width=6, height=0.8, color=ORANGE, fill_opacity=0.2)
        layer2.move_to([0, -0.8, 0])
        layer2_text = Text("Layer 2: Self-Attention + FFN", font_size=14, color=WHITE)
        layer2_text.move_to(layer2.get_center())
        
        self.play(Create(layer1), Write(layer1_text), run_time=2)
        self.wait(0.5)
        self.play(Create(layer2), Write(layer2_text), run_time=2)
        self.wait(1)
        
        # Output
        output_box = Rectangle(width=4, height=0.6, color=RED, fill_opacity=0.3)
        output_box.move_to([0, -2, 0])
        output_text = Text("Output: 'Queens, New York'", font_size=16, color=WHITE, weight=BOLD)
        output_text.move_to(output_box.get_center())
        
        self.play(Create(output_box), Write(output_text), run_time=3)
        self.wait(2)
        
        # The problem revelation
        problem = Text(
            "⚠️ But when batch size changes...",
            font_size=20,
            color=RED,
            weight=BOLD
        )
        problem.move_to([0, -3, 0])
        
        self.play(Write(problem), run_time=3)
        self.wait(3)
        self.clear()

    def batch_size_animation(self):
        """Dramatic batch size demonstration - 100 seconds"""
        # Title
        title = Text("🎭 The Batch Size Drama", font_size=32, color=RED, weight=BOLD)
        title.move_to([0, 3.2, 0])
        self.play(Write(title), run_time=3)
        self.wait(1)
        
        # Batch Size 1 scenario
        batch1_title = Text("Scenario 1: Batch Size = 1", font_size=22, color=GREEN, weight=BOLD)
        batch1_title.move_to([0, 2.4, 0])
        self.play(Write(batch1_title), run_time=2)
        
        # Single request box
        request_box = Rectangle(width=3, height=1, color=GREEN, fill_opacity=0.3)
        request_box.move_to([0, 1.5, 0])
        request_text = Text("1 Request", font_size=16, color=WHITE, weight=BOLD)
        request_text.move_to(request_box.get_center())
        
        self.play(Create(request_box), Write(request_text), run_time=2)
        self.wait(1)
        
        # Processing animation
        processing = Text("🔄 Processing...", font_size=18, color=YELLOW)
        processing.move_to([0, 0.8, 0])
        self.play(Write(processing), run_time=1)
        
        # Result
        result1 = Text("Result: 'Queens, New York' ✅", font_size=18, color=GREEN, weight=BOLD)
        result1.move_to([0, 0.2, 0])
        self.play(Write(result1), run_time=2)
        self.wait(2)
        
        # Clear for batch 32
        self.play(FadeOut(Group(*self.mobjects[1:])), run_time=1)
        
        # Batch Size 32 scenario
        batch32_title = Text("Scenario 2: Batch Size = 32", font_size=22, color=RED, weight=BOLD)
        batch32_title.move_to([0, 2.4, 0])
        self.play(Write(batch32_title), run_time=2)
        
        # Multiple request boxes
        request_boxes = VGroup()
        for i in range(8):  # Show 8 to represent 32
            box = Rectangle(width=0.8, height=0.6, color=RED, fill_opacity=0.3)
            box.move_to([i*1.1 - 3.85, 1.5, 0])
            request_boxes.add(box)
        
        batch_text = Text("32 Requests (showing 8)", font_size=14, color=WHITE)
        batch_text.move_to([0, 1.0, 0])
        
        self.play(Create(request_boxes), Write(batch_text), run_time=3)
        self.wait(1)
        
        # Processing with chaos
        chaos_processing = Text("🌪️ Chaotic Processing...", font_size=18, color=RED)
        chaos_processing.move_to([0, 0.4, 0])
        self.play(Write(chaos_processing), run_time=2)
        
        # Different result
        result2 = Text("Result: 'New York City' ❌", font_size=18, color=RED, weight=BOLD)
        result2.move_to([0, -0.2, 0])
        self.play(Write(result2), run_time=2)
        self.wait(2)
        
        # The shocking revelation
        shock = Text(
            "🤯 SAME INPUT → DIFFERENT OUTPUT!",
            font_size=24,
            color=YELLOW,
            weight=BOLD
        )
        shock.move_to([0, -1.2, 0])
        
        self.play(Write(shock), run_time=3)
        self.wait(3)
        self.clear()

    def floating_point_drama(self):
        """Floating point arithmetic drama - 80 seconds"""
        # Title with drama
        title = Text("🎪 The Floating Point Circus", font_size=32, color=PURPLE, weight=BOLD)
        title.move_to([0, 3.2, 0])
        self.play(Write(title), run_time=3)
        self.wait(1)
        
        # The rule
        rule = Text("Mathematical Rule: (A + B) + C = A + (B + C)", font_size=20, color=GREEN)
        rule.move_to([0, 2.4, 0])
        self.play(Write(rule), run_time=3)
        self.wait(1)
        
        # Computer reality
        reality = Text("Computer Reality: (A + B) + C ≠ A + (B + C) 😱", font_size=20, color=RED)
        reality.move_to([0, 1.8, 0])
        self.play(Write(reality), run_time=3)
        self.wait(2)
        
        # Simple example
        example_title = Text("🔢 Simple Example:", font_size=18, color=BLUE, weight=BOLD)
        example_title.move_to([0, 1.0, 0])
        self.play(Write(example_title), run_time=2)
        
        # Left side calculation
        left_title = Text("Order 1:", font_size=16, color=GREEN, weight=BOLD)
        left_title.move_to([-3.5, 0.4, 0])
        
        left_calc = VGroup(
            Text("(0.1 + 0.2) + 0.3", font_size=14, color=WHITE),
            Text("= 0.30000000000000004", font_size=12, color=GREEN)
        ).arrange(DOWN, buff=0.2)
        left_calc.move_to([-3.5, -0.2, 0])
        
        # Right side calculation
        right_title = Text("Order 2:", font_size=16, color=RED, weight=BOLD)
        right_title.move_to([3.5, 0.4, 0])
        
        right_calc = VGroup(
            Text("0.1 + (0.2 + 0.3)", font_size=14, color=WHITE),
            Text("= 0.6000000000000001", font_size=12, color=RED)
        ).arrange(DOWN, buff=0.2)
        right_calc.move_to([3.5, -0.2, 0])
        
        self.play(Write(left_title), Write(right_title), run_time=2)
        self.play(Write(left_calc), run_time=2)
        self.wait(1)
        self.play(Write(right_calc), run_time=2)
        self.wait(2)
        
        # Mind blown
        mind_blown = Text(
            "🤯 This is why your AI gives different answers!",
            font_size=22,
            color=YELLOW,
            weight=BOLD
        )
        mind_blown.move_to([0, -1.5, 0])
        
        self.play(Write(mind_blown), run_time=4)
        self.wait(3)
        self.clear()

    def solution_revelation(self):
        """The solution revelation - 90 seconds"""
        # Dramatic title
        title = Text("💡 THE SOLUTION REVEALED!", font_size=36, color=GOLD, weight=BOLD)
        title.move_to([0, 3.2, 0])
        
        # Add sparkle effects
        sparkles = VGroup()
        for i in range(20):
            sparkle = Star(outer_radius=0.1, color=YELLOW, fill_opacity=0.8)
            sparkle.move_to([
                np.random.uniform(-7, 7),
                np.random.uniform(-4, 4),
                0
            ])
            sparkles.add(sparkle)
        
        self.play(
            Write(title),
            FadeIn(sparkles),
            run_time=4
        )
        self.wait(1)
        self.play(FadeOut(sparkles), run_time=1)
        
        # The solution
        solution_title = Text("🎯 Batch-Invariant Operations", font_size=24, color=GREEN, weight=BOLD)
        solution_title.move_to([0, 2.2, 0])
        self.play(Write(solution_title), run_time=3)
        self.wait(1)
        
        # Key principle
        principle = Text("Force the SAME computation order regardless of batch size!", 
                        font_size=18, color=WHITE)
        principle.move_to([0, 1.6, 0])
        self.play(Write(principle), run_time=3)
        self.wait(1)
        
        # Before and after
        before_title = Text("❌ BEFORE:", font_size=18, color=RED, weight=BOLD)
        before_title.move_to([-3.5, 0.8, 0])
        
        after_title = Text("✅ AFTER:", font_size=18, color=GREEN, weight=BOLD)
        after_title.move_to([3.5, 0.8, 0])
        
        self.play(Write(before_title), Write(after_title), run_time=2)
        
        # Before scenario
        before_desc = VGroup(
            Text("Batch 1: Order A", font_size=14, color=WHITE),
            Text("Batch 32: Order B", font_size=14, color=WHITE),
            Text("Different Results! 😞", font_size=14, color=RED, weight=BOLD)
        ).arrange(DOWN, buff=0.3)
        before_desc.move_to([-3.5, 0.0, 0])
        
        # After scenario
        after_desc = VGroup(
            Text("Batch 1: Order A", font_size=14, color=WHITE),
            Text("Batch 32: Order A", font_size=14, color=WHITE),
            Text("Same Results! 🎉", font_size=14, color=GREEN, weight=BOLD)
        ).arrange(DOWN, buff=0.3)
        after_desc.move_to([3.5, 0.0, 0])
        
        self.play(Write(before_desc), run_time=3)
        self.wait(1)
        self.play(Write(after_desc), run_time=3)
        self.wait(2)
        
        # The cost
        cost = Text("Cost: Only 20% slower, but 100% reproducible! 📈", 
                   font_size=18, color=YELLOW, weight=BOLD)
        cost.move_to([0, -1.5, 0])
        
        self.play(Write(cost), run_time=3)
        self.wait(3)
        self.clear()

    def mind_blown_conclusion(self):
        """Mind-blown viral conclusion - 60 seconds"""
        # Final revelation
        revelation = Text(
            "🤯 PLOT TWIST REVEALED!",
            font_size=40,
            color=RED,
            weight=BOLD
        )
        revelation.move_to([0, 2.5, 0])
        
        self.play(Write(revelation), run_time=4)
        self.wait(2)
        
        # Key points
        point1 = Text("🎯 AI models aren't 'random' - they're just inconsistent!", 
                     font_size=18, color=GREEN, weight=BOLD)
        point1.move_to([0, 1.5, 0])
        
        point2 = Text("⚡ Batch size changes how math is calculated", 
                     font_size=18, color=BLUE, weight=BOLD)
        point2.move_to([0, 1.0, 0])
        
        point3 = Text("🔧 We can fix it with smarter programming!", 
                     font_size=18, color=PURPLE, weight=BOLD)
        point3.move_to([0, 0.5, 0])
        
        for point in [point1, point2, point3]:
            self.play(Write(point), run_time=3)
            self.wait(1)
        
        # Call to action
        cta = Text(
            "🚀 Share if this blew your mind!\n💬 What shocked you most?",
            font_size=20,
            color=YELLOW,
            weight=BOLD,
            line_spacing=1.5
        )
        cta.move_to([0, -1.0, 0])
        
        self.play(Write(cta), run_time=4)
        self.wait(2)
        
        # Subscribe reminder
        subscribe = Text(
            "🔔 Subscribe for more AI secrets!",
            font_size=18,
            color=RED,
            weight=BOLD
        )
        subscribe.move_to([0, -2.5, 0])
        
        self.play(Write(subscribe), run_time=3)
        self.wait(4)
        
        # Final fade with sparkles
        final_sparkles = VGroup()
        for i in range(30):
            sparkle = Star(outer_radius=0.15, color=GOLD, fill_opacity=0.9)
            sparkle.move_to([
                np.random.uniform(-8, 8),
                np.random.uniform(-4, 4),
                0
            ])
            final_sparkles.add(sparkle)
        
        self.play(
            FadeIn(final_sparkles),
            run_time=2
        )
        self.wait(2)
        
        self.play(
            FadeOut(Group(*self.mobjects)),
            run_time=3
        )

# Total runtime: ~11 minutes - perfect for viral YouTube content!
# Includes hooks, simple examples, visual metaphors, and strong CTAs