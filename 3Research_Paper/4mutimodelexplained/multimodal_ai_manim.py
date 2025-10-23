"""
Multimodal AI - AI That Sees, Hears, and Speaks Like Humans
YouTube Manim Animation Script (6-8 minutes)

- Each scene is a separate class for modularity
- All text/visuals sequenced with waits to prevent overlap
- Modern color palette, smooth transitions, and progress indicators
- Mathematical concepts visualized with LaTeX
- Viral/engagement elements included
- Detailed comments for each block

To render a specific scene:
    manim -pql multimodal_ai_manim.py Scene1_HumanAnalogy
    # or for all scenes:
    manim -pql multimodal_ai_manim.py
"""
from manim import *

# Color palette
COLOR_VISION = BLUE_C
COLOR_LANGUAGE = ORANGE
COLOR_AUDIO = GREEN_C
COLOR_FUSION = YELLOW_C
COLOR_PROGRESS = TEAL_C
COLOR_EMBEDDING = PURPLE_C
COLOR_ATTENTION = RED_C

# Consistent font size
FONT_SIZE = 36

# Progress indicator helper
class ProgressIndicator(VGroup):
    def __init__(self, total_scenes, current_scene, **kwargs):
        super().__init__(**kwargs)
        dots = VGroup()
        for i in range(total_scenes):
            color = COLOR_PROGRESS if i == current_scene else GREY_B
            dots.add(Dot(radius=0.15, color=color))
        dots.arrange(RIGHT, buff=0.2)
        self.add(dots)
        self.to_corner(UR)

# Scene 1: Hook & Human Analogy
class Scene1_HumanAnalogy(Scene):
    def construct(self):
        self.add(ProgressIndicator(6, 0))
        # 1. Human multitasking visual
        person = SVGMobject("man.svg").scale(1.2).to_edge(LEFT)
        book = SVGMobject("book.svg").scale(0.5).next_to(person, RIGHT, buff=0.5)
        headphones = SVGMobject("headphones.svg").scale(0.5).next_to(person, UP, buff=0.2)
        video = SVGMobject("video.svg").scale(0.5).next_to(person, DOWN, buff=0.2)
        self.play(FadeIn(person), FadeIn(book), FadeIn(headphones), FadeIn(video))
        self.wait(2)
        # 2. Text: "Humans naturally combine what we see, hear, and read"
        t1 = Text("Humans naturally combine what we see, hear, and read", font_size=FONT_SIZE)
        self.play(Write(t1.next_to(person, RIGHT, buff=2)))
        self.wait(2)
        self.play(FadeOut(t1))
        self.wait(0.5)
        # 3. Brain with input streams
        brain = SVGMobject("brain.svg").scale(1.1).move_to(RIGHT*2)
        eye = SVGMobject("eye.svg").scale(0.4).next_to(brain, LEFT, buff=0.7)
        ear = SVGMobject("ear.svg").scale(0.4).next_to(brain, UP, buff=0.7)
        texticon = SVGMobject("text.svg").scale(0.4).next_to(brain, DOWN, buff=0.7)
        streams = [Arrow(start.get_center(), brain.get_center(), color=c, buff=0.1)
                   for start, c in zip([eye, ear, texticon], [COLOR_VISION, COLOR_AUDIO, COLOR_LANGUAGE])]
        self.play(FadeIn(brain), FadeIn(eye), FadeIn(ear), FadeIn(texticon))
        for s in streams:
            self.play(GrowArrow(s), run_time=0.5)
        self.wait(2)
        # 4. Transition text
        t2 = Text("Now AI can do the same thing...", font_size=FONT_SIZE)
        self.play(Write(t2.next_to(brain, DOWN, buff=1.5)))
        self.wait(2)
        self.play(FadeOut(t2))
        self.wait(0.5)
        # 5. Simple definition
        t3 = Text("Multimodal AI = Multiple inputs, One intelligent response", font_size=FONT_SIZE, color=COLOR_FUSION)
        self.play(Write(t3.move_to(DOWN*2)))
        self.wait(2)
        self.play(*[FadeOut(m) for m in self.mobjects])

