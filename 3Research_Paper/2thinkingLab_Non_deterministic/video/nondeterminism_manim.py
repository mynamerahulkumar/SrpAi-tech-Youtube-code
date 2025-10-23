from manim import *


# Adjustable pacing knobs to hit ~6–8 minutes total
SCENE_DURATIONS = {
    "Intro": 30,
    "WhyNonDeterministic": 60,
    "RandomnessVsNondet": 45,
    "SamplingSources": 75,
    "HardwareKernels": 65,
    "BatchingAndOrdering": 60,
    "MitigationStrategies": 105,
    "Recap": 30,
    "BatchProblem": 75,
    "TransformerInference": 75,
}

VOICEOVER_PAUSE = 0.6


def bullet(text: str, color=WHITE, scale=0.8, max_width: float = 6.5):
    # Use Text instead of Tex to avoid LaTeX dependency
    t = Text("• " + text, color=color)
    t.scale(scale)
    if t.width > max_width:
        t.scale_to_fit_width(max_width)
    t.set_stroke(width=0)
    return t


def ensure_group_fits(group: VGroup | Group, max_width: float, max_height: float, margin: float = 0.0):
    # Uniformly scale the group down if it exceeds available width/height
    width = group.width
    height = group.height
    scale_factor = 1.0
    if width > (max_width - margin):
        scale_factor = min(scale_factor, (max_width - margin) / width)
    if height > (max_height - margin):
        scale_factor = min(scale_factor, (max_height - margin) / height)
    if scale_factor < 1.0:
        group.scale(scale_factor)
    return group


def two_column_layout(left_group: Mobject, right_group: Mobject, h_buff: float = 1.2):
    # Place two groups side-by-side with a safe horizontal buffer
    layout = VGroup(left_group, right_group).arrange(RIGHT, buff=h_buff)
    ensure_group_fits(layout, max_width=12.5, max_height=6.5, margin=0.4)
    layout.move_to(ORIGIN).shift(DOWN * 0.2)
    return layout


