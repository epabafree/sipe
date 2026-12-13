# -*- coding: utf-8 -*-
# Cope Launcher PC 7 (2023): QA (22 of 22).
import charts
from charts import _t
from fmt import steps, final, trap, why, table, p
from clpc07 import P

Q = P.Q["QA"]
SLIP = lambda *o: [(x, "Arithmetic slip.") for x in o]
def T(n): return Q[n]["q"].replace("\n", " ")
def O(n): return [o.replace("\n", " ") for o in Q[n]["opts"]]
INK, MUT = "#111827", "#6b7280"


def _fig():
    cx, cy, r = 130, 118, 92
    k = r * 3 ** 0.5 / 2                 # half of PQ
    Ay = cy - r / 2                      # PQ lies r/2 above the centre
    Px, Qx = cx - k, cx + k
    Ry, Cy = cy - r, cy + r
    h = (Cy - Ay) / 2
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="1.5"/>'
    b += f'<polygon points="{Px:.1f},{Ay:.1f} {Qx:.1f},{Ay:.1f} {cx:.1f},{Ry:.1f}" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    b += f'<polygon points="{cx:.1f},{Ay:.1f} {cx + h:.1f},{Ay + h:.1f} {cx:.1f},{Cy:.1f} {cx - h:.1f},{Ay + h:.1f}" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    b += f'<line x1="{cx}" y1="{Ry:.1f}" x2="{cx}" y2="{Ay:.1f}" stroke="{MUT}" stroke-dasharray="4 3"/>'
    for n, (x, y), (dx, dy) in (("P", (Px, Ay), (-10, 4)), ("Q", (Qx, Ay), (10, 4)), ("R", (cx, Ry), (0, -8)), ("A", (cx, Ay), (9, -6)),
                                ("B", (cx + h, Ay + h), (10, 4)), ("C", (cx, Cy), (0, 16)), ("D", (cx - h, Ay + h), (-10, 4))):
        b += _t(x + dx, y + dy, n, 13, bold=True)
    b += _t(Px + 30, Ay - 5, "30°", 11)
    return charts.raw("sipe_CLPC07_QA_20", 260, 236, b,
                      "Circle with isosceles triangle PQR inscribed, base PQ horizontal above the centre with midpoint A. A square ABCD hangs below A, with C on the circle directly below A.")


P.qa(1, T(1), O(1), "MCQ", "3", ["Arithmetic::Time_Speed_and_Distance"], "Medium",
 "Meeting halfway round needs the slower runner to cover half a lap mod 1.",
 steps(("Same direction", p("First meeting after the faster gains one lap; the slower has run v₁/(v₂ − v₁) laps. 17, 19: 8.5 ✓. 12, 20: 1.5 ✓. 18, 24: 3 (back at start).")),
       ("Opposite", p("Slower runs v₁/(v₁ + v₂) laps: 15, 15 gives ½ ✓; 18, 24 gives 3/7.")), ("Answer", p("18 and 24 never meet first opposite the start."))) + final("Option 3"),
 why_rows=[("1", "Works running the same way."), ("2", "Works running the same way."), ("4", "Works running opposite ways.")])
P.qa(2, T(2), O(2), "MCQ", "2", ["Modern_Maths::Permutations_and_Combinations"], "Easy",
 "Lead digit 5–8.", steps(("Count", p("4 × 5 × 4 × 3 × 2 = 480."))) + final("Option 2"), why_rows=SLIP("1", "3", "4"))
