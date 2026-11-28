from manim import *
"""
Linear Transformations — editable Manim recreation.
Run: manim -pqh manim_scene.py LinearTransformations
The scene is intentionally divided into named chapters so viva explanations
can refer to the mathematics and the corresponding animation code.
"""
class LinearTransformations(Scene):
    BG = "#000000"
    GRID = "#193942"
    GOLD = "#F4C669"
    CORAL = "#F48977"
    MINT = "#6FDCBE"

    def construct(self):
        self.camera.background_color = self.BG
        self.chapter_map()
        self.chapter_rules()
        self.chapter_basis()
        self.chapter_mira()
        self.chapter_determinant()
        self.chapter_summary()

    def heading(self, title):
        h = Text(title, font="DejaVu Serif", font_size=34, color=WHITE)
        h.to_edge(UP, buff=.45).to_edge(LEFT, buff=.65)
        return h

    def plane(self, skew=False):
        # NumberPlane gives a clear coordinate grid. The matrix scene below
        # also uses transformed basis vectors to communicate the new lattice.
        p = NumberPlane(
            x_range=[-2, 5, 1], y_range=[-1, 4, 1],
            x_length=8.0, y_length=4.7,
            background_line_style={"stroke_color": self.GRID, "stroke_width": 1.2},
            axis_config={"color": "#426F79", "stroke_width": 2},
        ).shift(LEFT*2.25 + DOWN*.15)
        return p

    def notes(self, title, lines):
        group = VGroup(
            Text(title, font="DejaVu Serif", font_size=23, color=self.GOLD),
            *[Text(s, font="DejaVu Serif", font_size=19, color=WHITE) for s in lines]
        ).arrange(DOWN, aligned_edge=LEFT, buff=.24)
        group.move_to(RIGHT*4.25 + UP*.1)
        return group

    def chapter_map(self):
        title = self.heading("A map that changes")
        plane = self.plane()
        notes = self.notes("Where does Mira go?", [
            "Start: (1, 2)", "Follow two arrows.", "Predict every point."
        ])
        start = plane.c2p(0, 0)
        end = plane.c2p(3.5, 2.5)
        route = Arrow(start, end, color=self.GOLD, buff=0, stroke_width=5)
        self.play(Write(title), Create(plane), FadeIn(notes), run_time=3)
        self.play(GrowArrow(route), run_time=3)
        self.wait(26)
        self.play(FadeOut(VGroup(title, plane, notes, route)), run_time=1)

    def chapter_rules(self):
        title = self.heading("The rules of the journey")
        plane = self.plane()
        add = self.notes("Addition survives", [
            "T(u + v) = T(u) + T(v)",
            "T maps input vectors",
            "to transformed vectors."
        ])
        u = Arrow(plane.c2p(0,0), plane.c2p(1,0), color=self.CORAL, buff=0)
        v = Arrow(plane.c2p(0,0), plane.c2p(0,2), color=self.MINT, buff=0)
        self.play(Write(title), Create(plane), FadeIn(add), run_time=3)
        self.play(GrowArrow(u), GrowArrow(v), run_time=2)
        self.wait(18)
        scale = self.notes("Scaling survives", ["T(cv) = cT(v)", "c: any real number"])
        self.play(Transform(add, scale), run_time=2)
        self.wait(13)
        origin = self.notes("The origin is fixed", ["T(0) = 0", "Translation moves 0.", "So it is not linear."])
        self.play(Transform(add, origin), run_time=2)
        self.wait(14)
        self.play(FadeOut(VGroup(title, plane, add, u, v)), run_time=1)

    def chapter_basis(self):
        title = self.heading("Two arrows tell the story")
        plane = self.plane()
        notes = self.notes("Columns = destinations", ["A = [ 2   1 ]", "    [ 0   1 ]"])
        e1 = Arrow(plane.c2p(0,0), plane.c2p(1,0), color=self.CORAL, buff=0)
        e2 = Arrow(plane.c2p(0,0), plane.c2p(0,1), color=self.MINT, buff=0)
        formula = MathTex(r"T(xe_1+ye_2)=xT(e_1)+yT(e_2)", color=WHITE).scale(.72)
        formula.to_edge(DOWN, buff=.55)
        self.play(Write(title), Create(plane), FadeIn(notes), run_time=3)
        self.play(GrowArrow(e1), GrowArrow(e2), Write(formula), run_time=3)
        self.wait(31)
        self.play(FadeOut(VGroup(title, plane, notes, e1, e2, formula)), run_time=1)

    def chapter_mira(self):
        title = self.heading("Find Mira’s destination")
        plane = self.plane()
        notes = self.notes("Keep the same recipe", [
            "v = e₁ + 2e₂", "T(v) = (2, 0) + 2(1, 1)",
            "= (2, 0) + (2, 2)", "Arrive at (4, 2)"
        ])
        origin = plane.c2p(0,0)
        east = Arrow(origin, plane.c2p(2,0), color=self.CORAL, buff=0)
        north = Arrow(plane.c2p(2,0), plane.c2p(4,2), color=self.MINT, buff=0)
        result = Arrow(origin, plane.c2p(4,2), color=self.GOLD, buff=0)
        self.play(Write(title), Create(plane), FadeIn(notes), run_time=3)
        self.play(GrowArrow(east), run_time=5)
        self.play(GrowArrow(north), run_time=8)
        self.play(GrowArrow(result), run_time=5)
        self.wait(38)
        self.play(FadeOut(VGroup(title, plane, notes, east, north, result)), run_time=1)

    def chapter_determinant(self):
        title = self.heading("What changed—and what survived?")
        plane = self.plane()
        notes = self.notes("Lengths can change", [
            "|e₁|: 1 → 2", "|e₂|: 1 → √2",
            "Angles can change too.", "Area: 1 → 2",
            "det(A) = 2 × 1 − 1 × 0 = 2",
            "Positive: orientation kept"
        ])
        origin = plane.c2p(0,0)
        a = plane.c2p(2,0)
        b = plane.c2p(3,1)
        c = plane.c2p(1,1)
        patch = Polygon(origin,a,b,c, color=self.MINT, fill_color=self.MINT, fill_opacity=.35)
        self.play(Write(title), Create(plane), FadeIn(notes), run_time=3)
        self.play(Create(patch), run_time=5)
        self.wait(53)
        self.play(FadeOut(VGroup(title, plane, notes, patch)), run_time=1)

    def chapter_summary(self):
        title = self.heading("The map is now yours")
        plane = self.plane()
        notes = self.notes("Three ideas to keep", [
            "1. Preserve combinations",
            "2. Follow basis columns",
            "3. Read the determinant"
        ])
        route = Arrow(plane.c2p(0,0), plane.c2p(4,2), color=self.GOLD, buff=0)
        footer = Text("A matrix is a rule for moving the whole space.",
                      font="DejaVu Serif", font_size=22, color=WHITE)
        footer.to_edge(DOWN, buff=.5).to_edge(LEFT, buff=.65)
        self.play(Write(title), Create(plane), FadeIn(notes), run_time=3)
        self.play(GrowArrow(route), Write(footer), run_time=4)
        self.wait(64)
