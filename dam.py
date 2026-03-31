from manim import *
from gtts import gTTS
import os
import numpy as np
import random

# ---------- AI Voice ----------
voice_text = """
Dams store large amounts of water at a height.
This water has gravitational potential energy.
When released, the water flows rapidly downward.
This kinetic energy spins turbines inside the dam.
The turbines drive generators to produce electricity.
This is how hydroelectric power plants work.
"""

audio_file = "dam_voice.mp3"
if not os.path.exists(audio_file):
    gTTS(text=voice_text).save(audio_file)

# ---------- Scene ----------
class DamPro(Scene):
    def construct(self):
        self.camera.background_color = "#dbefff"

        self.add_sound(audio_file)

        # ---------- Title ----------
        title = Text("Hydroelectric Dam System", font_size=42, color=BLUE)
        self.play(FadeIn(title, shift=UP), run_time=1.5)
        self.wait(1)
        self.play(FadeOut(title))

        # ---------- Ground ----------
        ground = Rectangle(width=14, height=1, color=GREEN, fill_opacity=1).to_edge(DOWN)
        self.add(ground)

        # ---------- Dam ----------
        dam = Polygon(
            [-1, -2, 0],
            [1.2, -2, 0],
            [0.5, 2.5, 0],
            [-0.8, 2.5, 0],
            color=GRAY,
            fill_opacity=0.95
        )
        self.play(DrawBorderThenFill(dam), run_time=2)

        # ---------- Water Reservoir ----------
        water = Rectangle(width=6, height=4, fill_color=BLUE, fill_opacity=0.5).shift(LEFT*4 + UP)
        self.play(FadeIn(water), run_time=2)

        # ---------- Water Particles (FLOW!) ----------
        particles = VGroup()
        for _ in range(80):
            dot = Dot(radius=0.04, color=BLUE_A)
            dot.move_to([
                random.uniform(-7, -2),
                random.uniform(-1, 3),
                0
            ])
            particles.add(dot)

        self.add(particles)

        # Animate flowing water
        for _ in range(40):
            for d in particles:
                d.generate_target()
                d.target.move_to(d.get_center() + np.array([0.2, -0.1, 0]))
            self.play(*[MoveToTarget(d) for d in particles], run_time=0.05)

        # ---------- Turbine ----------
        turbine_center = RIGHT*2 + DOWN*1

        turbine = Circle(radius=0.6, color=YELLOW).move_to(turbine_center)
        blades = VGroup(*[
            Line(turbine_center, turbine_center + RIGHT*0.6).rotate(i * PI/3, about_point=turbine_center)
            for i in range(6)
        ])

        self.play(FadeIn(turbine), FadeIn(blades))

        # Continuous rotation
        self.play(Rotate(blades, angle=6*PI), run_time=4)

        # ---------- Generator ----------
        generator = Rectangle(width=1.8, height=1.2, color=ORANGE, fill_opacity=0.9).next_to(turbine, RIGHT, buff=1)
        shaft = Line(turbine.get_right(), generator.get_left())

        self.play(Create(shaft), FadeIn(generator))

        # ---------- Electricity Pulses ----------
        pulses = VGroup()
        for i in range(5):
            pulse = Dot(color=YELLOW).move_to(generator.get_right())
            pulses.add(pulse)

        self.add(pulses)

        # Animate pulses moving outward
        for _ in range(5):
            self.play(*[
                p.animate.shift(RIGHT*2).set_opacity(0)
                for p in pulses
            ], run_time=0.5)
            for p in pulses:
                p.move_to(generator.get_right())
                p.set_opacity(1)

        # ---------- Labels ----------
        label1 = Text("Water → Motion → Electricity", font_size=32, color=BLUE).to_edge(UP)
        self.play(Write(label1))
        self.wait(3)

        # ---------- Ending ----------
        self.play(FadeOut(label1))
        final = Text("Hydropower = Clean Energy ⚡", font_size=36, color=BLUE)
        self.play(FadeIn(final))
        self.wait(3)

# ---------- Render ----------
if __name__ == "__main__":
    os.system("manim -pqh dam.py DamPro")