# Scene 2: Mind-Blowing Examples
class Scene2_Examples(Scene):
    def construct(self):
        self.add(ProgressIndicator(6, 1))
        # 1. DALL-E: text to image
        t1 = Text('"A cat wearing sunglasses riding a skateboard"', font_size=FONT_SIZE, color=COLOR_LANGUAGE)
        self.play(Write(t1))
        self.wait(2)
        img1 = ImageMobject("cat_skateboard.png").scale(1.2).next_to(t1, DOWN, buff=1)
        self.play(t1.animate.to_edge(UP), FadeIn(img1))
        self.wait(2)
        self.play(FadeOut(t1), FadeOut(img1))
        self.wait(0.5)
        # 2. GPT-4V meme explanation
        meme = ImageMobject("meme.png").scale(1.1).to_edge(LEFT)
        t2 = Text("Why is this meme funny?", font_size=FONT_SIZE)
        self.play(FadeIn(meme), Write(t2.next_to(meme, RIGHT, buff=1)))
        self.wait(2)
        explain = Text("AI: Because the cat acts like a human!", font_size=FONT_SIZE, color=COLOR_FUSION)
        self.play(Write(explain.next_to(t2, DOWN, buff=0.5)))
        self.wait(2)
        self.play(FadeOut(meme), FadeOut(t2), FadeOut(explain))
        self.wait(0.5)
        # 3. Video captioning
        video = ImageMobject("video_frame.png").scale(1.1).to_edge(LEFT)
        t3 = Text("AI: A dog jumps over a fence", font_size=FONT_SIZE, color=COLOR_VISION)
        self.play(FadeIn(video))
        self.wait(1)
        self.play(Write(t3.next_to(video, RIGHT, buff=1)))
        self.wait(2)
        self.play(FadeOut(video), FadeOut(t3))
        self.wait(0.5)
        # 4. Medical AI
        xray = ImageMobject("xray.png").scale(0.8).to_edge(LEFT)
        notes = Text("Patient notes", font_size=28, color=COLOR_LANGUAGE).next_to(xray, RIGHT, buff=0.5)
        voice = Text("Voice symptoms", font_size=28, color=COLOR_AUDIO).next_to(notes, RIGHT, buff=0.5)
        diagnosis = Text("Diagnosis: Pneumonia", font_size=FONT_SIZE, color=COLOR_FUSION).to_edge(DOWN)
        self.play(FadeIn(xray), Write(notes), Write(voice))
        self.wait(2)
        self.play(Write(diagnosis))
        self.wait(2)
        self.play(*[FadeOut(m) for m in self.mobjects])

# Scene 3: Architecture
class Scene3_Architecture(Scene):
    def construct(self):
        self.add(ProgressIndicator(6, 2))
        # 1. Specialist AIs
        vision = SVGMobject("eye.svg").set_color(COLOR_VISION).scale(0.8).to_edge(LEFT)
        lang = SVGMobject("brain.svg").set_color(COLOR_LANGUAGE).scale(0.8).next_to(vision, RIGHT, buff=2)
        audio = SVGMobject("ear.svg").set_color(COLOR_AUDIO).scale(0.8).next_to(lang, RIGHT, buff=2)
        self.play(FadeIn(vision), FadeIn(lang), FadeIn(audio))
        self.wait(2)
        # 2. Fusion module
        fusion = SVGMobject("conductor.svg").set_color(COLOR_FUSION).scale(1.2).move_to(DOWN*0.5)
        arrows = [Arrow(v.get_center(), fusion.get_center(), color=c, buff=0.1)
                  for v, c in zip([vision, lang, audio], [COLOR_VISION, COLOR_LANGUAGE, COLOR_AUDIO])]
        for a in arrows:
            self.play(GrowArrow(a), run_time=0.5)
        self.play(FadeIn(fusion))
        self.wait(2)
        # 3. Output
        output = Text("Unified Intelligent Response", font_size=FONT_SIZE, color=COLOR_FUSION).next_to(fusion, DOWN, buff=1)
        self.play(Write(output))
        self.wait(2)
        self.play(*[FadeOut(m) for m in self.mobjects])

# Scene 4: Mathematical Foundation (CLIP)
class Scene4_CLIPMath(Scene):
    def construct(self):
        self.add(ProgressIndicator(6, 3))
        # 1. Embedding space
        axes = ThreeDAxes(x_range=[-3,3], y_range=[-3,3], z_range=[-3,3], x_length=5, y_length=5, z_length=5)
        img_dot = Sphere(radius=0.15, color=COLOR_VISION).move_to(axes.c2p(1,1,1))
        txt_dot = Sphere(radius=0.15, color=COLOR_LANGUAGE).move_to(axes.c2p(1.2,1.1,1.1))
        dog_dot = Sphere(radius=0.15, color=COLOR_VISION).move_to(axes.c2p(-2,-2,-2))
        txt_cat = Text("Cat photo", font_size=28, color=COLOR_VISION).next_to(img_dot, UP)
        txt_text = Text('"A cat"', font_size=28, color=COLOR_LANGUAGE).next_to(txt_dot, UP)
        txt_dog = Text('"Dog photo"', font_size=28, color=COLOR_VISION).next_to(dog_dot, DOWN)
        self.play(Create(axes))
        self.play(FadeIn(img_dot), FadeIn(txt_dot), FadeIn(dog_dot))
        self.play(Write(txt_cat), Write(txt_text), Write(txt_dog))
        self.wait(2)
        # Animate cat and text moving closer
        self.play(img_dot.animate.move_to(axes.c2p(1.1,1.05,1.05)), txt_dot.animate.move_to(axes.c2p(1.1,1.05,1.05)), run_time=2)
        self.wait(2)
        # 2. Cosine similarity formula
        formula = MathTex(r"\text{similarity} = \frac{A \cdot B}{|A| \times |B|}", font_size=FONT_SIZE)
        self.play(Write(formula.to_edge(DOWN)))
        self.wait(2)
        # 3. Vectors and angle
        v1 = Arrow(axes.c2p(0,0,0), axes.c2p(2,1,1), buff=0, color=COLOR_VISION)
        v2 = Arrow(axes.c2p(0,0,0), axes.c2p(1,2,1), buff=0, color=COLOR_LANGUAGE)
        angle = Angle(v1, v2, radius=0.7, color=YELLOW)
        self.play(Create(v1), Create(v2), Create(angle))
        self.wait(2)
        # 4. Contrastive learning
        grid = VGroup()
        for i in range(3):
            img = Square(0.5, color=COLOR_VISION).shift(LEFT*2 + DOWN*i)
            txt = Square(0.5, color=COLOR_LANGUAGE).shift(RIGHT*2 + DOWN*i)
            grid.add(img, txt)
            if i == 0:
                line = Line(img.get_center(), txt.get_center(), color=GREEN)
            else:
                line = Line(img.get_center(), txt.get_center(), color=RED)
            grid.add(line)
        self.play(FadeIn(grid))
        self.wait(2)
        # Key insight
        insight = Text("AI learns by comparing millions of examples", font_size=FONT_SIZE, color=COLOR_FUSION)
        self.play(Write(insight.to_edge(UP)))
        self.wait(2)
        self.play(*[FadeOut(m) for m in self.mobjects])

