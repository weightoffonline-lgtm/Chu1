from manim import *

class LogTransform(Scene):
    def rainbow(self, mobj):
        colors = [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE]
        for i, part in enumerate(mobj):
            part.set_color(colors[i % len(colors)])
        return mobj

    def construct(self):
        # ===== DÒNG 1 =====
        line1 = MathTex(r"9^{x+2} = 36,", r"\quad x+2 = \log_9(36)")
        line1.to_edge(LEFT).shift(UP*1.5)
        self.rainbow(line1)

        self.play(Write(line1), run_time=4)
        self.wait(0.5)

        # ===== DÒNG 2 (tách riêng để bay) =====
        x2 = MathTex(r"x+2")
        eq = MathTex("=")
        log = MathTex(r"\log_{9}")
        val = MathTex(r"(36)")

        group2 = VGroup(x2, eq, log, val).arrange(RIGHT, buff=0.2)
        group2.to_edge(LEFT)

        # copy từ dòng 1 để bay xuống
        x2_copy = line1[1][0].copy()   # x+2
        log9_copy = line1[1][2].copy() # 9 trong log
        val36_copy = line1[1][-2].copy() # 36

        self.play(
            x2_copy.animate.move_to(x2),
            log9_copy.animate.move_to(log[0][1]),  # base 9
            val36_copy.animate.move_to(val),
            FadeIn(eq),
            run_time=3
        )

        self.wait(0.5)

        line2 = VGroup(x2_copy, eq, log, val)
        self.rainbow(line2)

        # ===== DÒNG 3 (biến đổi) =====
        log_new = MathTex(r"\log_{3 \times 3}")
        val_new = MathTex(r"(2 \times 2 \times 3 \times 3)")

        group3 = VGroup(x2_copy.copy(), eq.copy(), log_new, val_new)\
                    .arrange(RIGHT, buff=0.2)\
                    .to_edge(LEFT)

        self.rainbow(group3)

        # hiệu ứng "nhấn nhẹ" rồi biến đổi
        self.play(
            Indicate(log, scale_factor=1.1, color=YELLOW),
            run_time=1.5
        )
        self.play(
            Transform(log, log_new),
            run_time=2
        )

        self.play(
            Indicate(val, scale_factor=1.1, color=YELLOW),
            run_time=1.5
        )
        self.play(
            Transform(val, val_new),
            run_time=2
        )

        self.wait(2)
