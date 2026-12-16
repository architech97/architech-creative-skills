"""Manim Community template: vertical explainer beats on a transparent background.

Render (Manim Community in a virtual environment; activate it first, or call its bin/manim):
  manim -qh -r 1080,1920 --fps 30 -t --format mov -o plan_to_3d manim_explainer.py PlanTo3D
  manim -qh -r 1080,1920 --fps 30 -t --format mov -o version_timeline manim_explainer.py VersionTimeline
  manim -qh -r 1080,1920 --fps 30 -t --format mov -o diagram_build manim_explainer.py DiagramBuild

-t writes a QuickTime file with alpha (qtrle, argb). Composite it over the cut:
  ffmpeg -i cut.mp4 -i media/videos/manim_explainer/1920p30/plan_to_3d.mov \
    -filter_complex "[0:v][1:v]overlay=0:0:enable='gte(t,5.0)':eof_action=pass:format=auto" \
    -c:v libx264 -crf 17 -c:a copy with_beat.mp4
The overlay start time (5.0) is set from the word timestamps, like any other graphic.

If alpha output fails on a machine, render on a flat key colour instead
(remove -t, set background_color to pure green #00FF00) and key it:
  ffmpeg -i cut.mp4 -i beat.mp4 -filter_complex "[1:v]colorkey=0x00FF00:0.25:0.08[k];[0:v][k]overlay" ...
Keying leaves soft or green edges on thin lines, so prefer the alpha .mov.

Keep text inside the safe area: avoid the top ~220 px and bottom ~420 px of a 9:16 reel,
where platform UI and captions sit. Beats are generic diagrams; label them honestly
(for example "illustrative") when they are not measured data.
"""
from manim import *

config.frame_height = 16.0
config.frame_width = 9.0  # vertical frame in Manim units; -r 1080,1920 sets the pixels

PEN = WHITE
ACCENT = "#9FD3FF"
FONT = "Inter"  # SIL Open Font License; falls back to a default sans if missing


class Base(Scene):
    def setup(self):
        self.camera.background_color = BLACK  # ignored when rendering with -t (transparent)


def label(text, size=44, color=PEN):
    return Text(text, font=FONT, font_size=size, color=color)


class PlanTo3D(Base):
    """A flat plan draws on, then lifts into a simple extruded block (~4 s)."""

    def construct(self):
        lift = np.array([1.0, 0.85, 0])
        title = label("plan  →  3D", 64).move_to(UP * 4.6)
        outer = Rectangle(width=5.0, height=3.4, color=PEN, stroke_width=7)
        p1 = Line([-0.5, 1.7, 0], [-0.5, -0.1, 0], color=PEN, stroke_width=5)
        p2 = Line([-0.5, -0.1, 0], [2.5, -0.1, 0], color=PEN, stroke_width=5)
        plan = VGroup(outer, p1, p2).move_to(DOWN * 0.4 - lift * 0.5)
        cap = label("1  draw the plan", 40, ACCENT).next_to(plan, DOWN, buff=0.9)

        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.4)
        self.play(Create(outer), run_time=0.8)
        self.play(Create(p1), Create(p2), FadeIn(cap), run_time=0.6)
        self.wait(0.3)

        corners = [outer.get_corner(c) for c in (UL, UR, DR, DL)]
        walls = VGroup(*[Line(c, c + lift, color=PEN, stroke_width=5) for c in corners])
        top = outer.copy().shift(lift)  # the plan lifted up becomes the top of the block.set_stroke(opacity=0.55)
        cap2 = label("2  lift the walls", 40, ACCENT).move_to(cap)
        self.play(LaggedStart(*[Create(w) for w in walls], lag_ratio=0.15), Create(top),
                  FadeOut(cap), FadeIn(cap2), run_time=0.9)
        self.wait(0.9)
        self.play(FadeOut(VGroup(title, plan, walls, top, cap2)), run_time=0.3)


class VersionTimeline(Base):
    """A horizontal timeline whose versions appear one after another (~4 s)."""

    VERSIONS = ["v1", "v2", "v3", "v4"]  # replace with real, sourced labels only

    def construct(self):
        title = label("versions", 64).move_to(UP * 4.6)
        line = Line(LEFT * 3.4, RIGHT * 3.4, color=PEN, stroke_width=6).move_to(DOWN * 0.2)
        n = len(self.VERSIONS)
        xs = np.linspace(-3.0, 3.0, n)
        self.play(FadeIn(title, shift=DOWN * 0.2), Create(line), run_time=0.7)
        for x, v in zip(xs, self.VERSIONS):
            dot = Dot([x, -0.2, 0], radius=0.16, color=PEN)
            txt = label(v, 44, ACCENT).next_to(dot, UP if list(xs).index(x) % 2 == 0 else DOWN, buff=0.45)
            self.play(GrowFromCenter(dot), FadeIn(txt, shift=UP * 0.15), run_time=0.45)
        self.wait(0.9)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.3)


class DiagramBuild(Base):
    """Boxes and arrows that build up step by step (~4 s)."""

    STEPS = ["input", "check", "output"]

    def construct(self):
        boxes = VGroup()
        for s in self.STEPS:
            b = RoundedRectangle(corner_radius=0.25, width=4.2, height=1.5, color=PEN, stroke_width=6)
            boxes.add(VGroup(b, label(s, 46)))
        boxes.arrange(DOWN, buff=1.1).move_to(DOWN * 0.2)
        self.play(Create(boxes[0][0]), FadeIn(boxes[0][1]), run_time=0.6)
        for a, b in zip(boxes, boxes[1:]):
            arr = Arrow(a.get_bottom(), b.get_top(), buff=0.1, color=ACCENT, stroke_width=6, max_tip_length_to_length_ratio=0.3)
            self.play(GrowArrow(arr), run_time=0.35)
            self.play(Create(b[0]), FadeIn(b[1]), run_time=0.55)
        self.wait(0.9)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.3)