# Scene 5: Attention Mechanism
class Scene5_Attention(Scene):
    def construct(self):
        self.add(ProgressIndicator(6, 4))
        # 1. Query-Key-Value
        query = Text('Query: "What is this animal?"', font_size=FONT_SIZE, color=COLOR_LANGUAGE).to_edge(UP)
        keys = [Text(k, font_size=28, color=COLOR_VISION).shift(LEFT*2 + DOWN*i) for i, k in enumerate(["fur", "whiskers", "pointed ears"])]
        values = [Text(f"Feature {i+1}", font_size=28, color=COLOR_AUDIO).next_to(keys[i], RIGHT, buff=1) for i in range(3)]
        self.play(Write(query))
        for k, v in zip(keys, values):
            self.play(Write(k), Write(v))
        self.wait(2)
        # Attention weights as spotlights
        for i, k in enumerate(keys):
            spot = SurroundingRectangle(k, color=YELLOW, buff=0.2)
            self.play(Create(spot), run_time=0.5)
            self.wait(0.5)
            self.play(FadeOut(spot), run_time=0.2)
        # Formula
        formula = MathTex(r"\text{Attention}(Q,K,V) = \mathrm{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V", font_size=FONT_SIZE)
        self.play(Write(formula.to_edge(DOWN)))
        self.wait(2)
        # 2. Multi-head attention
        heads = VGroup()
        for i, aspect in enumerate(["Shape", "Texture", "Context"]):
            h = Circle(radius=0.4, color=COLOR_ATTENTION).shift(RIGHT*2 + UP*(1-i))
            t = Text(f"Head {i+1}: {aspect}", font_size=28).next_to(h, RIGHT)
            heads.add(h, t)
        self.play(FadeIn(heads))
        self.wait(2)
        combine = Text("All combine for complete understanding", font_size=FONT_SIZE, color=COLOR_FUSION).to_edge(DOWN)
        self.play(Write(combine))
        self.wait(2)
        self.play(*[FadeOut(m) for m in self.mobjects])

# Scene 6: Future Applications & Ending
class Scene6_Future(Scene):
    def construct(self):
        self.add(ProgressIndicator(6, 5))
        # 1. Real-time translation
        t1 = Text("Real-time translation with cultural context", font_size=FONT_SIZE, color=COLOR_LANGUAGE)
        self.play(Write(t1))
        self.wait(2)
        self.play(FadeOut(t1))
        self.wait(0.5)
        # 2. AI tutors
        t2 = Text("AI tutors that adapt to your learning style", font_size=FONT_SIZE, color=COLOR_FUSION)
        self.play(Write(t2))
        self.wait(2)
        self.play(FadeOut(t2))
        self.wait(0.5)
        # 3. Medical diagnosis
        t3 = Text("Medical diagnosis from symptoms + images + voice", font_size=FONT_SIZE, color=COLOR_AUDIO)
        self.play(Write(t3))
        self.wait(2)
        self.play(FadeOut(t3))
        self.wait(0.5)
        # 4. Creative AI
        t4 = Text("Creative AI that understands your artistic vision", font_size=FONT_SIZE, color=COLOR_VISION)
        self.play(Write(t4))
        self.wait(2)
        self.play(FadeOut(t4))
        self.wait(0.5)
        # 5. Mind-blow ending
        ending = Text("The future isn't just smart AI...\nIt's AI that understands like humans do!", font_size=FONT_SIZE+4, color=COLOR_FUSION)
        self.play(Write(ending))
        self.wait(3)
        self.play(FadeOut(ending))
        self.wait(0.5)

# To render: manim -pql multimodal_ai_manim.py Scene1_HumanAnalogy
# Place SVGs and PNGs (man.svg, book.svg, headphones.svg, video.svg, brain.svg, eye.svg, ear.svg, text.svg, conductor.svg, cat_skateboard.png, meme.png, video_frame.png, xray.png) in the same directory.
# For more info, see README.md
