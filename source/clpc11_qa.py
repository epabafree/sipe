# -*- coding: utf-8 -*-
# Cope Launcher PC 11 (2023): QA (22 of 22).
import charts
from charts import _t
from fmt import steps, final, trap, why, table, p
from clpc11 import P

Q = P.Q["QA"]
SLIP = lambda *o: [(x, "Arithmetic slip.") for x in o]
def T(n): return Q[n]["q"].replace("\n", " ").replace("x^(2)", "x²").replace(" – ", " − ")
def O(n): return [o.replace("\n", " ") for o in Q[n]["opts"]]
INK, MUT = "#111827", "#6b7280"


def _tri():
    C, B, A = (30, 150), (30, 30), (238, 150)
    b = f'<polygon points="{C[0]},{C[1]} {B[0]},{B[1]} {A[0]},{A[1]}" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    for t in (1 / 3, 2 / 3):
        import math
        ang = math.radians(90 * t)  # from CA (horizontal) towards CB (vertical)
        ux, uy = math.cos(ang), -math.sin(ang)
        # meet AB: A + s(B − A)
        ax, ay = A[0] - C[0], A[1] - C[1]; bx, by = B[0] - A[0], B[1] - A[1]
        det = ux * (-by) - uy * (-bx)
        k = (ax * (-by) - ay * (-bx)) / det
        b += f'<line x1="{C[0]}" y1="{C[1]}" x2="{C[0] + k * ux:.1f}" y2="{C[1] + k * uy:.1f}" stroke="{INK}" stroke-width="1.2"/>'
    b += f'<rect x="{C[0]}" y="{C[1] - 10}" width="10" height="10" fill="none" stroke="{MUT}"/>'
    for n, (x, y), (dx, dy) in (("C", C, (-10, 10)), ("B", B, (-10, -2)), ("A", A, (10, 6))):
        b += _t(x + dx, y + dy, n, 13, bold=True)
    b += _t(205, 142, "30°", 11, col=MUT) + _t(45, 52, "60°", 11, col=MUT)
    return charts.raw("sipe_CLPC11_QA_20", 260, 170, b,
                      "Right triangle ABC with the right angle at C, ∠A = 30° and ∠B = 60°; two lines from C trisect the right angle and meet the hypotenuse AB.")


P.qa(1, r"A sequence \(a_1, a_2, \ldots, a_{15}\) satisfies: \(a_1, a_4, a_7, \ldots\) are positive multiples of 3; \(a_2, a_5, a_8, \ldots\) are positive multiples of 4; \(a_3, a_6, a_9, \ldots\) are positive multiples of 5. If \(a_1 < a_2 < \cdots < a_{15}\), the smallest possible value of \(a_1 + a_2 + \cdots + a_{15}\)", O(1), "MCQ", "1", ["Number_System::Factors_and_Divisibility", "Algebra::Progressions_and_Series"], "Medium",
 "Take each term as small as allowed.", steps(("Greedy", p("3, 4, 5, 6, 8, 10, 12, 16, 20, 21, 24, 25, 27, 28, 30.")), ("Sum", p("239, a prime."))) + final("Option 1"),
 why_rows=[("2", "239 is odd."), ("3", "Doesn’t end in 0 or 5."), ("4", "Digit sum 14.")])
P.qa(2, T(2), [], "TITA", "60", ["Arithmetic::Time_Speed_and_Distance"], "Medium",
 "Third car (speed v) starts at t = ½.", steps(("Overtakes", p("v(t − ½) = 40t at t₁ = v/(2(v − 40)); at t₂ = v/(2(v − 50)) for the second.")), ("Gap 1.5 h", p("v = 60: t₁ = 1.5, t₂ = 3 ✓."))) + final("60"))