P.qa(3, T(3), O(3), "MCQ", "3", ["Geometry::Triangles"], "Hard",
 "Base parts a and 5a, height 7: area 21a.",
 steps(("Cut", p("The bisecting segment lies in the larger part. The piece cut off is similar to the 5a-part triangle (area 17.5a) and must have area 10.5a.")),
       ("Length", p(r"Scale \(\sqrt{0.6}\): length \(7\sqrt{0.6} \approx 5.42\)."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
P.qa(4, T(4), O(4), "MCQ", "2", ["Arithmetic::Profit_and_Loss"], "Medium",
 "Cost c per kg; price 1.2c.",
 steps(("Paid for", p("5 + 12 + 17 + 9 + 30 + 56 = 129 kg.")), ("Handed over", p("5 + 13 + 18 + 9 + 32 + 58 = 135 kg.")), ("Profit", p("1.2 × 129 ÷ 135 = 1.1467: 14.67%."))) + final("Option 2"),
 why_rows=SLIP("1", "3", "4"))
P.qa(5, r"If x, y, z are distinct positive reals, none equal to 1, with \[(\log_y x \log_z x - 1) + (\log_x y \log_z y - 1)\]\[+ (\log_x z \log_y z - 1) = 0,\] what is 3xyz?", O(5), "MCQ", "2", ["Algebra::Logarithms_and_Exponents"], "Hard",
 "Use a = ln x, b = ln y, c = ln z.",
 steps(("Rewrite", p(r"\(\tfrac{a^2}{bc} + \tfrac{b^2}{ac} + \tfrac{c^2}{ab} = 3\), so \(a^3 + b^3 + c^3 = 3abc\).")),
       ("Factor", p("With a, b, c distinct, a + b + c = 0: xyz = 1.")), ("Answer", p("3."))) + final("Option 2"), why_rows=SLIP("1", "3", "4"))
P.qa(6, T(6), [r"\(4\tfrac35\)", r"\(5\tfrac25\)", r"\(4\tfrac9{20}\)", r"\(5\tfrac{11}{20}\)"], "MCQ", "2", ["Arithmetic::Time_and_Work"], "Hard",
 "Rates 1/10, 1/15, 1/18.",
 steps(("All three", p("2/9 a day until 1/3 is left (A + B’s two days): 3 days.")), ("A + B", p("1/6 a day until 1/10 is left: (1/3 − 1/10) ÷ 1/6 = 1.4 days.")), ("A", p("1 day. Total 5.4 = 5⅖."))) + final("Option 2"),
 why_rows=SLIP("1", "3", "4"))
P.qa(7, T(7), [], "TITA", "49", ["Geometry::Polygons_and_Quadrilaterals"], "Easy",
 "Place them side by side.", steps(("Fit", p("4 × 5 and 3 × 4 side by side make 7 × 5, which fits in a 7 × 7 square. 6 × 6 can’t hold them.")), ("Area", p("49."))) + final("49"))
P.qa(8, r"What is the sum of all distinct real roots of \(|2x^2 - 5x + 3| + 4x - 6 = 0\)?", O(8), "MCQ", "1", ["Algebra::Inequalities_and_Absolute_Value"], "Medium",
 "Need 6 − 4x ≥ 0.",
 steps(("Outside (1, 1.5)", p("2x² − x − 3 = 0: x = 1.5 or −1, both valid.")), ("Inside", p("2x² − 9x + 9 = 0: 1.5 or 3, neither strictly inside.")), ("Sum", p("0.5."))) + final("Option 1"),
 why_rows=SLIP("2", "3", "4"))
P.qa(9, T(9), O(9), "MCQ", "2", ["Number_System::Factors_and_Divisibility", "Arithmetic::Percentages"], "Medium",
 "Present: 13/20 of A, 8/25 of B, 6/25 of C.", steps(("Least", p("A = 20, B = 25, C = 25: 13 + 8 + 6 = 27."))) + final("Option 2"), why_rows=SLIP("1", "3", "4"))
P.qa(10, r"What is the area of the region bounded by \(y = |x - 2|\) and \(y = 4 - |x|\)?", [], "TITA", "6", ["Geometry::Coordinate_Geometry"], "Medium",
 "Sketch both V shapes.",
 steps(("Corners", p("They meet at (−1, 3) and (3, 1); the region’s other corners are (0, 4) and (2, 0): a rectangle.")), ("Area", p(r"Sides \(\sqrt2\) and \(3\sqrt2\): 6."))) + final("6"))
P.qa(11, r"If \(f(x) = 2^x - 2^{-x}\), what is \(2f(x) - 5f(x - 1) + 2f(x - 2)\)?", [], "TITA", "0", ["Algebra::Functions"], "Medium",
 "Split the two exponentials.",
 steps(("Positive part", p(r"\(2^x(2 - \tfrac52 + \tfrac12) = 0\).")), ("Negative part", p(r"\(-2^{-x}(2 - 10 + 8) = 0\)."))) + final("0"))
P.qa(12, T(12), O(12), "MCQ", "3", ["Arithmetic::Simple_and_Compound_Interest"], "Easy",
 "Manish M; Kamal 1.25M.", steps(("Interest", p("1.25M × 0.21 + M × 0.44 = 0.7025M = 1,967: M = 2,800.")), ("Total", p("2,800 + 3,500 = 6,300."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
P.qa(13, T(13), [], "TITA", "340", ["Geometry::Polygons_and_Quadrilaterals"], "Easy",
 "The 80 m side is the height.",
 steps(("Sides", p("(2a + 60)/2 × 80 = 6,400: a = 50, so 50 and 110; slant √(60² + 80²) = 100.")), ("Perimeter", p("50 + 110 + 80 + 100 = 340."))) + final("340"))
P.qa(14, r"If a, b, c are non-negative and \(a^3 + b^3 + c^3 = 15\), what is the maximum of \(a^2 b^2 c^2\)?", O(14), "MCQ", "3", ["Algebra::Inequalities_and_Absolute_Value"], "Medium",
 "AM–GM on the cubes.", steps(("Max", p(r"abc is largest when each cube is 5: \((abc)^2 = 5^2 = 25\)."))) + final("Option 3"),
 why_rows=[("1", "Slip."), ("2", "That’s abc³ wrongly."), ("4", "That’s (abc)³.")])
P.qa(15, T(15), [], "TITA", "71", ["Number_System::Factors_and_Divisibility"], "Medium",
 "Running sums divisible by 1, 2, 3, 4, 5.",
 steps(("Total", p("355, divisible by 5.")), ("Last", p("The first four must sum to a multiple of 4: 355 − last ≡ 0 (mod 4), so last ≡ 3: 71 (or 67). Checking orders, only 71 works all the way."))) + final("71"))
P.qa(16, r"The least integer a for which \(x^2 - 2x(a + 4) + 8 + a^2 = 0\) has two distinct real roots is", [], "TITA", "0", ["Algebra::Quadratic_Equations"], "Easy",
 "Discriminant > 0.", steps(("Condition", p(r"\((a + 4)^2 - (8 + a^2) > 0\): 8a + 8 > 0, a > −1.")), ("Least", p("0."))) + final("0"))
P.qa(17, T(17), [], "TITA", "120", ["Arithmetic::Time_Speed_and_Distance"], "Medium",
 "Third car averages v + 10.",
 steps(("Equations", p(r"\(\tfrac dv - \tfrac d{v+20} = 1\) and \(\tfrac dv - \tfrac d{v+10} = \tfrac35\).")), ("Solve", p("v = 40, d = 120."))) + final("120"))
P.qa(18, r"If the ratio of the sums of n terms of two arithmetic progressions is \(\tfrac{3 + n}{7}\), what is the ratio of their sixth terms?", O(18), "MCQ", "3", ["Algebra::Progressions_and_Series"], "Medium",
 "Sixth term ratio = sum-of-11-terms ratio.", steps(("n = 11", p("(3 + 11)/7 = 2: 2 : 1."))) + final("Option 3"), why_rows=[("1", "Uses n = 6."), ("2", "Slip."), ("4", "It can be found.")])
P.qa(19, T(19), [], "TITA", "96", ["Arithmetic::Mixture_and_Alligation"], "Medium",
 "Swap x so each ends with the same mix.", steps(("Formula", p("x = 240 × 160 ÷ 400 = 96."))) + final("96"))
P.qa(20, "Triangle PQR is isosceles with PR = RQ, base PQ = 8 cm and ∠RPQ = 30°, inscribed in a circle. A square ABCD has A at the midpoint of PQ and C on the circle, directly below A. Find the area (in sq. cm) of the square." + _fig(), O(20), "MCQ", "2", ["Geometry::Circles", "Geometry::Triangles"], "Medium",
 "RC is a diameter through A.",
 steps(("Circle", p(r"∠R = 120°, so R = PQ ÷ (2 sin 120°) = 8/√3; RA = 4 tan 30° = 4/√3.")), ("AC", p(r"2R − RA = 12/√3 = \(4\sqrt3\).")), ("Square", p("Diagonal AC: area 48 ÷ 2 = 24."))) + final("Option 2"),
 why_rows=SLIP("1", "3", "4"))
P.qa(21, r"For natural x, the solution set of \((x!)^2 - x! - 552 \ge 0\) is", O(21), "MCQ", "4", ["Algebra::Quadratic_Equations", "Number_System::Factorials"], "Easy",
 "Factor in x!.", steps(("Factor", p("(x! − 24)(x! + 23) ≥ 0: x! ≥ 24, x ≥ 4."))) + final("Option 4"), why_rows=[("1", "Wrong direction."), ("2", "Wrong direction."), ("3", "Wrong direction.")])
P.qa(22, T(22), O(22), "MCQ", "3", ["Arithmetic::Time_and_Work"], "Easy",
 "Equal pages.", steps(("Equation", p("10(7m + 5f) = 11(2m + 10f): 48m = 60f, m = 1.25f.")), ("Answer", p("25% more."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