class Intro(Scene):
    def construct(self):
        title = Text("Why are LLMs Non‑Deterministic?", weight=BOLD, color=TEAL_A).scale(0.9)
        subtitle = Text("Based on Thinking Machines: Defeating Nondeterminism in LLM Inference").scale(0.5)
        title.to_edge(UP)
        subtitle.next_to(title, DOWN, buff=0.35)

        self.play(FadeIn(title, shift=UP), FadeIn(subtitle, shift=DOWN))
        self.wait(VOICEOVER_PAUSE)

        points = VGroup(
            bullet("Same prompt, different outputs"),
            bullet("Not just randomness: kernels, batching, order effects"),
            bullet("This video explains causes and practical mitigations"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        ensure_group_fits(points, max_width=12.5, max_height=5.5, margin=0.5)
        points.next_to(subtitle, DOWN, buff=0.5).to_edge(LEFT)
        ensure_group_fits(points, max_width=12.5, max_height=6.5, margin=0.5)

        self.play(LaggedStartMap(FadeIn, points, lag_ratio=0.2))
        self.wait(SCENE_DURATIONS["Intro"])  # narration time


class WhyNonDeterministic(Scene):
    def construct(self):
        title = Text("High‑level: Where nondeterminism creeps in", color=TEAL_A).scale(0.8).to_edge(UP)
        self.play(FadeIn(title))

        left = VGroup(
            bullet("Token sampling / softmax tails"),
            bullet("Floating‑point math / kernels"),
            bullet("Parallelism & thread scheduling"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).to_edge(LEFT).shift(DOWN * 0.5)

        right = VGroup(
            bullet("Prompt packing & batching order"),
            bullet("Dynamic control flow (stopping)"),
            bullet("Framework & driver versions"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).to_edge(RIGHT).shift(DOWN * 0.5)

        layout = two_column_layout(left, right)
        layout.next_to(title, DOWN, buff=0.5)

        self.play(LaggedStartMap(FadeIn, layout, lag_ratio=0.08))
        self.wait(SCENE_DURATIONS["WhyNonDeterministic"])  # narration time


class RandomnessVsNondet(Scene):
    def construct(self):
        title = Text("Randomness vs Nondeterminism", color=TEAL_A).scale(0.8).to_edge(UP)
        self.play(FadeIn(title))

        box_left = Rectangle(width=5, height=2, color=BLUE)
        box_right = Rectangle(width=5, height=2, color=YELLOW)
        box_left.to_edge(LEFT)
        box_right.to_edge(RIGHT)

        left_label = Text("Randomness (intended)", color=BLUE_E).scale(0.5)
        right_label = Text("Nondeterminism (unintended)", color=YELLOW_E).scale(0.5)
        left_label.next_to(box_left, UP, buff=0.25)
        right_label.next_to(box_right, UP, buff=0.25)

        left_points = VGroup(
            bullet("Temperature, top‑k/top‑p"),
            bullet("Seeds control stochasticity"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).scale(0.8).next_to(box_left, DOWN)

        right_points = VGroup(
            bullet("Race conditions, kernel variations"),
            bullet("Numeric drift across hardware"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).scale(0.8).next_to(box_right, DOWN)
        ensure_group_fits(left_points, max_width=4.8, max_height=2.2, margin=0.2)
        ensure_group_fits(right_points, max_width=4.8, max_height=2.2, margin=0.2)

        self.play(Create(box_left), Create(box_right))
        self.play(FadeIn(left_label), FadeIn(right_label))
        self.play(LaggedStartMap(FadeIn, left_points, lag_ratio=0.2))
        self.play(LaggedStartMap(FadeIn, right_points, lag_ratio=0.2))
        self.wait(SCENE_DURATIONS["RandomnessVsNondet"])  # narration time


class SamplingSources(Scene):
    def construct(self):
        title = Text("Sampling sources of variation", color=TEAL_A).scale(0.8).to_edge(UP)
        self.play(FadeIn(title))

        chain = VGroup(
            RoundedRectangle(corner_radius=0.15, width=5.5, height=1).set_fill(BLUE, 0.1).set_stroke(BLUE),
            RoundedRectangle(corner_radius=0.15, width=5.5, height=1).set_fill(BLUE, 0.1).set_stroke(BLUE),
            RoundedRectangle(corner_radius=0.15, width=5.5, height=1).set_fill(BLUE, 0.1).set_stroke(BLUE),
        ).arrange(DOWN, buff=0.4).shift(UP * 0.2)

        labels = VGroup(
            Text("Logits → Softmax → Probabilities").scale(0.5),
            Text("Temperature / Top‑k / Top‑p filters").scale(0.5),
            Text("Sampling & stop conditions").scale(0.5),
        )
        for rect, lab in zip(chain, labels):
            lab.move_to(rect.get_center())

        notes = VGroup(
            bullet("Floating‑point rounding can change tails"),
            bullet("Implementation differences across libraries"),
            bullet("Stop tokens & EOS heuristics matter"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(LEFT)
        ensure_group_fits(notes, max_width=12.5, max_height=6.5, margin=0.6)

        self.play(LaggedStart(*[Create(r) for r in chain], lag_ratio=0.15))
        self.play(*[FadeIn(l) for l in labels])
        notes.next_to(chain, RIGHT, buff=0.6)
        ensure_group_fits(VGroup(chain, notes), max_width=12.5, max_height=6.5, margin=0.6)
        self.play(LaggedStartMap(FadeIn, notes, lag_ratio=0.2))
        self.wait(SCENE_DURATIONS["SamplingSources"])  # narration time


class HardwareKernels(Scene):
    def construct(self):
        title = Text("Hardware, kernels, and numeric drift", color=TEAL_A).scale(0.8).to_edge(UP)
        self.play(FadeIn(title))

        grid = VGroup(
            Square(1.2, color=GREEN), Square(1.2, color=GREEN), Square(1.2, color=GREEN),
            Square(1.2, color=GREEN), Square(1.2, color=GREEN), Square(1.2, color=GREEN),
        ).arrange_in_grid(rows=2, buff=0.5)
        labels = VGroup(
            Text("A100"), Text("H100"), Text("V100"), Text("BF16"), Text("FP16"), Text("INT8"),
        ).scale(0.4)
        for sq, lab in zip(grid, labels):
            lab.move_to(sq.get_center())

        callouts = VGroup(
            bullet("Different kernels / fused ops"),
            bullet("Precision & accumulation order"),
            bullet("Threading & reduction patterns"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT)
        ensure_group_fits(callouts, max_width=12.5, max_height=6.5, margin=0.6)

        self.play(LaggedStartMap(Create, grid, lag_ratio=0.1))
        self.play(*[FadeIn(l) for l in labels])
        VGroup(grid, labels).arrange(RIGHT, buff=1.0)
        ensure_group_fits(VGroup(grid, labels, callouts), max_width=12.5, max_height=6.5, margin=0.6)
        self.play(LaggedStartMap(FadeIn, callouts, lag_ratio=0.2))
        self.wait(SCENE_DURATIONS["HardwareKernels"])  # narration time


class BatchingAndOrdering(Scene):
    def construct(self):
        title = Text("Batching, prompt packing, and order effects", color=TEAL_A).scale(0.8).to_edge(UP)
        self.play(FadeIn(title))

        line = NumberLine(x_range=[0, 6, 1], length=8)
        line.to_edge(DOWN)
        prompts = VGroup(
            RoundedRectangle(width=3.2, height=0.9, corner_radius=0.15, color=BLUE),
            RoundedRectangle(width=3.2, height=0.9, corner_radius=0.15, color=YELLOW),
            RoundedRectangle(width=3.2, height=0.9, corner_radius=0.15, color=GREEN),
        ).arrange(DOWN, buff=0.4).to_edge(LEFT)

        ptexts = VGroup(Text("Prompt A"), Text("Prompt B"), Text("Prompt C")).scale(0.5)
        for r, t in zip(prompts, ptexts):
            t.move_to(r.get_center())

        batch_box = SurroundingRectangle(prompts, buff=0.25, color=WHITE)

        notes = VGroup(
            bullet("Packing can change attention masks"),
            bullet("EOS from one item ends compute early"),
            bullet("Arrival order perturbs batching groups"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT)
        ensure_group_fits(notes, max_width=12.5, max_height=6.5, margin=0.6)

        self.play(FadeIn(prompts), FadeIn(ptexts))
        self.play(Create(batch_box))
        notes.next_to(batch_box, RIGHT, buff=0.6)
        ensure_group_fits(VGroup(prompts, batch_box, notes), max_width=12.5, max_height=6.5, margin=0.6)
        self.play(LaggedStartMap(FadeIn, notes, lag_ratio=0.2))
        self.play(Create(line))
        self.wait(SCENE_DURATIONS["BatchingAndOrdering"])  # narration time


class MitigationStrategies(Scene):
    def construct(self):
        title = Text("Mitigation strategies (from the blog/PDF)", color=TEAL_A).scale(0.8).to_edge(UP)
        self.play(FadeIn(title))

        col1 = VGroup(
            bullet("Fix seeds; log sampling params"),
            bullet("Prefer deterministic kernels if available"),
            bullet("Pin software/hardware versions"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)

        col2 = VGroup(
            bullet("Control batching; avoid cross‑request coupling"),
            bullet("Normalize stop conditions / EOS rules"),
            bullet("Golden tests & drift monitors"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)

        grid = VGroup(col1, col2).arrange(RIGHT, buff=1.6).shift(DOWN * 0.5)
        ensure_group_fits(grid, max_width=12.5, max_height=6.5, margin=0.6)

        self.play(LaggedStartMap(FadeIn, grid, lag_ratio=0.15))

        tips = VGroup(
            bullet("Document provenance: model, tokenizer, device"),
            bullet("Capture inputs/outputs for reproducibility"),
            bullet("Know when exact determinism is unnecessary"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).to_edge(DOWN)

        self.play(LaggedStartMap(FadeIn, tips, lag_ratio=0.2))
        self.wait(SCENE_DURATIONS["MitigationStrategies"])  # narration time


class Recap(Scene):
    def construct(self):
        title = Text("Recap", color=TEAL_A).scale(0.9)
        items = VGroup(
            bullet("Randomness ≠ nondeterminism"),
            bullet("Sources: sampling, kernels, batching, versions"),
            bullet("Mitigate with seeds, pins, controls, tests"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).scale(0.9)
        ensure_group_fits(items, max_width=12.5, max_height=6.5, margin=0.6)

        self.play(FadeIn(title))
        self.play(LaggedStartMap(FadeIn, items, lag_ratio=0.2))
        self.wait(SCENE_DURATIONS["Recap"])  # narration time


class BatchProblem(Scene):
    def construct(self):
        title = Text("Batching made simple (why order matters)", color=TEAL_A).scale(0.8).to_edge(UP)
        self.play(FadeIn(title))

        # Three prompts with different lengths
        a = RoundedRectangle(width=3.6, height=0.9, corner_radius=0.15, color=BLUE)
        b = RoundedRectangle(width=3.6, height=0.9, corner_radius=0.15, color=YELLOW)
        c = RoundedRectangle(width=3.6, height=0.9, corner_radius=0.15, color=GREEN)

        at = Text("A: short").scale(0.5).move_to(a.get_center())
        bt = Text("B: medium").scale(0.5).move_to(b.get_center())
        ct = Text("C: long").scale(0.5).move_to(c.get_center())

        rows = VGroup(a, b, c).arrange(DOWN, buff=0.35).to_edge(LEFT)
        labels = VGroup(at, bt, ct)
        for rr, tt in zip(rows, labels):
            tt.move_to(rr.get_center())

        self.play(FadeIn(rows), FadeIn(labels))

        # Time axis and compute blocks to illustrate early EOS stopping
        axis = NumberLine(x_range=[0, 6, 1], length=8)
        axis.to_edge(DOWN)
        self.play(Create(axis))

        # Simulate token steps as small squares appearing over time per row
        def token_blocks(y_offset, steps, color):
            blocks = VGroup()
            for i in range(steps):
                sq = Square(0.25, color=color, fill_color=color, fill_opacity=0.8)
                sq.move_to(axis.n2p(0.6 + i * 0.6) + UP * y_offset)
                blocks.add(sq)
            return blocks

        blocks_a = token_blocks(1.4, 2, BLUE)
        blocks_b = token_blocks(0.0, 4, YELLOW)
        blocks_c = token_blocks(-1.4, 6, GREEN)

        self.play(LaggedStartMap(FadeIn, blocks_a, lag_ratio=0.2))
        self.play(LaggedStartMap(FadeIn, blocks_b, lag_ratio=0.15))
        self.play(LaggedStartMap(FadeIn, blocks_c, lag_ratio=0.1))

        note = VGroup(
            bullet("Batch ends when shortest item finishes (EOS)"),
            bullet("Repacking or different arrival order changes groups"),
            bullet("Different groups → slightly different attention masks"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT)
        ensure_group_fits(note, max_width=12.5, max_height=6.5, margin=0.6)
        self.play(LaggedStartMap(FadeIn, note, lag_ratio=0.2))
        self.wait(SCENE_DURATIONS["BatchProblem"])  # narration


class TransformerInference(Scene):
    def construct(self):
        title = Text("Transformer inference (high level)", color=TEAL_A).scale(0.8).to_edge(UP)
        self.play(FadeIn(title))

        # Embedding → Attention → MLP → Logits pipeline boxes
        stages = VGroup(
            RoundedRectangle(corner_radius=0.15, width=2.6, height=1).set_fill(BLUE, 0.1).set_stroke(BLUE),
            RoundedRectangle(corner_radius=0.15, width=2.6, height=1).set_fill(PURPLE, 0.1).set_stroke(PURPLE),
            RoundedRectangle(corner_radius=0.15, width=2.6, height=1).set_fill(ORANGE, 0.1).set_stroke(ORANGE),
            RoundedRectangle(corner_radius=0.15, width=2.6, height=1).set_fill(RED, 0.1).set_stroke(RED),
        ).arrange(RIGHT, buff=0.6).move_to(ORIGIN)

        labels = VGroup(
            Text("Embed").scale(0.5),
            Text("Attention").scale(0.5),
            Text("MLP").scale(0.5),
            Text("Logits").scale(0.5),
        )
        for rect, lab in zip(stages, labels):
            lab.move_to(rect.get_center())

        ensure_group_fits(stages, max_width=12.5, max_height=6.5, margin=0.6)
        self.play(LaggedStart(*[Create(r) for r in stages], lag_ratio=0.15))
        self.play(*[FadeIn(l) for l in labels])

        # Flow arrows between stages
        arrows = VGroup(
            Arrow(stages[0].get_right(), stages[1].get_left(), buff=0.15),
            Arrow(stages[1].get_right(), stages[2].get_left(), buff=0.15),
            Arrow(stages[2].get_right(), stages[3].get_left(), buff=0.15),
        )
        self.play(LaggedStartMap(Create, arrows, lag_ratio=0.15))

        notes = VGroup(
            bullet("Softmax + sampling in logits produce tokens"),
            bullet("Floating‑point ops and fused kernels can differ"),
            bullet("Tiny numeric differences → different low‑prob tokens"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(DOWN)
        ensure_group_fits(notes, max_width=12.5, max_height=6.5, margin=0.6)
        self.play(LaggedStartMap(FadeIn, notes, lag_ratio=0.2))
        self.wait(SCENE_DURATIONS["TransformerInference"])  # narration


class FinalCompositeScene(Scene):
    def construct(self):
        sections = [
            Intro,
            WhyNonDeterministic,
            RandomnessVsNondet,
            SamplingSources,
            HardwareKernels,
            BatchingAndOrdering,
            BatchProblem,
            TransformerInference,
            MitigationStrategies,
            Recap,
        ]

        # Invoke each section's construct on this same Scene to produce one continuous video
        for Section in sections:
            Section.construct(self)
            # Fade out all current mobjects before moving to the next section to avoid overlap
            if len(self.mobjects) > 0:
                # Use Group to handle non-VMobject mobjects safely
                self.play(FadeOut(Group(*self.mobjects)))
                self.wait(0.2)


