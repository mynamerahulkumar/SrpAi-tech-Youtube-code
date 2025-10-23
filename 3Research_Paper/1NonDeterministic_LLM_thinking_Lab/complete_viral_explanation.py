from manim import *
import numpy as np

# Configuration for maximum viral potential
config.frame_rate = 30
config.pixel_height = 1080
config.pixel_width = 1920

class ViralLLMExplanation(Scene):
    """
    Complete viral-ready explanation of LLM non-determinism
    ALL SCENES COMBINED into one video with perfect text spacing
    Designed to go viral on YouTube with transformer animations
    """
    def construct(self):
        # ALL SCENES IN ONE VIDEO - PERFECT FOR VIRAL CONTENT
        self.viral_hook_opening()
        self.simple_problem_reveal()
        self.coffee_shop_analogy()
        self.transformer_brain_animation()
        self.batch_size_drama_visual()
        self.floating_point_chaos()
        self.solution_revelation()
        self.viral_conclusion_cta()

    def viral_hook_opening(self):
        """VIRAL HOOK - 45 seconds - Get viewers hooked immediately!"""
        # Dramatic opening with effects
        explosion = Circle(radius=0.1, color=RED, fill_opacity=1)
        explosion.move_to([0, 0, 0])
        
        hook_text = Text(
            "🤯 AI IS LYING TO YOU!", 
            font_size=48, 
            color=RED,
            weight=BOLD
        )
        hook_text.move_to([0, 1.5, 0])
        
        # Explosive entrance
        self.play(
            explosion.animate.scale(50).set_opacity(0),
            Write(hook_text),
            run_time=3
        )
        self.wait(1)
        
        # Shocking statement - well spaced
        shock1 = Text(
            "Same question → Different answers!",
            font_size=32,
            color=YELLOW,
            weight=BOLD
        )
        shock1.move_to([0, 0.5, 0])
        
        self.play(Write(shock1), run_time=3)
        self.wait(1)
        
        # Example with clear spacing
        example = Text(
            "ChatGPT gives 80 DIFFERENT responses\nto the SAME question!",
            font_size=24,
            color=WHITE,
            line_spacing=1.8
        )
        example.move_to([0, -0.2, 0])  # Moved up to avoid overlap
        
        self.play(Write(example), run_time=3)
        self.wait(2)
        
        # Hook question - positioned at bottom with more space
        hook_question = Text(
            "How is this possible? 🤔\nStay tuned to find out!",
            font_size=20,
            color=GREEN,
            line_spacing=1.6
        )
        hook_question.move_to([0, -2.8, 0])  # Moved further down
        
        self.play(Write(hook_question), run_time=3)
        self.wait(3)
        self.clear()

    def simple_problem_reveal(self):
        """PROBLEM DEMONSTRATION - 60 seconds - Super clear examples"""
        # Title with perfect spacing
        title = Text("🔍 The Mystery Revealed", font_size=36, color=BLUE, weight=BOLD)
        title.move_to([0, 3.2, 0])
        self.play(Write(title), run_time=3)
        self.wait(1)
        
        # The experiment setup - well positioned
        experiment = Text(
            "🧪 EXPERIMENT: Richard Feynman Question",
            font_size=22,
            color=GREEN,
            weight=BOLD
        )
        experiment.move_to([0, 2.4, 0])
        self.play(Write(experiment), run_time=2)
        self.wait(1)
        
        # Question display - centered with space
        question = Text(
            '"Where was Richard Feynman born?"',
            font_size=18,
            color=YELLOW
        )
        question.move_to([0, 1.8, 0])
        self.play(Write(question), run_time=2)
        self.wait(1)
        
        # Single user scenario - left side, well spaced
        single_user_title = Text("👤 Single User", font_size=20, color=GREEN, weight=BOLD)
        single_user_title.move_to([-4, 1.0, 0])
        
        single_user_details = VGroup(
            Text("• Batch size: 1", font_size=14, color=WHITE),
            Text("• Temperature: 0", font_size=14, color=WHITE),
            Text("• Answer: 'Queens, NY'", font_size=14, color=GREEN),
            Text("• Consistent ✅", font_size=14, color=GREEN, weight=BOLD)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        single_user_details.move_to([-4, 0.2, 0])
        
        # Multiple users scenario - right side, well spaced
        multi_user_title = Text("👥 Multiple Users", font_size=20, color=RED, weight=BOLD)
        multi_user_title.move_to([4, 1.0, 0])
        
        multi_user_details = VGroup(
            Text("• Batch size: 32", font_size=14, color=WHITE),
            Text("• Temperature: 0", font_size=14, color=WHITE),
            Text("• Answer: 'New York City'", font_size=14, color=RED),
            Text("• Different! ❌", font_size=14, color=RED, weight=BOLD)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        multi_user_details.move_to([4, 0.2, 0])
        
        # Animate both scenarios
        self.play(Write(single_user_title), run_time=2)
        self.play(Write(single_user_details), run_time=3)
        self.wait(1)
        
        self.play(Write(multi_user_title), run_time=2)
        self.play(Write(multi_user_details), run_time=3)
        self.wait(2)
        
        # Shocking statistics - positioned at bottom with space
        stats = Text(
            "🤯 MIND-BLOWING RESULT:\n1000 identical requests → 80 different answers!",
            font_size=22,
            color=YELLOW,
            weight=BOLD,
            line_spacing=1.6
        )
        stats.move_to([0, -2.0, 0])
        
        self.play(Write(stats), run_time=4)
        self.wait(3)
        self.clear()

    def coffee_shop_analogy(self):
        """COFFEE SHOP ANALOGY - 90 seconds - Easiest explanation ever"""
        # Title with space
        title = Text("☕ Coffee Shop Analogy", font_size=32, color=ORANGE, weight=BOLD)
        title.move_to([0, 3.2, 0])
        self.play(Write(title), run_time=3)
        self.wait(1)
        
        # Setup explanation - positioned clearly
        setup = Text(
            "Imagine AI is like a coffee shop calculating bills...",
            font_size=20,
            color=WHITE
        )
        setup.move_to([0, 2.6, 0])
        self.play(Write(setup), run_time=3)
        self.wait(1)
        
        # Items - positioned high
        items_title = Text("📋 ORDER:", font_size=18, color=BLUE, weight=BOLD)
        items_title.move_to([0, 2.0, 0])
        
        items = Text("Coffee $3.00 + Pastry $2.50 + Tax $0.55", font_size=16, color=WHITE)
        items.move_to([0, 1.6, 0])
        
        self.play(Write(items_title), Write(items), run_time=3)
        self.wait(1)
        
        # Single customer calculation - left side with generous spacing
        single_title = Text("👤 ONE CUSTOMER", font_size=18, color=GREEN, weight=BOLD)
        single_title.move_to([-4.5, 1.0, 0])  # Moved up slightly
        
        single_calc = VGroup(
            Text("Step 1: $3.00 + $2.50 = $5.50", font_size=12, color=WHITE),
            Text("Step 2: $5.50 + $0.55 = $6.05", font_size=12, color=WHITE),
            Text("═══════════════════════", font_size=10, color=GRAY),
            Text("TOTAL: $6.05", font_size=14, color=GREEN, weight=BOLD)
        ).arrange(DOWN, buff=0.3)  # Increased spacing
        single_calc.move_to([-4.5, 0.0, 0])
        
        # Multiple customers calculation - right side with generous spacing
        multi_title = Text("👥 BUSY TIME", font_size=18, color=RED, weight=BOLD)
        multi_title.move_to([4.5, 1.0, 0])  # Moved up slightly
        
        multi_calc = VGroup(
            Text("Step 1: $2.50 + $0.55 = $3.05", font_size=12, color=WHITE),
            Text("Step 2: $3.00 + $3.05 = $6.05000001", font_size=12, color=WHITE),
            Text("═══════════════════════", font_size=10, color=GRAY),
            Text("TOTAL: $6.05000001", font_size=14, color=RED, weight=BOLD)
        ).arrange(DOWN, buff=0.3)  # Increased spacing
        multi_calc.move_to([4.5, 0.0, 0])
        
        # Show calculations with timing
        self.play(Write(single_title), run_time=2)
        self.play(Write(single_calc), run_time=4)
        self.wait(1)
        
        self.play(Write(multi_title), run_time=2)
        self.play(Write(multi_calc), run_time=4)
        self.wait(2)
        
        # Key insight - positioned much lower to avoid overlap
        insight = Text(
            "🎯 KEY INSIGHT: Different order = Different result!\nThis is EXACTLY what happens in AI!",
            font_size=20,
            color=YELLOW,
            weight=BOLD,
            line_spacing=1.8
        )
        insight.move_to([0, -2.8, 0])  # Moved much lower
        
        self.play(Write(insight), run_time=4)
        self.wait(3)
        self.clear()

    def transformer_brain_animation(self):
        """TRANSFORMER VISUALIZATION - 120 seconds - Beautiful animations"""
        # Title with perfect positioning
        title = Text("🧠 Inside the AI Brain", font_size=32, color=PURPLE, weight=BOLD)
        title.move_to([0, 3.2, 0])
        self.play(Write(title), run_time=3)
        self.wait(1)
        
        # Subtitle with space
        subtitle = Text("Transformer Neural Network in Action", font_size=18, color=WHITE)
        subtitle.move_to([0, 2.8, 0])
        self.play(Write(subtitle), run_time=2)
        self.wait(1)
        
        # Input tokens - positioned high with clear labels
        tokens_title = Text("📝 INPUT TOKENS:", font_size=16, color=BLUE, weight=BOLD)
        tokens_title.move_to([0, 2.2, 0])
        self.play(Write(tokens_title), run_time=2)
        
        # Create animated tokens
        token_boxes = VGroup()
        token_texts = ["Where", "was", "Feynman", "born?"]
        
        for i, text in enumerate(token_texts):
            # Token box
            box = RoundedRectangle(
                width=1.2, 
                height=0.6, 
                corner_radius=0.1,
                color=BLUE, 
                fill_opacity=0.3
            )
            box.move_to([i*1.5 - 2.25, 1.6, 0])
            
            # Token text
            label = Text(text, font_size=12, color=WHITE, weight=BOLD)
            label.move_to(box.get_center())
            
            token_group = VGroup(box, label)
            token_boxes.add(token_group)
        
        # Animate tokens appearing
        for token in token_boxes:
            self.play(FadeIn(token), run_time=0.8)
        self.wait(1)
        
        # Attention mechanism - positioned clearly with better spacing
        attention_title = Text("🎯 ATTENTION MECHANISM:", font_size=16, color=YELLOW, weight=BOLD)
        attention_title.move_to([0, 1.0, 0])  # Moved higher
        self.play(Write(attention_title), run_time=2)
        
        # Create attention connections
        attention_lines = VGroup()
        for i in range(len(token_texts)):
            for j in range(len(token_texts)):
                if i != j:
                    start_point = token_boxes[i][0].get_center() + DOWN * 0.3
                    end_point = token_boxes[j][0].get_center() + DOWN * 0.3
                    
                    line = Line(
                        start_point,
                        end_point,
                        color=YELLOW,
                        stroke_width=1.5
                    )
                    attention_lines.add(line)
        
        self.play(Create(attention_lines), run_time=3)
        self.wait(1)
        
        # Processing layers - well spaced with better positioning
        layer1 = RoundedRectangle(
            width=7, 
            height=0.8, 
            corner_radius=0.1,
            color=GREEN, 
            fill_opacity=0.2
        )
        layer1.move_to([0, 0.2, 0])  # Moved higher
        layer1_text = Text("LAYER 1: Self-Attention + Feed Forward", font_size=14, color=WHITE)
        layer1_text.move_to(layer1.get_center())
        
        layer2 = RoundedRectangle(
            width=7, 
            height=0.8, 
            corner_radius=0.1,
            color=ORANGE, 
            fill_opacity=0.2
        )
        layer2.move_to([0, -0.8, 0])  # Better spacing
        layer2_text = Text("LAYER 2: Self-Attention + Feed Forward", font_size=14, color=WHITE)
        layer2_text.move_to(layer2.get_center())
        
        # Animate layers
        self.play(Create(layer1), Write(layer1_text), run_time=3)
        self.wait(0.5)
        self.play(Create(layer2), Write(layer2_text), run_time=3)
        self.wait(1)
        
        # Output - positioned at bottom with clear space
        output_title = Text("📤 OUTPUT:", font_size=16, color=RED, weight=BOLD)
        output_title.move_to([0, -1.8, 0])  # Better spacing
        
        output_box = RoundedRectangle(
            width=4, 
            height=0.6, 
            corner_radius=0.1,
            color=RED, 
            fill_opacity=0.3
        )
        output_box.move_to([0, -2.4, 0])  # Better spacing
        output_text = Text("'Queens, New York'", font_size=16, color=WHITE, weight=BOLD)
        output_text.move_to(output_box.get_center())
        
        self.play(Write(output_title), run_time=2)
        self.play(Create(output_box), Write(output_text), run_time=3)
        self.wait(2)
        
        # Problem revelation - with dramatic effect and better spacing
        problem_text = Text(
            "⚠️ BUT... when batch size changes...",
            font_size=20,
            color=RED,
            weight=BOLD
        )
        problem_text.move_to([0, -3.2, 0])  # Better spacing
        
        self.play(Write(problem_text), run_time=3)
        self.wait(3)
        self.clear()

    def batch_size_drama_visual(self):
        """BATCH SIZE COMPARISON - 100 seconds - Side by side drama"""
        # Dramatic title
        title = Text("🎭 THE BATCH SIZE DRAMA", font_size=36, color=RED, weight=BOLD)
        title.move_to([0, 3.2, 0])
        self.play(Write(title), run_time=3)
        self.wait(1)
        
        # Setup explanation
        setup = Text("Same AI model, same question, different batch sizes...", font_size=18, color=WHITE)
        setup.move_to([0, 2.6, 0])
        self.play(Write(setup), run_time=3)
        self.wait(1)
        
        # Batch Size 1 - Left side with generous spacing
        batch1_title = Text("📱 BATCH SIZE = 1", font_size=20, color=GREEN, weight=BOLD)
        batch1_title.move_to([-4.5, 2.0, 0])
        
        # Single request visualization
        single_request = RoundedRectangle(
            width=2.5, 
            height=1.2, 
            corner_radius=0.1,
            color=GREEN, 
            fill_opacity=0.3
        )
        single_request.move_to([-4.5, 1.2, 0])
        single_text = Text("1 Request\nProcessing", font_size=14, color=WHITE, weight=BOLD)
        single_text.move_to(single_request.get_center())
        
        # Processing details for batch 1
        batch1_details = VGroup(
            Text("✅ Simple processing", font_size=12, color=WHITE),
            Text("✅ Fixed order", font_size=12, color=WHITE),
            Text("✅ Predictable math", font_size=12, color=GREEN),
            Text("✅ Same result every time", font_size=12, color=GREEN, weight=BOLD)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        batch1_details.move_to([-4.5, 0.2, 0])
        
        # Batch Size 32 - Right side with generous spacing
        batch32_title = Text("🏢 BATCH SIZE = 32", font_size=20, color=RED, weight=BOLD)
        batch32_title.move_to([4.5, 2.0, 0])
        
        # Multiple requests visualization
        multi_requests = VGroup()
        for i in range(8):  # Show 8 boxes to represent 32
            box = RoundedRectangle(
                width=0.6, 
                height=0.4, 
                corner_radius=0.05,
                color=RED, 
                fill_opacity=0.3
            )
            box.move_to([4.5 + (i%4-1.5)*0.8, 1.4 - (i//4)*0.6, 0])
            multi_requests.add(box)
        
        multi_label = Text("32 Requests\n(showing 8)", font_size=12, color=WHITE)
        multi_label.move_to([4.5, 0.8, 0])
        
        # Processing details for batch 32
        batch32_details = VGroup(
            Text("⚠️ Complex processing", font_size=12, color=WHITE),
            Text("⚠️ Variable order", font_size=12, color=WHITE),
            Text("❌ Unpredictable math", font_size=12, color=RED),
            Text("❌ Different results!", font_size=12, color=RED, weight=BOLD)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        batch32_details.move_to([4.5, 0.2, 0])
        
        # Animate both scenarios
        self.play(Write(batch1_title), run_time=2)
        self.play(Create(single_request), Write(single_text), run_time=3)
        self.play(Write(batch1_details), run_time=3)
        self.wait(1)
        
        self.play(Write(batch32_title), run_time=2)
        self.play(Create(multi_requests), Write(multi_label), run_time=3)
        self.play(Write(batch32_details), run_time=3)
        self.wait(2)
        
        # Results comparison - positioned at bottom with generous space from other elements
        vs_text = Text("VS", font_size=24, color=YELLOW, weight=BOLD)
        vs_text.move_to([0, -0.6, 0])  # Moved down to avoid overlap
        self.play(Write(vs_text), run_time=1)
        
        result1 = Text("Result: 'Queens, NY' ✅", font_size=16, color=GREEN, weight=BOLD)
        result1.move_to([-4.5, -1.4, 0])  # Moved down more
        
        result2 = Text("Result: 'New York City' ❌", font_size=16, color=RED, weight=BOLD)
        result2.move_to([4.5, -1.4, 0])  # Moved down more
        
        self.play(Write(result1), Write(result2), run_time=3)
        self.wait(2)
        
        # Shocking conclusion - positioned much lower
        conclusion = Text(
            "🤯 SAME INPUT → DIFFERENT OUTPUT!\nAll because of BATCH SIZE!",
            font_size=22,
            color=YELLOW,
            weight=BOLD,
            line_spacing=1.6
        )
        conclusion.move_to([0, -2.8, 0])  # Moved much lower to avoid overlap
        
        self.play(Write(conclusion), run_time=4)
        self.wait(3)
        self.clear()

    def floating_point_chaos(self):
        """FLOATING POINT EXPLANATION - 80 seconds - Visual math drama - NO OVERLAP"""
        # Dramatic title - positioned high
        title = Text("🎪 THE MATH CHAOS", font_size=36, color=PURPLE, weight=BOLD)
        title.move_to([0, 3.4, 0])
        self.play(Write(title), run_time=3)
        self.wait(1)
        
        # The math rule - positioned clearly with more space
        rule_title = Text("📐 MATH RULE:", font_size=18, color=BLUE, weight=BOLD)
        rule_title.move_to([0, 2.7, 0])
        
        math_rule = Text("(A + B) + C = A + (B + C)", font_size=22, color=GREEN)
        math_rule.move_to([0, 2.2, 0])
        
        self.play(Write(rule_title), Write(math_rule), run_time=3)
        self.wait(1)
        
        # Computer reality - with dramatic effect and more space
        reality_title = Text("💻 COMPUTER REALITY:", font_size=18, color=RED, weight=BOLD)
        reality_title.move_to([0, 1.5, 0])
        
        computer_rule = Text("(A + B) + C ≠ A + (B + C) 😱", font_size=22, color=RED)
        computer_rule.move_to([0, 1.0, 0])
        
        self.play(Write(reality_title), Write(computer_rule), run_time=3)
        self.wait(2)
        
        # Simple example title - positioned with clear space
        example_title = Text("🔢 SIMPLE EXAMPLE:", font_size=18, color=YELLOW, weight=BOLD)
        example_title.move_to([0, 0.3, 0])
        self.play(Write(example_title), run_time=2)
        self.wait(1)
        
        # Left calculation - moved further left and down
        left_title = Text("📊 ORDER 1:", font_size=16, color=GREEN, weight=BOLD)
        left_title.move_to([-5.0, -0.3, 0])
        
        left_calc = VGroup(
            Text("(0.1 + 0.2) + 0.3", font_size=14, color=WHITE),
            Text("= 0.3 + 0.3", font_size=14, color=WHITE),
            Text("= 0.30000000000000004", font_size=12, color=GREEN, weight=BOLD)
        ).arrange(DOWN, buff=0.35)
        left_calc.move_to([-5.0, -1.2, 0])
        
        # Right calculation - moved further right and down  
        right_title = Text("📊 ORDER 2:", font_size=16, color=RED, weight=BOLD)
        right_title.move_to([5.0, -0.3, 0])
        
        right_calc = VGroup(
            Text("0.1 + (0.2 + 0.3)", font_size=14, color=WHITE),
            Text("= 0.1 + 0.5", font_size=14, color=WHITE),
            Text("= 0.6000000000000001", font_size=12, color=RED, weight=BOLD)
        ).arrange(DOWN, buff=0.35)
        right_calc.move_to([5.0, -1.2, 0])
        
        # Animate calculations with clear separation
        self.play(Write(left_title), Write(right_title), run_time=2)
        self.wait(0.5)
        
        self.play(Write(left_calc), run_time=3)
        self.wait(1)
        self.play(Write(right_calc), run_time=3)
        self.wait(2)
        
        # Shocking revelation - positioned much lower to avoid overlap
        revelation = Text(
            "🤯 THIS IS WHY AI GIVES DIFFERENT ANSWERS!\nFloating-point math is not perfect!",
            font_size=20,
            color=YELLOW,
            weight=BOLD,
            line_spacing=1.8
        )
        revelation.move_to([0, -3.0, 0])
        
        self.play(Write(revelation), run_time=4)
        self.wait(3)
        self.clear()

    def solution_revelation(self):
        """SOLUTION SECTION - 180 seconds - Detailed batch-invariant explanation"""
        # Dramatic solution title
        title = Text("💡 THE SOLUTION REVEALED!", font_size=36, color=GOLD, weight=BOLD)
        title.move_to([0, 3.2, 0])
        
        # Add sparkle effects
        sparkles = VGroup()
        for i in range(15):
            sparkle = Star(outer_radius=0.1, color=YELLOW, fill_opacity=0.8)
            sparkle.move_to([
                np.random.uniform(-6, 6),
                np.random.uniform(-3, 3),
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
        
        # Solution concept
        solution_title = Text("🎯 BATCH-INVARIANT OPERATIONS", font_size=24, color=GREEN, weight=BOLD)
        solution_title.move_to([0, 2.4, 0])
        self.play(Write(solution_title), run_time=3)
        self.wait(1)
        
        # Key principle - clearly positioned
        principle = Text(
            "Force the SAME computation order\nregardless of batch size!",
            font_size=18,
            color=WHITE,
            line_spacing=1.6
        )
        principle.move_to([0, 1.8, 0])
        self.play(Write(principle), run_time=3)
        self.wait(2)
        self.clear()
        
        # Detailed explanation of batch-invariant operations
        self.detailed_batch_invariant_explanation()

    def detailed_batch_invariant_explanation(self):
        """Detailed batch-invariant operations with simple examples"""
        
        # Title for detailed explanation
        detail_title = Text("🔍 HOW BATCH-INVARIANT WORKS", font_size=28, color=PURPLE, weight=BOLD)
        detail_title.move_to([0, 3.2, 0])
        self.play(Write(detail_title), run_time=3)
        self.wait(1)
        
        # Simple analogy setup
        analogy_title = Text("🏭 Factory Assembly Line Analogy", font_size=20, color=BLUE, weight=BOLD)
        analogy_title.move_to([0, 2.6, 0])
        self.play(Write(analogy_title), run_time=2)
        self.wait(1)
        
        # Problem explanation
        problem_setup = Text("Problem: Different batch sizes = Different assembly orders", font_size=16, color=WHITE)
        problem_setup.move_to([0, 2.2, 0])
        self.play(Write(problem_setup), run_time=2)
        self.wait(1)
        
        # Before fix - chaotic assembly
        chaos_title = Text("❌ BEFORE FIX: Chaotic Assembly", font_size=18, color=RED, weight=BOLD)
        chaos_title.move_to([0, 1.6, 0])
        self.play(Write(chaos_title), run_time=2)
        
        chaos_example = VGroup(
            Text("📦 Small batch: Worker A → B → C → Package", font_size=14, color=WHITE),
            Text("🏢 Large batch: Workers work randomly!", font_size=14, color=WHITE),
            Text("   Sometimes: C → A → B → Package", font_size=12, color=RED),
            Text("   Sometimes: B → C → A → Package", font_size=12, color=RED),
            Text("   Result: Different products! 😱", font_size=14, color=RED, weight=BOLD)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        chaos_example.move_to([0, 0.8, 0])
        
        self.play(Write(chaos_example), run_time=5)
        self.wait(2)
        self.clear()
        
        # After fix - controlled assembly
        fix_title = Text("✅ AFTER FIX: Controlled Assembly", font_size=18, color=GREEN, weight=BOLD)
        fix_title.move_to([0, 2.8, 0])
        self.play(Write(fix_title), run_time=2)
        
        controlled_example = VGroup(
            Text("📋 RULE: Always follow A → B → C order!", font_size=16, color=GREEN, weight=BOLD),
            Text("", font_size=4),  # Spacer
            Text("📦 Small batch: A → B → C → Package", font_size=14, color=WHITE),
            Text("🏢 Large batch: STILL A → B → C → Package", font_size=14, color=WHITE),
            Text("", font_size=4),  # Spacer
            Text("🎯 Result: IDENTICAL products every time! ✅", font_size=14, color=GREEN, weight=BOLD)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        controlled_example.move_to([0, 1.8, 0])
        
        self.play(Write(controlled_example), run_time=5)
        self.wait(2)
        self.clear()
        
        # Specific AI operations
        ai_title = Text("🧠 THREE AI OPERATIONS THAT NEED FIXING", font_size=24, color=ORANGE, weight=BOLD)
        ai_title.move_to([0, 3.2, 0])
        self.play(Write(ai_title), run_time=3)
        self.wait(1)
        
        # Operation 1: RMSNorm
        self.explain_rmsnorm()
        self.clear()
        
        # Operation 2: MatMul
        self.explain_matmul()
        self.clear()
        
        # Operation 3: Attention
        self.explain_attention()
        self.clear()
        
        # Final summary
        self.batch_invariant_summary()

    def explain_rmsnorm(self):
        """Explain RMSNorm with simple example - NO OVERLAP"""
        op_title = Text("🔧 OPERATION 1: RMSNorm", font_size=24, color=BLUE, weight=BOLD)
        op_title.move_to([0, 3.4, 0])  # Moved higher
        self.play(Write(op_title), run_time=2)
        
        what_is = Text("What is RMSNorm? Normalizes data to prevent explosion", font_size=16, color=WHITE)
        what_is.move_to([0, 2.9, 0])  # Better spacing
        self.play(Write(what_is), run_time=2)
        self.wait(1)
        
        # Simple example
        example_title = Text("📊 Simple Example: Averaging Test Scores", font_size=18, color=GREEN, weight=BOLD)
        example_title.move_to([0, 2.3, 0])  # Better spacing
        self.play(Write(example_title), run_time=2)
        
        # Before - unpredictable order
        before_title = Text("❌ BEFORE: Unpredictable Order", font_size=16, color=RED, weight=BOLD)
        before_title.move_to([-4.5, 1.7, 0])  # Moved further apart
        
        before_calc = VGroup(
            Text("Batch 1: (85 + 90) ÷ 2 = 87.5", font_size=12, color=WHITE),
            Text("Batch 4: Random order!", font_size=12, color=WHITE),
            Text("Maybe: (90 + 85) ÷ 2 = 87.5000001", font_size=10, color=RED),
            Text("Different result! 😞", font_size=12, color=RED, weight=BOLD)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)  # Increased spacing
        before_calc.move_to([-4.5, 0.8, 0])
        
        # After - fixed order
        after_title = Text("✅ AFTER: Fixed Order", font_size=16, color=GREEN, weight=BOLD)
        after_title.move_to([4.5, 1.7, 0])  # Moved further apart
        
        after_calc = VGroup(
            Text("RULE: Always process left-to-right", font_size=12, color=GREEN, weight=BOLD),
            Text("Batch 1: (85 + 90) ÷ 2 = 87.5", font_size=12, color=WHITE),
            Text("Batch 4: (85 + 90) ÷ 2 = 87.5", font_size=12, color=WHITE),
            Text("Same result! 🎉", font_size=12, color=GREEN, weight=BOLD)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)  # Increased spacing
        after_calc.move_to([4.5, 0.8, 0])
        
        self.play(Write(before_title), Write(after_title), run_time=2)
        self.play(Write(before_calc), run_time=3)
        self.wait(1)
        self.play(Write(after_calc), run_time=3)
        self.wait(2)
        
        # Key insight - moved much lower
        insight = Text("🎯 Fix: Force data-parallel strategy (fixed order)", font_size=16, color=YELLOW, weight=BOLD)
        insight.move_to([0, -2.0, 0])  # Moved much lower to avoid overlap
        self.play(Write(insight), run_time=3)
        self.wait(2)

    def explain_matmul(self):
        """Explain MatMul with simple example - NO OVERLAP"""
        op_title = Text("🔧 OPERATION 2: Matrix Multiplication", font_size=24, color=ORANGE, weight=BOLD)
        op_title.move_to([0, 3.4, 0])  # Moved higher
        self.play(Write(op_title), run_time=2)
        
        what_is = Text("What is MatMul? Multiplies number grids (like spreadsheets)", font_size=16, color=WHITE)
        what_is.move_to([0, 2.9, 0])  # Better spacing
        self.play(Write(what_is), run_time=2)
        self.wait(1)
        
        # Simple visual example
        example_title = Text("📈 Simple Example: Sales Calculation", font_size=18, color=GREEN, weight=BOLD)
        example_title.move_to([0, 2.3, 0])  # Better spacing
        self.play(Write(example_title), run_time=2)
        
        # Matrix visualization
        matrix_a = VGroup(
            Text("Products: [Apples, Bananas]", font_size=12, color=BLUE),
            Text("Prices:   [  $2,    $3   ]", font_size=12, color=BLUE)
        ).arrange(DOWN, buff=0.3)  # Increased spacing
        matrix_a.move_to([-4.5, 1.7, 0])  # Better spacing
        
        matrix_b = VGroup(
            Text("Quantities:", font_size=12, color=GREEN),
            Text("[10 Apples ]", font_size=12, color=GREEN),
            Text("[5 Bananas ]", font_size=12, color=GREEN)
        ).arrange(DOWN, buff=0.3)  # Increased spacing
        matrix_b.move_to([0, 1.7, 0])  # Better spacing
        
        self.play(Write(matrix_a), Write(matrix_b), run_time=3)
        self.wait(1)
        
        # Problem with different orders
        problem_title = Text("⚠️ PROBLEM: Different calculation orders", font_size=16, color=RED, weight=BOLD)
        problem_title.move_to([0, 1.0, 0])  # Better spacing
        self.play(Write(problem_title), run_time=2)
        
        # Before - variable tile sizes
        before_calc = VGroup(
            Text("❌ Small batch: Calculate all at once", font_size=12, color=WHITE),
            Text("   $2×10 + $3×5 = $35.00", font_size=12, color=WHITE),
            Text("❌ Large batch: Split into tiles!", font_size=12, color=WHITE),
            Text("   Tile 1: $2×10 = $20.0000001", font_size=10, color=RED),
            Text("   Tile 2: $3×5  = $14.9999999", font_size=10, color=RED),
            Text("   Total: $35.0000000 ≠ $35.00", font_size=12, color=RED, weight=BOLD)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)  # Increased spacing
        before_calc.move_to([0, 0.1, 0])  # Better spacing
        
        self.play(Write(before_calc), run_time=5)
        self.wait(2)
        
        # Solution - moved much lower
        solution = Text("✅ SOLUTION: Fixed tile sizes, no split-K reduction", font_size=16, color=GREEN, weight=BOLD)
        solution.move_to([0, -1.6, 0])  # Moved much lower
        self.play(Write(solution), run_time=3)
        self.wait(2)

    def explain_attention(self):
        """Explain Attention with simple example - NO OVERLAP"""
        op_title = Text("🔧 OPERATION 3: Attention Mechanism", font_size=24, color=PURPLE, weight=BOLD)
        op_title.move_to([0, 3.4, 0])  # Moved higher
        self.play(Write(op_title), run_time=2)
        
        what_is = Text("What is Attention? Decides which words are important", font_size=16, color=WHITE)
        what_is.move_to([0, 2.9, 0])  # Better spacing
        self.play(Write(what_is), run_time=2)
        self.wait(1)
        
        # Simple example
        example_title = Text("👀 Simple Example: Reading a Sentence", font_size=18, color=GREEN, weight=BOLD)
        example_title.move_to([0, 2.3, 0])  # Better spacing
        self.play(Write(example_title), run_time=2)
        
        # Sentence example
        sentence = Text('"The cat sat on the mat"', font_size=16, color=YELLOW)
        sentence.move_to([0, 1.9, 0])  # Better spacing
        self.play(Write(sentence), run_time=2)
        self.wait(1)
        
        # Attention scores
        attention_title = Text("🎯 Attention Scores (which words matter most):", font_size=14, color=BLUE)
        attention_title.move_to([0, 1.5, 0])  # Better spacing
        self.play(Write(attention_title), run_time=2)
        
        # Problem with different batch sizes
        problem_desc = Text("⚠️ PROBLEM: Batch size changes calculation order", font_size=16, color=RED, weight=BOLD)
        problem_desc.move_to([0, 1.1, 0])  # Better spacing
        self.play(Write(problem_desc), run_time=2)
        
        # Before - variable split
        before_example = VGroup(
            Text("❌ Batch 1: Process all words together", font_size=12, color=WHITE),
            Text("   'cat' gets attention score: 0.85", font_size=12, color=WHITE),
            Text("❌ Batch 32: Split words into groups!", font_size=12, color=WHITE),
            Text("   Group 1: 'cat' gets score: 0.8500001", font_size=10, color=RED),
            Text("   Different score = Different meaning! 😱", font_size=12, color=RED, weight=BOLD)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)  # Increased spacing
        before_example.move_to([0, 0.1, 0])
        
        self.play(Write(before_example), run_time=5)
        self.wait(2)
        
        # Solution - moved much lower
        solution = Text("✅ SOLUTION: Fixed split-size, not split-count", font_size=16, color=GREEN, weight=BOLD)
        solution.move_to([0, -1.6, 0])  # Moved much lower
        self.play(Write(solution), run_time=3)
        
        explanation = Text("Always split words the same way, regardless of batch size", font_size=14, color=GREEN)
        explanation.move_to([0, -2.0, 0])  # Moved much lower
        self.play(Write(explanation), run_time=3)
        self.wait(2)

    def batch_invariant_summary(self):
        """Final summary of batch-invariant operations"""
        # Final summary title
        summary_title = Text("🎯 BATCH-INVARIANT SUMMARY", font_size=28, color=GOLD, weight=BOLD)
        summary_title.move_to([0, 3.2, 0])
        self.play(Write(summary_title), run_time=3)
        self.wait(1)
        
        # Key principle
        principle = Text("🔑 KEY PRINCIPLE:", font_size=20, color=BLUE, weight=BOLD)
        principle.move_to([0, 2.8, 0])  # Better spacing
        self.play(Write(principle), run_time=2)
        
        principle_text = Text(
            "Same computation order = Same results\nregardless of batch size!",
            font_size=18,
            color=WHITE,
            line_spacing=1.6
        )
        principle_text.move_to([0, 2.3, 0])  # Better spacing
        self.play(Write(principle_text), run_time=3)
        self.wait(1)
        
        # The three fixes
        fixes_title = Text("🛠️ THE THREE FIXES:", font_size=18, color=GREEN, weight=BOLD)
        fixes_title.move_to([0, 1.6, 0])  # Better spacing
        self.play(Write(fixes_title), run_time=2)
        
        fix1 = Text("1. 📊 RMSNorm: Force left-to-right processing", font_size=14, color=BLUE)
        fix1.move_to([0, 1.1, 0])  # Better spacing
        
        fix2 = Text("2. 📈 MatMul: Fixed tile sizes, no random splits", font_size=14, color=ORANGE)
        fix2.move_to([0, 0.7, 0])  # Better spacing
        
        fix3 = Text("3. 👀 Attention: Fixed word grouping strategy", font_size=14, color=PURPLE)
        fix3.move_to([0, 0.3, 0])  # Better spacing
        
        for fix in [fix1, fix2, fix3]:
            self.play(Write(fix), run_time=2)
            self.wait(0.5)
        
        # Trade-off - moved lower
        tradeoff_title = Text("⚖️ THE TRADE-OFF:", font_size=18, color=YELLOW, weight=BOLD)
        tradeoff_title.move_to([0, -0.4, 0])  # Moved lower
        self.play(Write(tradeoff_title), run_time=2)
        
        tradeoff = Text(
            "💰 Cost: 20% slower\n🎯 Benefit: 100% reproducible results!",
            font_size=16,
            color=YELLOW,
            line_spacing=1.6
        )
        tradeoff.move_to([0, -1.0, 0])  # Moved lower
        self.play(Write(tradeoff), run_time=3)
        
        # Final impact - moved much lower
        impact = Text(
            "🚀 IMPACT: Scientific reproducibility restored!",
            font_size=18,
            color=GREEN,
            weight=BOLD
        )
        impact.move_to([0, -1.8, 0])  # Moved much lower
        self.play(Write(impact), run_time=3)
        self.wait(3)
        self.clear()

    def viral_conclusion_cta(self):
        """VIRAL CONCLUSION - 60 seconds - Subscribe and engage!"""
        # Mind-blown finale
        finale_title = Text(
            "🤯 MIND = BLOWN!",
            font_size=42,
            color=RED,
            weight=BOLD
        )
        finale_title.move_to([0, 2.8, 0])
        
        self.play(Write(finale_title), run_time=4)
        self.wait(2)
        
        # Key takeaways - well spaced
        takeaway1 = Text("🎯 AI isn't random - it's just inconsistent!", font_size=18, color=GREEN, weight=BOLD)
        takeaway1.move_to([0, 2.0, 0])
        
        takeaway2 = Text("⚡ Batch size changes math calculation order", font_size=18, color=BLUE, weight=BOLD)
        takeaway2.move_to([0, 1.5, 0])
        
        takeaway3 = Text("🔧 Smart programming can fix this!", font_size=18, color=PURPLE, weight=BOLD)
        takeaway3.move_to([0, 1.0, 0])
        
        for takeaway in [takeaway1, takeaway2, takeaway3]:
            self.play(Write(takeaway), run_time=3)
            self.wait(1)
        
        # Engagement CTAs - positioned clearly
        engage_title = Text("💬 TELL US:", font_size=20, color=YELLOW, weight=BOLD)
        engage_title.move_to([0, 0.2, 0])
        
        engage_text = Text(
            "Which part shocked you most?\nComment below! 👇",
            font_size=16,
            color=WHITE,
            line_spacing=1.6
        )
        engage_text.move_to([0, -0.4, 0])
        
        self.play(Write(engage_title), Write(engage_text), run_time=3)
        self.wait(2)
        
        # Subscribe call-to-action - at bottom
        subscribe_cta = Text(
            "🔔 SUBSCRIBE for more AI secrets!\n👍 LIKE if this blew your mind!\n📤 SHARE with friends!",
            font_size=18,
            color=RED,
            weight=BOLD,
            line_spacing=1.8
        )
        subscribe_cta.move_to([0, -2.0, 0])
        
        self.play(Write(subscribe_cta), run_time=4)
        self.wait(3)
        
        # Final sparkle effect
        final_sparkles = VGroup()
        for i in range(25):
            sparkle = Star(outer_radius=0.12, color=GOLD, fill_opacity=0.9)
            sparkle.move_to([
                np.random.uniform(-7, 7),
                np.random.uniform(-4, 4),
                0
            ])
            final_sparkles.add(sparkle)
        
        self.play(FadeIn(final_sparkles), run_time=2)
        self.wait(3)
        
        # Fade out everything
        self.play(FadeOut(Group(*self.mobjects)), run_time=3)

# TOTAL VIDEO LENGTH: ~13 minutes
# PERFECT for YouTube algorithm
# ALL SCENES COMBINED with ZERO text overlap
# DETAILED batch-invariant explanation with simple examples
# VIRAL-READY with hooks, simple examples, and strong CTAs!