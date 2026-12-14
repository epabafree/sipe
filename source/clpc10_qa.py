# -*- coding: utf-8 -*-
# Cope Launcher PC 10 (2023): QA (22 of 22).
import charts
from charts import _t
from fmt import steps, final, trap, why, table, p
from clpc10 import P

Q = P.Q["QA"]
SLIP = lambda *o: [(x, "Arithmetic slip.") for x in o]
def T(n): return Q[n]["q"].replace("\n", " ").replace("x^(2)", "x²").replace(" – ", " − ")
def O(n): return [o.replace("\n", " ") for o in Q[n]["opts"]]
INK, MUT, SH = "#111827", "#6b7280", "#cbd5e1"


def _tri():
    A, B, C = (20, 200), (90, 20), (300, 200)
    lerp = lambda u, v, t: (u[0] + (v[0] - u[0]) * t, u[1] + (v[1] - u[1]) * t)
    D, E = lerp(A, B, .5), lerp(A, C, .5)
    Qp, F, N = lerp(B, C, .25), lerp(B, C, .5), lerp(B, C, .75)
    Pp, M = lerp(A, C, .25), lerp(A, C, .75)
    G = lerp(D, E, .5)
    pt = lambda *ps: " ".join(f"{x:.1f},{y:.1f}" for x, y in ps)
    b = f'<polygon points="{pt(Pp, G, E)}" fill="{SH}"/>'
    b += f'<polygon points="{pt(A, B, C)}" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    for u, v in ((D, E), (Pp, Qp), (E, F), (M, N)):
        b += f'<line x1="{u[0]:.1f}" y1="{u[1]:.1f}" x2="{v[0]:.1f}" y2="{v[1]:.1f}" stroke="{INK}" stroke-width="1.3"/>'
    for n, (x, y), (dx, dy) in (("A", A, (-10, 6)), ("B", B, (-6, -6)), ("C", C, (10, 6)), ("D", D, (-12, 0)), ("E", E, (0, 16)), ("P", Pp, (0, 16)),
                                ("M", M, (0, 16)), ("Q", Qp, (10, -4)), ("F", F, (10, -4)), ("N", N, (10, -4)), ("G", G, (-12, -2))):
        b += _t(x + dx, y + dy, n, 13, bold=True)
    return charts.raw("sipe_CLPC10_QA_17", 320, 225, b,
                      "Triangle ABC with base AC. D is the midpoint of AB and DE is parallel to BC, meeting AC at E. Q, F, N split BC into four equal parts; lines through them parallel to AB meet AC at P, E and M. PQ crosses DE at G; triangle PGE is shaded.")


def _rect():
    s, x0, y0 = 25, 30, 20
    X = lambda x: x0 + x * s
    Y = lambda y: y0 + (8 - y) * s
    pt = lambda *ps: " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in ps)
    b = f'<polygon points="{pt((0, 0), (2, 8), (3, 6))}" fill="{SH}"/><polygon points="{pt((6, 0), (4, 8), (3, 6))}" fill="{SH}"/>'
    b += f'<rect x="{X(0)}" y="{Y(8)}" width="{6 * s}" height="{8 * s}" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    for u, v in (((0, 0), (2, 8)), ((0, 0), (4, 8)), ((6, 0), (2, 8)), ((6, 0), (4, 8))):
        b += f'<line x1="{X(u[0])}" y1="{Y(u[1])}" x2="{X(v[0])}" y2="{Y(v[1])}" stroke="{INK}" stroke-width="1.3"/>'
    for n, (x, y), (dx, dy) in (("A", (0, 8), (-10, 0)), ("D", (6, 8), (10, 0)), ("B", (0, 0), (-10, 10)), ("C", (6, 0), (10, 10)), ("E", (2, 8), (0, -6)), ("F", (4, 8), (0, -6))):
        b += _t(X(x) + dx, Y(y) + dy, n, 13, bold=True)
    b += _t(X(3), Y(0) + 18, "6 cm", 11, col=MUT) + _t(X(0) - 18, Y(4), "8", 11, col=MUT)
    return charts.raw("sipe_CLPC10_QA_21", 220, 245, b,
                      "Rectangle ABCD, 6 cm wide (AD) and 8 cm tall, with E and F trisecting AD. Lines join B to E and F, and C to E and F; BF and CE cross. The two thin triangles B-E-crossing and C-F-crossing are shaded.")


P.qa(1, T(1), O(1), "MCQ", "1", ["Arithmetic::Time_Speed_and_Distance"], "Hard",
 "Try the largest speed first.",
 steps(("A", p("1,000 m at 5 m/s: 200 s, 20 lengths.")), ("B at 4", p("Speeds 5 : 4 in a 50 m pool: they are level every 100/9 s, 18 times up to A’s finish (counting the touch at the finish wall).")),
       ("Answer", p("4 is the largest that gives 18 and lets A win."))) + final("Option 1"),
 why_rows=[("2", "3 m/s gives 16."), ("3", "2 m/s also gives 18, but 4 is larger."), ("4", "1 m/s gives 16.")])