P.qa(3, T(3), O(3), "MCQ", "3", ["Arithmetic::Mixture_and_Alligation", "Arithmetic::Profit_and_Loss"], "Easy",
 "Milk in 11 litres of the mix.", steps(("Milk", p("6 × 2/3 + 5 × 3/5 = 7 of 11 litres.")), ("Cost", p("7/11 × 55 = 35 per litre.")), ("Profit", p("56 ÷ 35 = 1.6: 60%."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
P.qa(4, T(4).replace("(in m)", "(in cm)"), O(4), "MCQ", "2", ["Number_System::Factors_and_Divisibility"], "Medium",
 "l + b = 26; the area’s primes are exactly 3, 5, 7.", steps(("Try", p("21 × 5 = 105 = 3 × 5 × 7.")), ("Length", p("21."))) + final("Option 2"),
 why_rows=[("1", "15 × 11 has 11."), ("3", "Too long."), ("4", "That’s the area.")])
P.qa(5, r"Which function satisfies \(f\!\left(\dfrac{x + y}{x - y}\right) = \dfrac{f(x) + f(y)}{f(y) - f(x)}\)?", [r"\(f(x) = x\)", r"\(f(x) = -x\)", r"\(f(x) = 2^x\)", r"\(f(x) = x^2\)"], "MCQ", "2", ["Algebra::Functions"], "Easy",
 "Test each.", steps(("f = −x", p(r"Left: \(-\tfrac{x + y}{x - y}\). Right: \(\tfrac{-x - y}{-y + x}\), the same ✓."))) + final("Option 2"),
 why_rows=[("1", "Right side flips sign."), ("3", "Fails at x = 2, y = 1."), ("4", "Fails at x = 2, y = 1.")])
P.qa(6, T(6), [], "TITA", "45", ["Arithmetic::Average"], "Medium",
 "n people, average a.", steps(("First", p("60 − a = 3(n + 1).")), ("Second", p("120 − 2a = 5(n + 2).")), ("Solve", p("n = 4, a = 45."))) + final("45"))
P.qa(7, T(7), [], "TITA", "4", ["Arithmetic::Profit_and_Loss"], "Easy",
 "Value left × 1.2 ≥ cost.", steps(("Days", p("1.2(1 − 0.04d) ≥ 1: d ≤ 4.17, so 4 days."))) + final("4"))
P.qa(8, T(8), O(8), "MCQ", "3", ["Arithmetic::Simple_and_Compound_Interest"], "Medium",
 "Three years multiply by 1.2.", steps(("Factor", p("r³ = 3 ÷ 2.5 = 1.2.")), ("Nine years", p("r⁹ = 1.728: interest 72.8% of principal."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
P.qa(9, T(9), O(9), "MCQ", "3", ["Geometry::Circles"], "Medium",
 "ABCD is a 12 × 9 rectangle in a circle of radius 7.5.", steps(("Coordinates", p("A(−6, 4.5), B(6, 4.5), C(6, −4.5), D(−6, −4.5), P(0, 7.5).")),
       ("Lengths", p("a = b = √(36 + 9) = 3√5; c = d = √(36 + 144) = 6√5.")), ("Ratio", p("1 : 2."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
P.qa(10, T(10), [], "TITA", "1", ["Algebra::Quadratic_Equations"], "Easy",
 "Sum n, product n − 1.", steps(("Squares", p("n² − 2(n − 1) = (n − 1)² + 1, least at n = 1 (roots are real for every n)."))) + final("1"))
P.qa(11, T(11), O(11), "MCQ", "1", ["Arithmetic::Mixture_and_Alligation"], "Easy",
 "Weighted cost.", steps(("Cost", p("(6 × 420 + 7 × 360 + 5 × 300) ÷ 18 = 363.33.")), ("Price", p("× 1.2 = 436."))) + final("Option 1"), why_rows=SLIP("2", "3", "4"))
P.qa(12, T(12), [], "TITA", "100", ["Algebra::Inequalities_and_Absolute_Value"], "Easy",
 "Both positive.", steps(("Answer", p("|X + Y| = X + Y = 100."))) + final("100"))
P.qa(13, T(13), [], "TITA", "8", ["Arithmetic::Time_and_Work"], "Easy",
 "Hima works alternate days.", steps(("Per 2 days", p("2/10 + 1/20 = 1/4.")), ("Days", p("8."))) + final("8"))
P.qa(14, T(14), O(14), "MCQ", "4", ["Algebra::Quadratic_Equations"], "Easy",
 "N rows of s seats.", steps(("Equations", p("Ns = 500, (N − 5)(s + 5) = 450: s = N + 5.")), ("Solve", p("N(N + 5) = 500: N = 20, s = 25."))) + final("Option 4"), why_rows=SLIP("1", "2", "3"))
P.qa(15, T(15), O(15), "MCQ", "4", ["Geometry::Polygons_and_Quadrilaterals"], "Medium",
 "Two sides and 4 km more.", steps(("Point", p("B is the midpoint of the third side from A.")), ("Distance", p("With A = (8, 0) and the hexagon centred at the origin, B = (−6, 2√3): √(196 + 12) = 4√13."))) + final("Option 4"), why_rows=SLIP("1", "2", "3"))
P.qa(16, T(16).replace("S^(2)", "S²"), [r"\(S^2\)", r"\(\dfrac{1}{1 - S^2}\)", r"\(\dfrac{S^2}{1 - 2S}\)", r"\(\dfrac{S^2}{2S - 1}\)"], "MCQ", "4", ["Algebra::Progressions_and_Series"], "Medium",
 "r = 1 − 1/S.", steps(("Squares", p(r"\[\frac{1}{1 - r^2} = \frac{1}{(1 - r)(1 + r)}\]\[= \frac{S}{2 - 1/S} = \frac{S^2}{2S - 1}\]"))) + final("Option 4"), why_rows=SLIP("1", "2", "3"))
P.qa(17, T(17), O(17), "MCQ", "2", ["Modern_Maths::Permutations_and_Combinations"], "Hard",
 "Count ordered splits, then halve.", steps(("Ordered", p("23 × 16 = 368 ways for box 1; drop the 2 with a box empty: 366.")), ("Identical boxes", p("15 is odd, so no split is symmetric: 183."))) + final("Option 2"), why_rows=SLIP("1", "3", "4"))
P.qa(18, T(18), O(18), "MCQ", "1", ["Modern_Maths::Set_Theory"], "Medium",
 "Each buyer takes at most 2 of each brand.", steps(("Buyers", p("C needs 40 buyers; 40 can cover A (70) and B (40) too.")), ("Answer", p("120 − 40 = 80."))) + final("Option 1"), why_rows=SLIP("2", "3", "4"))
P.qa(19, T(19), [], "TITA", "10", ["Arithmetic::Time_Speed_and_Distance"], "Medium",
 "Sonu: 50 m in 4 s.", steps(("Speeds", p("Sonu 12.5 m/s; 350 m takes 28 s, so Ravi does 400 m in 28 s.")), ("500 m", p("Ravi 35 s. Sonu 20 + 250/10 = 45 s.")), ("Gap", p("10 s."))) + final("10"))
P.qa(20, r"In triangle ABC, ∠A = 30°, ∠B = 60° and AB = 10 cm. Find the length (in cm) of the shorter trisector of ∠C." + _tri(), [r"\(\dfrac{5}{\sqrt3}\)", r"\(5\sqrt3\)", r"\(\dfrac{5\sqrt3}{4}\)", r"\(\dfrac{5\sqrt3}{2}\)"], "MCQ", "4", ["Geometry::Triangles"], "Medium",
 "∠C = 90°, trisected into 30°s.", steps(("Sides", p("BC = 5, AC = 5√3.")), ("Trisector", p("The one 30° from CB meets AB making a 90° angle: it is the altitude, 5√3/2. The other is 5."))) + final("Option 4"), why_rows=SLIP("1", "2", "3"))
P.qa(21, T(21), O(21), "MCQ", "4", ["Arithmetic::Time_Speed_and_Distance"], "Medium",
 "Meeting time = TaTv/(Ta + Tv).", steps(("Equation", p("Tv(Tv + 5)/(2Tv + 5) = 10/3: 3Tv² − 5Tv − 50 = 0, Tv = 5.")), ("Answer", p("10 and 5 hours."))) + final("Option 4"), why_rows=SLIP("1", "2", "3"))
P.qa(22, r"Let a, b, c > 1 and x > 0 with \(\log_a x = 48\), \(\log_b x = 80\) and \(\log_{abc} x = 24\). What is \(\log_c x\)?", [], "TITA", "120", ["Algebra::Logarithms_and_Exponents"], "Medium",
 "Flip to base x.", steps(("Add", p(r"\(\log_x abc = \tfrac1{24} = \tfrac1{48} + \tfrac1{80} + \log_x c\).")), ("Solve", p(r"\(\log_x c = \tfrac{1}{120}\), so \(\log_c x = 120\)."))) + final("120"))
