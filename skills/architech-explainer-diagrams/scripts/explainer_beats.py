"""Explainer beat template for Manim Community: a room's dimensions and area.

Every number on screen is computed from WIDTH_M and DEPTH_M, so the label can
never disagree with the source. Beat start times (seconds) come from the voice.

    manim render -ql explainer_beats.py RoomArea                # preview
    manim render -qh --transparent --format mov explainer_beats.py RoomArea
"""
from manim import (DOWN, LEFT, RIGHT, UP, Create, FadeIn, Line, Rectangle,
                   Scene, Text, VGroup, Write, config, smooth)

config.pixel_width, config.pixel_height = 1080, 1920
config.frame_rate = 30
config.frame_height = 16.0
config.frame_width = 9.0

# Source values: replace with the numbers from the drawing, and name the drawing.
WIDTH_M, DEPTH_M = 4.2, 3.6
SOURCE = "Schematic. Dimensions from drawing A-101 rev C"
BEATS = [0.3, 1.6, 2.9, 4.4]  # outline, width, depth, area (seconds)
END = 6.0

NIGHT, ON_DARK, ACCENT = "#171311", "#f3eee6", "#b98d5c"
FONT = "DejaVu Sans"
SCALE = 1.2  # Manim units per metre; keep labels inside the 9-unit width


def dimension(start, end, label, offset):
    """A dimension line with end ticks and a label, offset from the edge."""
    a, b = start + offset, end + offset
    line = Line(a, b, stroke_width=2, color=ON_DARK)
    tick = (offset / max(abs(offset[0]) + abs(offset[1]), 1e-6)) * 0.15
    ticks = VGroup(Line(a - tick, a + tick, stroke_width=2, color=ON_DARK),
                   Line(b - tick, b + tick, stroke_width=2, color=ON_DARK))
    text = Text(label, font=FONT, font_size=30, color=ON_DARK)
    text.next_to(line, offset / max(abs(offset[0]) + abs(offset[1]), 1e-6), buff=0.15)
    return VGroup(line, ticks, text)


class RoomArea(Scene):
    def hold_until(self, t):
        if self.time < t:
            self.wait(t - self.time)

    def construct(self):
        self.camera.background_color = NIGHT
        room = Rectangle(width=WIDTH_M * SCALE, height=DEPTH_M * SCALE,
                         stroke_width=4, color=ON_DARK).shift(UP * 0.8 + LEFT * 0.45)
        w_dim = dimension(room.get_corner(UP + LEFT), room.get_corner(UP + RIGHT),
                          f"{WIDTH_M:.2f} m", UP * 0.45)
        d_dim = dimension(room.get_corner(UP + RIGHT), room.get_corner(DOWN + RIGHT),
                          f"{DEPTH_M:.2f} m", RIGHT * 0.45)
        area = Text(f"{WIDTH_M * DEPTH_M:.1f} m²", font=FONT, font_size=56,
                    color=ACCENT).move_to(room)
        note = Text(SOURCE, font=FONT, font_size=20, color=ON_DARK).next_to(room, DOWN, buff=0.6)

        self.hold_until(BEATS[0])
        self.play(Create(room), run_time=1.0, rate_func=smooth)
        self.hold_until(BEATS[1])
        self.play(Create(w_dim), run_time=0.8, rate_func=smooth)
        self.hold_until(BEATS[2])
        self.play(Create(d_dim), run_time=0.8, rate_func=smooth)
        self.hold_until(BEATS[3])
        self.play(Write(area), FadeIn(note), run_time=0.9, rate_func=smooth)
        self.hold_until(END)
