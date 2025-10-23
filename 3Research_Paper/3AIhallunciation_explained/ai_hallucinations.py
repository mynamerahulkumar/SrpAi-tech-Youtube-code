"""
AI Hallucinations Explained - Manim Animation Script
====================================================

A comprehensive 6-8 minute educational video about AI hallucinations
optimized for viral potential on YouTube.

Author: Created for YouTube educational content
Duration: 6-8 minutes
Resolution: 1920x1080 @ 60fps
"""

from manim import *
import numpy as np

# Configuration for high quality output
config.frame_width = 16
config.frame_height = 9
config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 60

class AIHallucinationVideo(Scene):
    """Main scene containing all video content"""
    
    def construct(self):
        # Set dark background for better contrast
        self.camera.background_color = "#0F0F0F"
        
        # Progress tracking - Updated for mathematical scenes
        total_scenes = 9  # Added 3 new mathematical scenes
        current_scene = 0
        
        # Scene 1: Hook & Introduction (1 minute)
        self.scene_1_hook_introduction()
        current_scene += 1
        self.show_progress(current_scene, total_scenes)
        
        # Scene 2: Real Examples (1.5 minutes)
        self.scene_2_real_examples()
        current_scene += 1
        self.show_progress(current_scene, total_scenes)
        
        # Scene 3: Human Analogy (1 minute)
        self.scene_3_human_analogy()
        current_scene += 1
        self.show_progress(current_scene, total_scenes)
        
        # Scene 4: How AI Works (2 minutes)
        self.scene_4_how_ai_works()
        current_scene += 1
        self.show_progress(current_scene, total_scenes)
        
        # NEW Scene 5: Mathematical Foundation - Probability (2 minutes)
        self.scene_5_mathematical_foundation()
        current_scene += 1
        self.show_progress(current_scene, total_scenes)
        
        # NEW Scene 6: Transformer Attention Mechanism (2 minutes)
        self.scene_6_transformer_attention()
        current_scene += 1
        self.show_progress(current_scene, total_scenes)
        
        # NEW Scene 7: Error Accumulation Math (1.5 minutes)
        self.scene_7_error_accumulation()
        current_scene += 1
        self.show_progress(current_scene, total_scenes)
        
        # Scene 8: Why Hallucinations Happen (2 minutes) - Renamed
        self.scene_8_why_hallucinations()
        current_scene += 1
        self.show_progress(current_scene, total_scenes)
        
        # Scene 9: Impact & Solutions (1.5 minutes) - Renamed
        self.scene_9_impact_solutions()
        current_scene += 1
        self.show_progress(current_scene, total_scenes)
        
        # Final call to action
        self.final_call_to_action()
    
    def show_progress(self, current: int, total: int):
        """Show progress bar between scenes"""
        progress_bar = Rectangle(width=12, height=0.3, color=DARK_GRAY, fill_opacity=1)
        progress_fill = Rectangle(
            width=12 * (current / total), 
            height=0.3, 
            color=BLUE, 
            fill_opacity=1
        ).align_to(progress_bar, LEFT)
        
        progress_group = VGroup(progress_bar, progress_fill).to_edge(DOWN, buff=0.5)
        
        self.play(FadeIn(progress_group))
        self.wait(0.5)
        self.play(FadeOut(progress_group))
    
    def scene_1_hook_introduction(self):
        """Scene 1: Hook & Introduction (1 minute)"""
        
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
        
        # Clear for next part
        self.play(FadeOut(VGroup(chatgpt_box, header, chatgpt_text, question, answer, confident_indicator, wrong_marker)))
        
        # 2. Hook question
        hook_question = Text(
            "Why does AI lie so confidently?", 
            font_size=48, color=YELLOW, weight=BOLD
        )
        self.play(Write(hook_question))
        self.wait(2)
        self.play(FadeOut(hook_question))
        
        # 3. AI Brain with question marks
        brain = Circle(radius=2, color=BLUE, fill_opacity=0.3)
        
        # Neural network pattern inside brain
        neurons = []
        for i in range(15):
            x = np.random.uniform(-1.5, 1.5)
            y = np.random.uniform(-1.5, 1.5)
            if x**2 + y**2 <= 2.25:  # Inside circle
                neuron = Dot(point=[x, y, 0], color=WHITE, radius=0.05)
                neurons.append(neuron)
        
        # Connections between neurons
        connections = []
        for i in range(min(20, len(neurons)-1)):
            start = neurons[i]
            end = neurons[i+1]
            line = Line(start.get_center(), end.get_center(), color=BLUE, stroke_width=1)
            connections.append(line)
        
        brain_group = VGroup(brain, *neurons, *connections)
        
        # Question marks floating around
        question_marks = []
        for i in range(8):
            angle = i * PI / 4
            x = 3 * np.cos(angle)
            y = 3 * np.sin(angle)
            qm = Text("?", font_size=36, color=YELLOW).move_to([x, y, 0])
            question_marks.append(qm)
        
        self.play(FadeIn(brain_group))
        self.wait(0.5)
        
        # Animate question marks appearing
        for qm in question_marks:
            self.play(FadeIn(qm), run_time=0.2)
        
        self.wait(2)
        
        # Clear brain
        self.play(FadeOut(VGroup(brain_group, *question_marks)))
        
        # 4. Simple definition
        definition_title = Text(
            "AI Hallucination =", 
            font_size=44, color=WHITE
        ).shift(UP*1)
        
        confident_part = Text(
            "Confident", 
            font_size=44, color=GREEN, weight=BOLD
        ).shift(LEFT*1.5)
        
        plus_sign = Text(
            "+", 
            font_size=44, color=WHITE
        )
        
        wrong_part = Text(
            "Wrong", 
            font_size=44, color=RED, weight=BOLD
        ).shift(RIGHT*1.5)
        
        definition_group = VGroup(confident_part, plus_sign, wrong_part).shift(DOWN*1)
        
        self.play(Write(definition_title))
        self.wait(1)
        self.play(Write(confident_part))
        self.wait(0.5)
        self.play(Write(plus_sign))
        self.wait(0.5)
        self.play(Write(wrong_part))
        self.wait(3)
        
        # Clear scene
        self.play(FadeOut(VGroup(definition_title, definition_group)))
        self.wait(0.5)
    
    def scene_2_real_examples(self):
        """Scene 2: Real Examples (1.5 minutes)"""
        
        # Title
        title = Text(
            "Famous AI Hallucination Examples", 
            font_size=40, color=YELLOW, weight=BOLD
        ).to_edge(UP)
        self.play(Write(title))
        self.wait(1)
        
        examples = [
            {
                "title": "Pizza Recipe with Glue",
                "description": "Google AI suggested adding glue\nto make cheese stick better",
                "color": RED
            },
            {
                "title": "Eating Rocks Daily",
                "description": "AI recommended eating\n1-2 small rocks per day",
                "color": ORANGE
            },
            {
                "title": "Fake Legal Cases",
                "description": "Lawyers fined for citing\nnon-existent court cases",
                "color": PURPLE
            },
            {
                "title": "Walking on Water",
                "description": "AI claimed you can walk\nacross the English Channel",
                "color": BLUE
            }
        ]
        
        for i, example in enumerate(examples):
            # Clear previous example
            if i > 0:
                self.play(FadeOut(example_group))
            
            # Create example visualization
            example_box = RoundedRectangle(
                width=8, height=4, corner_radius=0.3,
                color=example["color"], fill_opacity=0.2, stroke_width=3
            )
            
            example_title = Text(
                example["title"], 
                font_size=36, color=example["color"], weight=BOLD
            ).shift(UP*1)
            
            example_desc = Text(
                example["description"], 
                font_size=24, color=WHITE
            ).shift(DOWN*0.5)
            
            # Special animations for each example
            if i == 0:  # Pizza with glue
                pizza = Circle(radius=0.8, color=YELLOW, fill_opacity=0.8).shift(DOWN*2.2)
                glue_bottle = Rectangle(width=0.3, height=0.8, color=WHITE, fill_opacity=1).shift(DOWN*1.8)
                glue_label = Text("GLUE", font_size=12, color=BLACK).move_to(glue_bottle)
                special_anim = VGroup(pizza, glue_bottle, glue_label)
                
            elif i == 1:  # Eating rocks
                person = Circle(radius=0.5, color=ORANGE, fill_opacity=0.8).shift(LEFT*1 + DOWN*2)
                rocks = VGroup(*[
                    Circle(radius=0.15, color=GRAY, fill_opacity=0.8) 
                    for _ in range(3)
                ]).arrange(RIGHT).shift(RIGHT*1 + DOWN*2)
                special_anim = VGroup(person, rocks)
                
            elif i == 2:  # Fake cases
                courthouse = Rectangle(width=2, height=1.5, color=GRAY, fill_opacity=0.8).shift(DOWN*2)
                files = VGroup(*[
                    Rectangle(width=0.3, height=0.5, color=WHITE, fill_opacity=0.8) 
                    for _ in range(3)
                ]).arrange(RIGHT).shift(DOWN*1.5)
                special_anim = VGroup(courthouse, files)
                
            else:  # Walking on water
                person = Circle(radius=0.3, color=BLUE, fill_opacity=0.8).shift(LEFT*2 + DOWN*2)
                water = Rectangle(width=6, height=0.5, color=BLUE, fill_opacity=0.5).shift(DOWN*2.5)
                waves = VGroup(*[
                    Line(ORIGIN, UP*0.2, color=BLUE).shift(RIGHT*i*0.5 + DOWN*2.3) 
                    for i in range(12)
                ])
                special_anim = VGroup(person, water, waves)
            
            example_group = VGroup(example_box, example_title, example_desc, special_anim)
            
            self.play(FadeIn(example_group))
            
            # Animate the special element
            if i == 0:  # Glue pouring
                self.play(Rotate(glue_bottle, PI/4))
            elif i == 1:  # Rocks moving to person
                self.play(rocks.animate.move_to(person.get_center()))
            elif i == 2:  # Files disappearing
                self.play(FadeOut(files))
                self.play(FadeIn(files))
            else:  # Person walking on water
                self.play(person.animate.shift(RIGHT*4))
            
            self.wait(2)
        
        # Clear last example and title
        self.play(FadeOut(VGroup(example_group, title)))
        self.wait(0.5)
    
    def scene_3_human_analogy(self):
        """Scene 3: Human Analogy (1 minute)"""
        
        # Transition text
        transition = Text(
            "But wait... Humans do this too!", 
            font_size=40, color=YELLOW
        )
        self.play(Write(transition))
        self.wait(2)
        self.play(FadeOut(transition))
        
        # Cloud with face
        cloud = Ellipse(width=4, height=2, color=WHITE, fill_opacity=0.8)
        
        # Face in cloud
        left_eye = Dot(point=[-0.5, 0.2, 0], color=BLACK, radius=0.1)
        right_eye = Dot(point=[0.5, 0.2, 0], color=BLACK, radius=0.1)
        mouth = Arc(radius=0.3, start_angle=PI, angle=PI, color=BLACK, stroke_width=3).shift(DOWN*0.3)
        
        face = VGroup(left_eye, right_eye, mouth)
        cloud_with_face = VGroup(cloud, face).shift(UP*1)
        
        # Human brain
        brain_outline = Circle(radius=1.5, color=PINK, fill_opacity=0.3).shift(DOWN*1.5)
        brain_text = Text("Human Brain", font_size=20, color=WHITE).move_to(brain_outline)
        
        # Arrow from brain to cloud
        arrow = Arrow(brain_outline.get_top(), cloud_with_face.get_bottom(), color=YELLOW)
        
        # Labels
        cloud_label = Text("\"I see a face!\"", font_size=24, color=YELLOW).shift(UP*2.5)
        brain_label = Text("Pattern Recognition", font_size=20, color=PINK).shift(DOWN*3)
        
        # Build the scene
        self.play(FadeIn(cloud))
        self.wait(1)
        
        self.play(FadeIn(brain_outline), Write(brain_text))
        self.wait(0.5)
        
        self.play(GrowArrow(arrow))
        self.play(FadeIn(face))
        self.play(Write(cloud_label))
        self.wait(1)
        
        self.play(Write(brain_label))
        self.wait(2)
        
        # Clear human example
        human_group = VGroup(cloud_with_face, brain_outline, brain_text, arrow, cloud_label, brain_label)
        self.play(FadeOut(human_group))
        
        # Comparison text
        comparison = Text(
            "Humans see patterns that aren't there...", 
            font_size=36, color=WHITE
        ).shift(UP*0.5)
        
        so_does_ai = Text(
            "So does AI", 
            font_size=36, color=YELLOW, weight=BOLD
        ).shift(DOWN*0.5)
        
        self.play(Write(comparison))
        self.wait(1.5)
        self.play(Write(so_does_ai))
        self.wait(2)
        
        # Transition
        but_different = Text(
            "But AI does it differently...", 
            font_size=40, color=RED, weight=BOLD
        ).shift(DOWN*1.5)
        
        self.play(Write(but_different))
        self.wait(2)
        
        # Clear scene
        self.play(FadeOut(VGroup(comparison, so_does_ai, but_different)))
        self.wait(0.5)
    
    def scene_4_how_ai_works(self):
        """Scene 4: How AI Works (2 minutes)"""
        
        # Title
        title = Text(
            "How AI Really Works", 
            font_size=44, color=YELLOW, weight=BOLD
        ).to_edge(UP)
        self.play(Write(title))
        self.wait(1)
        
        # 1. AI as prediction machine
        prediction_text = Text(
            "AI = Pattern Prediction Machine", 
            font_size=36, color=WHITE
        )
        self.play(Write(prediction_text))
        self.wait(2)
        self.play(FadeOut(prediction_text))
        
        # 2. Word prediction example
        sentence_start = Text(
            "The cat sat on the ___", 
            font_size=32, color=WHITE
        ).shift(UP*1)
        
        self.play(Write(sentence_start))
        self.wait(1)
        
        # Show AI thinking
        thinking_dots = Text("...", font_size=40, color=YELLOW).shift(DOWN*0.5)
        self.play(Write(thinking_dots))
        
        # Animate thinking
        for _ in range(3):
            self.play(thinking_dots.animate.set_opacity(0.3), run_time=0.5)
            self.play(thinking_dots.animate.set_opacity(1), run_time=0.5)
        
        self.play(FadeOut(thinking_dots))
        
        # Show prediction
        prediction = Text("mat", font_size=32, color=GREEN, weight=BOLD).shift(DOWN*0.5)
        self.play(Write(prediction))
        self.wait(2)
        
        # Clear example
        self.play(FadeOut(VGroup(sentence_start, prediction)))
        
        # 3. Training data visualization
        data_title = Text(
            "Training Data = River of Text", 
            font_size=32, color=WHITE
        ).shift(UP*2)
        
        self.play(Write(data_title))
        
        # Create flowing text river
        text_pieces = [
            "The quick brown fox", "jumps over lazy dog", 
            "Machine learning is", "artificial intelligence",
            "Neural networks process", "Natural language text",
            "Deep learning algorithms", "Pattern recognition"
        ]
        
        # Create text objects moving from right to left
        flowing_texts = []
        for i, text in enumerate(text_pieces):
            text_obj = Text(text, font_size=18, color=BLUE).shift(RIGHT*8 + UP*(1-i*0.3))
            flowing_texts.append(text_obj)
        
        # Animate flowing text
        for text_obj in flowing_texts:
            self.add(text_obj)
        
        # Move all texts from right to left
        self.play(
            *[text.animate.shift(LEFT*16) for text in flowing_texts],
            run_time=3
        )
        
        # Remove texts
        for text_obj in flowing_texts:
            self.remove(text_obj)
        
        self.wait(1)
        
        # 4. Pattern formation
        pattern_text = Text(
            "AI Learns Statistical Patterns", 
            font_size=32, color=WHITE
        ).shift(DOWN*1)
        
        self.play(Write(pattern_text))
        
        # Visualize patterns as connections
        dots = []
        for i in range(12):
            angle = i * PI / 6
            x = 2 * np.cos(angle)
            y = 2 * np.sin(angle)
            dot = Dot(point=[x, y, 0], color=YELLOW, radius=0.08)
            dots.append(dot)
        
        # Create connections between dots
        connections = []
        for i in range(len(dots)):
            for j in range(i+1, len(dots)):
                if np.random.random() < 0.3:  # 30% chance of connection
                    line = Line(dots[i].get_center(), dots[j].get_center(), 
                              color=BLUE, stroke_width=1, stroke_opacity=0.6)
                    connections.append(line)
        
        pattern_network = VGroup(*dots, *connections).shift(DOWN*2)
        
        self.play(FadeIn(pattern_network))
        self.wait(2)
        
        # 5. Key insight
        insight = Text(
            "AI doesn't think - it predicts what comes next", 
            font_size=36, color=RED, weight=BOLD
        ).shift(DOWN*3.5)
        
        self.play(Write(insight))
        self.wait(3)
        
        # Clear scene
        self.play(FadeOut(VGroup(title, data_title, pattern_text, pattern_network, insight)))
        self.wait(0.5)
    
    def scene_5_mathematical_foundation(self):
        """NEW Scene 5: Mathematical Foundation - Probability (2 minutes)"""
        
        # Title
        title = Text(
            "The Mathematics Behind AI Hallucinations", 
            font_size=40, color=YELLOW, weight=BOLD
        ).to_edge(UP)
        self.play(Write(title))
        self.wait(1)
        
        # Subtitle
        subtitle = Text(
            "Probability Distributions & Entropy", 
            font_size=32, color=WHITE
        ).shift(UP*2)
        self.play(Write(subtitle))
        self.wait(1)
        
        # Clear title/subtitle
        self.play(FadeOut(VGroup(title, subtitle)))
        
        # Part 1: Confident Prediction Example
        confident_title = Text(
            "When AI is Confident (Knows Facts)", 
            font_size=28, color=GREEN, weight=BOLD
        ).shift(UP*3)
        self.play(Write(confident_title))
        
        # Question
        question1 = Text(
            "What is the capital of France?", 
            font_size=24, color=WHITE
        ).shift(UP*2)
        self.play(Write(question1))
        
        # Probability distribution for confident answer
        prob_bars_confident = VGroup()
        paris_prob = Rectangle(width=4, height=0.5, color=GREEN, fill_opacity=0.8)
        paris_label = Text("Paris: 96%", font_size=16, color=WHITE).next_to(paris_prob, RIGHT)
        other_prob = Rectangle(width=0.2, height=0.5, color=RED, fill_opacity=0.8).next_to(paris_prob, DOWN, buff=0.1)
        other_label = Text("Others: 1% each", font_size=16, color=WHITE).next_to(other_prob, RIGHT)
        
        prob_bars_confident.add(paris_prob, paris_label, other_prob, other_label).shift(UP*0.5)
        
        self.play(FadeIn(prob_bars_confident))
        self.wait(1)
        
        # Low entropy text
        entropy_low = Text("Low Entropy = Low Uncertainty = Reliable", 
                          font_size=20, color=GREEN).shift(DOWN*0.5)
        self.play(Write(entropy_low))
        self.wait(2)
        
        # Clear confident example
        self.play(FadeOut(VGroup(confident_title, question1, prob_bars_confident, entropy_low)))
        
        # Part 2: Uncertain Prediction Example
        uncertain_title = Text(
            "When AI is Uncertain (Fictional/Unknown)", 
            font_size=28, color=RED, weight=BOLD
        ).shift(UP*3)
        self.play(Write(uncertain_title))
        
        # Question about fiction
        question2 = Text(
            "What is the capital of Atlantis?", 
            font_size=24, color=WHITE
        ).shift(UP*2)
        self.play(Write(question2))
        
        # Probability distribution for uncertain answer
        prob_bars_uncertain = VGroup()
        
        # Multiple similar probabilities
        answers = ["Poseidonia: 23%", "Aquatica: 19%", "Oceanis: 21%", "Others: 37%"]
        colors = [YELLOW, ORANGE, PURPLE, GRAY]
        
        for i, (answer, color) in enumerate(zip(answers, colors)):
            if i < 3:
                width = 1.0 + i * 0.1  # Slightly different widths
            else:
                width = 1.5
            bar = Rectangle(width=width, height=0.4, color=color, fill_opacity=0.8)
            label = Text(answer, font_size=14, color=WHITE).next_to(bar, RIGHT)
            bar_group = VGroup(bar, label).shift(UP*(1 - i*0.6))
            prob_bars_uncertain.add(bar_group)
        
        self.play(FadeIn(prob_bars_uncertain))
        self.wait(1)
        
        # High entropy text
        entropy_high = Text("High Entropy = High Uncertainty = Hallucination Risk", 
                           font_size=20, color=RED).shift(DOWN*1.5)
        self.play(Write(entropy_high))
        self.wait(2)
        
        # Show entropy formula (using Text instead of MathTex for compatibility)
        formula_title = Text("Entropy Formula:", font_size=24, color=YELLOW).shift(DOWN*2.5)
        entropy_formula = Text(
            "H = -∑ P(xi) × log P(xi)",
            font_size=28, color=WHITE
        ).shift(DOWN*3.2)
        
        self.play(Write(formula_title))
        self.play(Write(entropy_formula))
        self.wait(3)
        
        # Clear scene
        self.play(FadeOut(VGroup(uncertain_title, question2, prob_bars_uncertain, 
                                entropy_high, formula_title, entropy_formula)))
        self.wait(0.5)
    
    def scene_6_transformer_attention(self):
        """NEW Scene 6: Transformer Attention Mechanism (2 minutes)"""
        
        # Title
        title = Text(
            "How Transformer Attention Creates Hallucinations", 
            font_size=36, color=YELLOW, weight=BOLD
        ).to_edge(UP)
        self.play(Write(title))
        self.wait(1)
        
        # Show attention formula (using Text instead of MathTex)
        formula_title = Text("Attention Mechanism Formula:", font_size=24, color=WHITE).shift(UP*2)
        attention_formula = Text(
            "Attention(Q,K,V) = softmax(QK^T/√dk) × V",
            font_size=24, color=WHITE
        ).shift(UP*1.3)
        
        self.play(Write(formula_title))
        self.play(Write(attention_formula))
        self.wait(2)
        
        # Clear formula temporarily
        self.play(FadeOut(VGroup(formula_title, attention_formula)))
        
        # Show the problem step by step
        problem_title = Text(
            "The Attention Trap Example", 
            font_size=32, color=RED, weight=BOLD
        ).shift(UP*2.5)
        self.play(Write(problem_title))
        
        # Step 1: Query
        step1 = Text(
            "1. Query: 'What is the capital of Atlantis?'", 
            font_size=24, color=WHITE
        ).shift(UP*1.5)
        self.play(Write(step1))
        self.wait(1)
        
        # Step 2: Attention identifies key entity
        step2 = Text(
            "2. Attention correctly identifies 'Atlantis' as key entity", 
            font_size=24, color=GREEN
        ).shift(UP*0.5)
        self.play(Write(step2))
        self.wait(1)
        
        # Step 3: Pattern search
        step3 = Text(
            "3. Searches for patterns: 'capital of [country]' → '[city]'", 
            font_size=24, color=BLUE
        ).shift(DOWN*0.5)
        self.play(Write(step3))
        self.wait(1)
        
        # Step 4: Fabrication
        step4 = Text(
            "4. FABRICATES answer by analogy to real countries!", 
            font_size=24, color=RED, weight=BOLD
        ).shift(DOWN*1.5)
        self.play(Write(step4))
        self.wait(1)
        
        # Visual representation of attention weights
        attention_visual_title = Text(
            "Attention Weights Visualization", 
            font_size=20, color=YELLOW
        ).shift(DOWN*2.5)
        self.play(Write(attention_visual_title))
        
        # Create attention weight boxes
        words = ["What", "is", "the", "capital", "of", "Atlantis", "?"]
        attention_weights = [0.1, 0.1, 0.1, 0.3, 0.1, 0.2, 0.1]  # "capital" and "Atlantis" get most attention
        
        word_boxes = VGroup()
        for i, (word, weight) in enumerate(zip(words, attention_weights)):
            # Box opacity represents attention weight
            box = Rectangle(width=0.8, height=0.4, 
                          color=YELLOW, fill_opacity=weight*2, stroke_width=2)
            word_text = Text(word, font_size=12, color=WHITE).move_to(box)
            weight_text = Text(f"{weight:.1f}", font_size=10, color=YELLOW).next_to(box, DOWN, buff=0.1)
            
            word_group = VGroup(box, word_text, weight_text)
            word_group.shift(LEFT*3 + RIGHT*i*0.9 + DOWN*3.2)
            word_boxes.add(word_group)
        
        self.play(FadeIn(word_boxes))
        self.wait(3)
        
        # Clear scene
        self.play(FadeOut(VGroup(title, problem_title, step1, step2, step3, step4, 
                                attention_visual_title, word_boxes)))
        self.wait(0.5)
    
    def scene_7_error_accumulation(self):
        """NEW Scene 7: Error Accumulation Math (1.5 minutes)"""
        
        # Title
        title = Text(
            "Mathematical Proof: Why Errors Accumulate", 
            font_size=36, color=YELLOW, weight=BOLD
        ).to_edge(UP)
        self.play(Write(title))
        self.wait(1)
        
        # Sequential probability formula (using Text instead of MathTex)
        formula_title = Text(
            "Probability of Correct Sentence:", 
            font_size=24, color=WHITE
        ).shift(UP*2)
        
        sequence_formula = Text(
            "P(correct) = P(w1) × P(w2|w1) × ... × P(wn|w1:n-1)",
            font_size=20, color=WHITE
        ).shift(UP*1.3)
        
        self.play(Write(formula_title))
        self.play(Write(sequence_formula))
        self.wait(2)
        
        # The key insight
        insight_text = Text(
            "Each word can introduce errors → Errors compound!", 
            font_size=24, color=RED, weight=BOLD
        ).shift(UP*0.3)
        self.play(Write(insight_text))
        self.wait(1)
        
        # OpenAI's research finding
        research_title = Text(
            "OpenAI Research Finding:", 
            font_size=24, color=BLUE, weight=BOLD
        ).shift(DOWN*0.5)
        
        research_finding = Text(
            "If model has ε error rate on simple questions\nit has ≥ 2ε error rate on text generation", 
            font_size=20, color=WHITE
        ).shift(DOWN*1.3)
        
        self.play(Write(research_title))
        self.play(Write(research_finding))
        self.wait(2)
        
        # Mathematical bound (using Text instead of MathTex)
        bound_formula = Text(
            "Hallucination Rate ≥ 2 × Classification Error",
            font_size=28,
            color=RED
        ).shift(DOWN*2.5)
        
        self.play(Write(bound_formula))
        self.wait(2)
        
        # Real example
        example_text = Text(
            "Example: 99% accuracy on questions → ≥2% hallucination rate on generation", 
            font_size=18, color=YELLOW
        ).shift(DOWN*3.3)
        self.play(Write(example_text))
        self.wait(3)
        
        # Clear scene
        self.play(FadeOut(VGroup(title, formula_title, sequence_formula, insight_text,
                                research_title, research_finding, bound_formula, example_text)))
        self.wait(0.5)
    
    def scene_8_why_hallucinations(self):
        """Scene 5: Why Hallucinations Happen (2 minutes)"""
        
        # Title
        title = Text(
            "Why AI Hallucinates: 3 Main Causes", 
            font_size=40, color=YELLOW, weight=BOLD
        ).to_edge(UP)
        self.play(Write(title))
        self.wait(1)
        
        # Cause 1: Data Gaps
        self.show_cause_1_data_gaps()
        
        # Cause 2: No Truth Concept
        self.show_cause_2_no_truth()
        
        # Cause 3: Pressure to Answer
        self.show_cause_3_pressure()
        
        # Clear title
        self.play(FadeOut(title))
        self.wait(0.5)
    
    def show_cause_1_data_gaps(self):
        """Show Cause 1: Data Gaps"""
        cause_title = Text(
            "1. Data Gaps", 
            font_size=36, color=RED, weight=BOLD
        ).shift(UP*2.5)
        
        self.play(Write(cause_title))
        
        # Puzzle with missing pieces
        puzzle_pieces = []
        colors = [BLUE, GREEN, YELLOW, RED, PURPLE, ORANGE]
        
        # Create 3x2 puzzle grid
        for i in range(3):
            for j in range(2):
                if not (i == 1 and j == 1):  # Skip middle piece (gap)
                    piece = Square(side_length=0.8, color=colors[(i*2+j) % len(colors)], 
                                 fill_opacity=0.8).shift(RIGHT*(i-1)*0.9 + UP*(j-0.5)*0.9)
                    puzzle_pieces.append(piece)
        
        puzzle_group = VGroup(*puzzle_pieces)
        
        # Missing piece outline
        missing_outline = Square(side_length=0.8, color=WHITE, fill_opacity=0, 
                               stroke_width=3).shift(RIGHT*0 + UP*0.4)
        
        self.play(FadeIn(puzzle_group))
        self.play(FadeIn(missing_outline))
        
        # AI fills gap with guess
        guess_piece = Square(side_length=0.8, color=GRAY, fill_opacity=0.8).move_to(missing_outline)
        guess_text = Text("AI's\nBest Guess", font_size=16, color=WHITE).move_to(guess_piece)
        
        self.play(FadeIn(guess_piece))
        self.play(Write(guess_text))
        
        explanation = Text(
            "AI fills knowledge gaps with\nstatistical best guesses", 
            font_size=24, color=WHITE
        ).shift(DOWN*2)
        
        self.play(Write(explanation))
        self.wait(2)
        
        # Clear cause 1
        cause1_group = VGroup(cause_title, puzzle_group, missing_outline, guess_piece, guess_text, explanation)
        self.play(FadeOut(cause1_group))
    
    def show_cause_2_no_truth(self):
        """Show Cause 2: No Truth Concept"""
        cause_title = Text(
            "2. No Truth Concept", 
            font_size=36, color=ORANGE, weight=BOLD
        ).shift(UP*2.5)
        
        self.play(Write(cause_title))
        
        # Confident student without fact-checker
        student = Circle(radius=1, color=BLUE, fill_opacity=0.5).shift(LEFT*2)
        student_face = VGroup(
            Dot(point=[-2.3, 0.3, 0], color=BLACK, radius=0.05),  # eyes
            Dot(point=[-1.7, 0.3, 0], color=BLACK, radius=0.05),
            Arc(radius=0.2, start_angle=0, angle=PI, color=BLACK).shift(LEFT*2 + DOWN*0.2)  # smile
        )
        
        confidence_bar = Rectangle(width=2, height=0.3, color=GREEN, fill_opacity=0.8).shift(LEFT*2 + DOWN*1.8)
        confidence_label = Text("100% Confident", font_size=16, color=WHITE).shift(LEFT*2 + DOWN*2.2)
        
        # vs Search Engine (with sources)
        search_engine = Rectangle(width=2, height=2, color=GRAY, fill_opacity=0.5).shift(RIGHT*2)
        search_label = Text("Search\nEngine", font_size=18, color=WHITE).move_to(search_engine)
        
        # Sources
        sources = VGroup(*[
            Text(f"Source {i+1}", font_size=12, color=YELLOW).shift(RIGHT*2 + DOWN*(1.5 + i*0.3)) 
            for i in range(3)
        ])
        
        self.play(FadeIn(student), FadeIn(student_face))
        self.play(FadeIn(confidence_bar), Write(confidence_label))
        self.wait(1)
        
        self.play(FadeIn(search_engine), Write(search_label))
        self.play(Write(sources))
        
        # Comparison arrow
        arrow = Arrow(student.get_right(), search_engine.get_left(), color=RED)
        vs_text = Text("VS", font_size=24, color=RED, weight=BOLD).move_to(arrow)
        
        self.play(GrowArrow(arrow))
        self.play(Write(vs_text))
        
        explanation = Text(
            "AI creates new info vs. Search finds existing info", 
            font_size=24, color=WHITE
        ).shift(DOWN*2.8)
        
        self.play(Write(explanation))
        self.wait(2)
        
        # Clear cause 2
        cause2_group = VGroup(cause_title, student, student_face, confidence_bar, confidence_label,
                             search_engine, search_label, sources, arrow, vs_text, explanation)
        self.play(FadeOut(cause2_group))
    
    def show_cause_3_pressure(self):
        """Show Cause 3: Pressure to Answer"""
        cause_title = Text(
            "3. Pressure to Answer", 
            font_size=36, color=PURPLE, weight=BOLD
        ).shift(UP*2.5)
        
        self.play(Write(cause_title))
        
        # Show "I don't know" being crossed out
        honest_answer = Text("\"I don't know\"", font_size=32, color=GREEN).shift(UP*0.5)
        self.play(Write(honest_answer))
        self.wait(1)
        
        # Cross it out
        cross_line1 = Line(honest_answer.get_corner(UL), honest_answer.get_corner(DR), color=RED, stroke_width=5)
        cross_line2 = Line(honest_answer.get_corner(UR), honest_answer.get_corner(DL), color=RED, stroke_width=5)
        
        self.play(Create(cross_line1), Create(cross_line2))
        self.wait(1)
        
        # Arrow pointing down
        arrow = Arrow(UP*0.5, DOWN*0.5, color=YELLOW)
        self.play(GrowArrow(arrow))
        
        # Confident wrong answer
        wrong_answer = Text("\"Here's a confident answer!\"", font_size=32, color=RED).shift(DOWN*1.5)
        self.play(Write(wrong_answer))
        
        explanation = Text(
            "AI forced to respond even when uncertain", 
            font_size=24, color=WHITE
        ).shift(DOWN*2.5)
        
        self.play(Write(explanation))
        self.wait(2)
        
        # Clear cause 3
        cause3_group = VGroup(cause_title, honest_answer, cross_line1, cross_line2, 
                             arrow, wrong_answer, explanation)
        self.play(FadeOut(cause3_group))
    
    def scene_9_impact_solutions(self):
        """Scene 6: Impact & Solutions (1.5 minutes)"""
        
        # Title
        title = Text(
            "Real-World Impact & Emerging Solutions", 
            font_size=36, color=YELLOW, weight=BOLD
        ).to_edge(UP)
        self.play(Write(title))
        self.wait(1)
        
        # Problems section
        problems_title = Text("Problems:", font_size=32, color=RED, weight=BOLD).shift(UP*1.5 + LEFT*4)
        self.play(Write(problems_title))
        
        problems = [
            "• Medical misinformation",
            "• Legal research errors", 
            "• Fake news generation"
        ]
        
        problem_texts = VGroup(*[
            Text(problem, font_size=20, color=WHITE).shift(UP*(1 - i*0.4) + LEFT*4)
            for i, problem in enumerate(problems)
        ])
        
        self.play(Write(problem_texts))
        self.wait(2)
        
        # Solutions section
        solutions_title = Text("Solutions:", font_size=32, color=GREEN, weight=BOLD).shift(UP*1.5 + RIGHT*4)
        self.play(Write(solutions_title))
        
        # Solution 1: Fact-checking
        fact_check_icon = CheckboxTicked().scale(0.5).shift(UP*1 + RIGHT*3)
        fact_check_text = Text("Fact-checking systems", font_size=20, color=WHITE).shift(UP*1 + RIGHT*4.5)
        
        self.play(FadeIn(fact_check_icon), Write(fact_check_text))
        
        # Animate verification process
        verification = Text("✓ Verified", font_size=16, color=GREEN).shift(UP*0.6 + RIGHT*4.5)
        self.play(Write(verification))
        self.wait(1)
        
        # Solution 2: Confidence scores
        confidence_bar = Rectangle(width=2, height=0.2, color=YELLOW, fill_opacity=0.8).shift(UP*0.2 + RIGHT*4)
        confidence_text = Text("Confidence: 73%", font_size=16, color=WHITE).shift(UP*0.2 + RIGHT*4)
        
        self.play(FadeIn(confidence_bar))
        self.play(Write(confidence_text))
        self.wait(1)
        
        # Solution 3: Source citations
        citation_text = Text("Sources: [1][2][3]", font_size=16, color=BLUE).shift(DOWN*0.2 + RIGHT*4)
        self.play(Write(citation_text))
        self.wait(1)
        
        # Optimistic ending
        self.play(FadeOut(VGroup(problems_title, problem_texts, solutions_title, 
                                fact_check_icon, fact_check_text, verification,
                                confidence_bar, confidence_text, citation_text)))
        
        optimistic_text = Text(
            "AI is getting better, but stay curious!", 
            font_size=40, color=GREEN, weight=BOLD
        )
        
        self.play(Write(optimistic_text))
        self.wait(3)
        
        # Clear scene
        self.play(FadeOut(VGroup(title, optimistic_text)))
        self.wait(0.5)
    
    def final_call_to_action(self):
        """Final call to action"""
        
        cta_text = Text(
            "What AI hallucination surprised you most?", 
            font_size=40, color=YELLOW, weight=BOLD
        ).shift(UP*1)
        
        engagement_text = Text(
            "💬 Comment below! 👍 Like & Subscribe for more AI content!", 
            font_size=24, color=WHITE
        ).shift(DOWN*1)
        
        self.play(Write(cta_text))
        self.wait(1)
        self.play(Write(engagement_text))
        self.wait(4)
        
        # Final fade out
        self.play(FadeOut(VGroup(cta_text, engagement_text)))
        self.wait(1)