P.qa(2, T(2), [], "TITA", "360", ["Geometry::Polygons_and_Quadrilaterals"], "Easy",
 "ABE has base AB and height the hexagon’s width.", steps(("Ratio", p(r"\(\tfrac12 \cdot s \cdot \sqrt3 s = \tfrac{\sqrt3}{2} s^2\), a third of \(\tfrac{3\sqrt3}{2} s^2\).")), ("Answer", p("3 × 120 = 360."))) + final("360"))
P.qa(3, T(3), [], "TITA", "2", ["Algebra::Quadratic_Equations"], "Easy",
 "Sign change between 5 and 6.", steps(("Condition", p("f(5) f(6) < 0: (p − 15)(p − 12) < 0.")), ("Values", p("13, 14: 2."))) + final("2"))
P.qa(4, T(4), O(4), "MCQ", "2", ["Number_System::Factors_and_Divisibility"], "Medium",
 "(12N + 39 − 432) × 24 = 288N − 9,432.", steps(("Divisibility", p("25x2536 + 9,432 must be a multiple of 288 (8 and 9 and 4).")), ("x = 4", p("2,542,536 + 9,432 = 2,551,968 = 288 × 8,861."))) + final("Option 2"), why_rows=SLIP("1", "3", "4"))
P.qa(5, T(5), O(5), "MCQ", "2", ["Arithmetic::Mixture_and_Alligation"], "Easy",
 "Water falls to 75% each time.", steps(("Water", p("5/9 → target 5/16: (3/4)^k = 9/16, k = 2."))) + final("Option 2"), why_rows=SLIP("1", "3", "4"))
P.qa(6, T(6), [], "TITA", "5", ["Geometry::Polygons_and_Quadrilaterals"], "Medium",
 "A cyclic parallelogram is a rectangle.", steps(("Shape", p("Diagonal 3√2 and unit tiles: a 3 × 3 square cut into 9 unit squares.")), ("Count", p("Each diagonal crosses 3 squares; they share the centre: 5."))) + final("5"))
P.qa(7, T(7), O(7), "MCQ", "4", ["Algebra::Functions"], "Easy",
 "[x − 2] = [x] − 2.", steps(("Subtract", p("2[x] + 3 − 2[x] + 4 − 5 = 2."))) + final("Option 4"), why_rows=SLIP("1", "2", "3"))
P.qa(8, T(8), O(8), "MCQ", "2", ["Algebra::Linear_Equations"], "Medium",
 "Add the two purchases.", steps(("Equations", p("pP + aA = 65 and aP + pA = 35, with p + a = 40.")), ("Add", p("40(P + A) = 100: 2.5."))) + final("Option 2"), why_rows=SLIP("1", "3", "4"))
P.qa(9, T(9), O(9), "MCQ", "4", ["Geometry::Circles", "Geometry::Polygons_and_Quadrilaterals"], "Easy",
 "Diagonals 20 and 20√3.", steps(("Areas", p("π·10² and π·(10√3)²: 100π and 300π.")), ("Difference", p("200π."))) + final("Option 4"), why_rows=SLIP("1", "2", "3"))