class CheckboxTicked(VGroup):
    """Custom checkbox with tick mark"""
    def __init__(self, **kwargs):
        square = Square(side_length=0.3, color=GREEN, fill_opacity=0.8, stroke_width=2)
        tick = VGroup(
            Line(ORIGIN, UR*0.1, color=WHITE, stroke_width=3),
            Line(UR*0.1, UR*0.1 + RIGHT*0.15, color=WHITE, stroke_width=3)
        ).move_to(square.get_center()).shift(DOWN*0.02 + LEFT*0.02)
        
        super().__init__(square, tick, **kwargs)


# Additional utility functions for rendering
def render_video():
    """
    Render the complete video
    
    Usage:
    manim -pqh ai_hallucinations.py AIHallucinationVideo
    
    For preview quality (faster):
    manim -pql ai_hallucinations.py AIHallucinationVideo
    """
    pass


if __name__ == "__main__":
    # Configuration info
    print("🎬 AI Hallucinations Manim Animation")
    print("📹 Duration: 6-8 minutes")
    print("🎯 Resolution: 1920x1080 @ 60fps")
    print("🔧 To render: manim -pqh ai_hallucinations.py AIHallucinationVideo")
    print("⚡ For preview: manim -pql ai_hallucinations.py AIHallucinationVideo")