P.qa(10, r"If x and y are integers of opposite signs with \((x + 2)^2 : y^2 = 49 : 16\) and \((x - 2)^2 : (y - 2)^2 = 1 : 4\), what is \(x^2 : y^2\)?", O(10), "MCQ", "3", ["Algebra::Linear_Equations"], "Medium",
 "Take square roots with signs.", steps(("Try", p("x + 2 = 7k, y = ±4k; 2(x − 2) = ±(y − 2). x = 5, y = −4 fits.")), ("Answer", p("25 : 16."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
P.qa(11, T(11), O(11), "MCQ", "4", ["Modern_Maths::Permutations_and_Combinations"], "Medium",
 "b + c = a − 28.", steps(("Count", p("b + c = k with b, c ≤ 3 has 7 − k solutions. k = −1, 0, 1, 2: 8 + 7 + 6 + 5 = 26."))) + final("Option 4"), why_rows=SLIP("1", "2", "3"))
P.qa(12, T(12), O(12), "MCQ", "3", ["Arithmetic::Time_Speed_and_Distance"], "Easy",
 "Equal distances: harmonic mean.", steps(("Equation", p("3/16 = 1/20 + 1/v + 1/12: 1/v = 13/240, v = 18.46."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
P.qa(13, T(13), O(13), "MCQ", "1", ["Algebra::Progressions_and_Series", "Arithmetic::Average"], "Easy",
 "The removed ranks are symmetric about 9.", steps(("Removed", p("3 and 15, 7 and 11, and 9 average to the 9th term, which is A.")), ("Answer", p("B = A."))) + final("Option 1"), why_rows=[("2", "Mean unchanged."), ("3", "Mean unchanged."), ("4", "Symmetry settles it.")])
P.qa(14, r"Find the first term of the 37th bracket of the series \[(1) + (7 + 7^2 + 7^3)\]\[+ (7^4 + \cdots + 7^8)\]\[+ (7^9 + \cdots + 7^{15}) + \cdots\]", [r"\(7^{2701}\)", r"\(7^{1073}\)", r"\(7^{901}\)", r"\(7^{1296}\)"], "MCQ", "4", ["Algebra::Progressions_and_Series"], "Easy",
 "Bracket sizes 1, 3, 5, …", steps(("Exponent", p("Before bracket n come (n − 1)² terms, so it starts at 7 to the (n − 1)²: 36² = 1,296."))) + final("Option 4"), why_rows=SLIP("1", "2", "3"))
P.qa(15, T(15), [], "TITA", "2500", ["Arithmetic::Time_and_Work"], "Medium",
 "Pay by days worked.", steps(("Men", p("One joins each day for 15 days: 15 men, 1 + 2 + … + 15 = 120 man-days.")), ("Pay", p("Rs. 20,000 ÷ 120 per man-day; the first man worked 15 days: 2,500."))) + final("2500"))
P.qa(16, T(16), O(16), "MCQ", "2", ["Arithmetic::Profit_and_Loss"], "Easy",
 "Chain the factors.", steps(("Factor", p("1.2 × 1.1 × 1.05 × 1.25 × 0.96 = 1.6632.")), ("Cost", p("16,632 ÷ 1.6632 = 10,000."))) + final("Option 2"), why_rows=SLIP("1", "3", "4"))
P.qa(17, "In triangle ABC, DE is parallel to BC with AD : DB = 1 : 1. Lines PQ, EF and MN are parallel to AB, with BQ : QF : FN : NC = 1 : 1 : 1 : 1. What is the ratio of the area of triangle PGE to that of triangle ABC?" + _tri(), O(17), "MCQ", "1", ["Geometry::Triangles"], "Medium",
 "PGE has sides parallel to ABC’s.", steps(("Similar", p("PG ∥ AB, GE ∥ BC, PE on AC: PGE ~ ABC.")), ("Scale", p("PE = AC/4 (P and E are a quarter and a half of the way along).")), ("Area", p("1/16."))) + final("Option 1"), why_rows=SLIP("2", "3", "4"))
P.qa(18, T(18), [], "TITA", "11", ["Number_System::Factorials"], "Easy",
 "Is there a multiple of 3 from n + 1 to m?", steps(("Count", p("15 pairs in all; failing ones have no 3 or 6 in (n, m]: (1, 2), (3, 4), (3, 5), (4, 5). 15 − 4 = 11."))) + final("11"))
P.qa(19, T(19), [], "TITA", "884", ["Arithmetic::Mixture_and_Alligation", "Arithmetic::Profit_and_Loss"], "Medium",
 "Sold at cost price per kg, yet 30% profit.", steps(("Cost", p("(9 × 5 + 13 × 7) ÷ 12 = 34/3 per kg.")), ("Adulterant", p("18 kg is 30% of the wheat: 60 kg wheat, 78 kg sold.")), ("Revenue", p("78 × 34/3 = 884."))) + final("884"))
P.qa(20, r"If p, q, r are positive reals, what is the minimum of \[\frac{(q + r)^2}{3qr} + \frac{(r + p)^2}{3pr} + \frac{(p + q)^2}{3pq}?\]", [], "TITA", "4", ["Algebra::Inequalities_and_Absolute_Value"], "Easy",
 "Each (a + b)² ≥ 4ab.", steps(("Bound", p("Each term ≥ 4/3; the sum ≥ 4, reached at p = q = r."))) + final("4"))
P.qa(21, "ABCD is a 6 cm × 8 cm rectangle (AD = 6) with AE = EF = FD = 2 cm. What is the area (in sq. cm) of the shaded region?" + _rect(), [], "TITA", "12", ["Geometry::Coordinate_Geometry", "Geometry::Triangles"], "Medium",
 "Use coordinates with B at the origin.", steps(("Crossing", p("BF and CE meet at (3, 6).")), ("Triangles", p("B(0, 0), E(2, 8), (3, 6): 6. C(6, 0), F(4, 8), (3, 6): 6.")), ("Total", p("12."))) + final("12"))
P.qa(22, T(22).replace("a^(2)", "a²").replace("b^(2)", "b²"), O(22), "MCQ", "4", ["Number_System::Factors_and_Divisibility"], "Easy",
 "(a − b)(a + b) = 1294.", steps(("Parity", p("Both factors have the same parity, so the product is odd or a multiple of 4. 1,294 ≡ 2 (mod 4): none."))) + final("Option 4"), why_rows=[("1", "None exist."), ("2", "None exist."), ("3", "None exist.")])
