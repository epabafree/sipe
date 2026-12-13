# -*- coding: utf-8 -*-
# Cope Launcher PC 8 (2023): QA (22 of 22).
import charts
from charts import _t
from fmt import steps, final, trap, why, table, p
from clpc08 import P

Q = P.Q["QA"]
SLIP = lambda *o: [(x, "Arithmetic slip.") for x in o]
def T(n): return Q[n]["q"].replace("\n", " ")
def O(n): return [o.replace("\n", " ") for o in Q[n]["opts"]]
INK, MUT = "#111827", "#9ca3af"


def _grid():
    s, x0, y0 = 40, 30, 20                      # 5 × 4 cells
    b = ""
    for i in range(6):
        b += f'<line x1="{x0 + i * s}" y1="{y0}" x2="{x0 + i * s}" y2="{y0 + 4 * s}" stroke="{MUT}" stroke-width="1.2"/>'
    for j in range(5):
        b += f'<line x1="{x0}" y1="{y0 + j * s}" x2="{x0 + 5 * s}" y2="{y0 + j * s}" stroke="{MUT}" stroke-width="1.2"/>'
    for n, (gx, gy), (dx, dy) in (("A", (0, 0), (-12, 14)), ("C", (2, 3), (-12, 16)), ("B", (5, 4), (12, -4))):
        x, y = x0 + gx * s, y0 + (4 - gy) * s
        b += f'<circle cx="{x}" cy="{y}" r="5" fill="{INK}"/>' + _t(x + dx, y + dy, n, 14, bold=True)
    return charts.raw("sipe_CLPC08_QA_13", 260, 200, b,
                      "A street grid 5 blocks wide and 4 blocks tall. A is at the bottom-left corner, B at the top-right corner, and C is 2 blocks right and 3 blocks up from A.")


P.qa(1, r"A sequence of positive integers satisfies \(A_n = A_{n-1} + A_{n-2}\) for n ≥ 3, with \(A_2 < A_1\) and \(A_3^2 - A_2^2 = 65\). What is \(A_6 / A_1\)?", O(1), "MCQ", "2", ["Algebra::Progressions_and_Series", "Number_System::Factors_and_Divisibility"], "Medium",
 "Factor the difference of squares.",
 steps(("Factor", p(r"\(A_3^2 - A_2^2 = A_1(A_1 + 2A_2) = 65\); with \(A_2 < A_1\): \(A_1 = 5, A_2 = 4\).")), ("Run", p("9, 13, 22, 35: 35 ÷ 5 = 7."))) + final("Option 2"),
 why_rows=SLIP("1", "3", "4"))
P.qa(2, "Let X = 888…8 and Y = 555…5, each with n digits (n ≥ 2). If X² + Y² = Z, what is the tens digit of Z?", [], "TITA", "6", ["Number_System::Miscellaneous"], "Easy",
 "Only the last two digits matter.", steps(("Last two", p("88² + 55² ends in 44 + 25 = 69 (n ≥ 2): tens digit 6."))) + final("6"))
P.qa(3, T(3), O(3), "MCQ", "3", ["Geometry::Triangles"], "Easy",
 "Triangle inequality.", steps(("Range", p("x + 21 > 40 and x < 21: x = 20."))) + final("Option 3"), why_rows=[("1", "18 + 21 < 40."), ("2", "19 + 21 = 40."), ("4", "Too short.")])
P.qa(4, T(4), O(4), "MCQ", "1", ["Arithmetic::Time_and_Work"], "Easy",
 "Tank = 72 units: rates 8, 4, 3.", steps(("Filled", p("2 × 15 + 2 × 12 = 54.")), ("Left", p("18 at 4 a minute: 4.5."))) + final("Option 1"), why_rows=SLIP("2", "3", "4"))
P.qa(5, T(5), O(5), "MCQ", "3", ["Geometry::Triangles"], "Hard",
 "Coordinates: A(0, 0), C(3, 0), D(1, 0), B(0, b).",
 steps(("F", p("E = (½, b/2). AE is y = bx; BC is y = b − bx/3. They meet at x = ¾: F = (¾, 3b/4).")),
       ("Areas", p("ABC = 1.5b = 180, so b = 120. EBF = ⅛b = 15."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
P.qa(6, T(6), [], "TITA", "30", ["Number_System::Factors_and_Divisibility"], "Easy",
 "4x ≡ 2 (mod 5).", steps(("x", p("x ≡ 3 (mod 5): 3, 8, …, 148: 30 values, each giving one y."))) + final("30"))
P.qa(7, T(7), [], "TITA", "46", ["Arithmetic::Average"], "Easy",
 "Original average a.", steps(("Equation", p("24a − 4(a/4) = 20(a + 6): 23a = 20a + 120, a = 40.")), ("Answer", p("46."))) + final("46"))
P.qa(8, T(8), [], "TITA", "8", ["Algebra::Functions", "Number_System::Miscellaneous"], "Medium",
 "Put y = 0, then y = 1.",
 steps(("f(0)", p("y = 0: f(x)f(0) = 2f(x), so f(0) = 2.")), ("Recurrence", p("y = 1: f(x + 1) = 2f(x) − f(x − 1), so f is constant 2.")), ("Units", p(r"\(2^{2023}\): 2023 ≡ 3 (mod 4), unit digit 8."))) + final("8"))
P.qa(9, r"If a and b (a > b) are the roots of \((x + 1)^{\log_2 (x + 1)} = 4(x + 1)\), what is a + 2b?", O(9), "MCQ", "1", ["Algebra::Logarithms_and_Exponents"], "Medium",
 r"Take \(\log_2\) of both sides.", steps(("t = log₂(x + 1)", p("t² = 2 + t: t = 2 or −1, so x = 3 or −½.")), ("Answer", p("3 − 1 = 2."))) + final("Option 1"), why_rows=SLIP("2", "3", "4"))
P.qa(10, T(10), O(10), "MCQ", "1", ["Arithmetic::Time_Speed_and_Distance"], "Medium",
 "Equal times: distances in the ratio of speeds.", steps(("Distances", p("40 from A, 20 from B: (b + s) : (b − s) = 2 : 1, so b = 3s.")), ("Answer", p("3 : 1."))) + final("Option 1"), why_rows=SLIP("2", "3", "4"))
P.qa(11, T(11), O(11), "MCQ", "3", ["Arithmetic::Profit_and_Loss"], "Easy",
 "10b + a = 1.75(10a + b).", steps(("Digits", p("33b = 66a: b = 2a. Pairs 12/21, 24/42, 36/63, 48/84.")), ("Option", p("84."))) + final("Option 3"), why_rows=[("1", "Not a reversal."), ("2", "Not a reversal."), ("4", "Not a reversal.")])
P.qa(12, T(12), O(12), "MCQ", "3", ["Arithmetic::Percentages"], "Medium",
 "12 matches are 40%: 30 in all.",
 steps(("Wins needed", p("More than 18 wins: at least 19, so at least 11 of the remaining 18.")), ("Losses", p("At most 7 of the remaining matches."))) + final("Option 3"),
 why_rows=[("1", "Not the maximum."), ("2", "Leaves only 18 wins."), ("4", "Too many.")])
P.qa(13, "In the street grid below, roads run along the lines; A, B and C are houses at junctions and no diagonal moves are allowed. How many shortest paths go from A to B via C?" + _grid(), [], "TITA", "40", ["Modern_Maths::Permutations_and_Combinations"], "Easy",
 "Multiply the two legs.", steps(("A to C", p("2 right, 3 up: C(5, 2) = 10.")), ("C to B", p("3 right, 1 up: 4.")), ("Total", p("40."))) + final("40"))
P.qa(14, T(14), O(14), "MCQ", "1", ["Arithmetic::Mixture_and_Alligation"], "Medium",
 "Milk: 2/3, 5/9, 4/9.", steps(("Mix", p("Average milk 15/27 = 5/9.")), ("Replace", p("5/9 (1 − f) = ½: f = 1/10."))) + final("Option 1"), why_rows=SLIP("2", "3", "4"))
P.qa(15, r"Three identical circles intersect so that their centres form an equilateral triangle of area \(\sqrt3\) sq. cm. If \(\dfrac{\text{area of a circle}}{\text{area of the triangle}} \le \dfrac{4\pi}{\sqrt3}\), what is the radius (in cm) of each circle?", O(15), "MCQ", "3", ["Geometry::Circles"], "Medium",
 "The triangle’s side is 2.",
 steps(("Upper", p(r"\(\pi r^2 / \sqrt3 \le 4\pi/\sqrt3\): r ≤ 2.")), ("Lower", p("The circles meet, so 2r ≥ 2: r ≥ 1."))) + final("Option 3"),
 why_rows=[("1", "Only one value."), ("2", "Only one value."), ("4", "Breaks the area condition.")])
P.qa(16, T(16), [], "TITA", "35", ["Number_System::Remainders"], "Medium",
 "Sort by remainder mod 3.",
 steps(("Classes", p("10k + 5 for k = 0–99: remainder 0 for 33 numbers, 1 for 33, 2 for 34.")), ("Pick", p("All 34 of remainder 2, plus one multiple of 3: 35."))) + final("35"))
P.qa(17, T(17), O(17), "MCQ", "3", ["Arithmetic::Time_Speed_and_Distance"], "Medium",
 "T2 catches T1 first.", steps(("Catch", p("40 km gap at 10:00, closing at 20: 12:00, 200 km from A.")), ("Meet T3", p("100 km at 150: 40 minutes, 12:40."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
P.qa(18, T(18), O(18), "MCQ", "1", ["Arithmetic::Percentages"], "Easy",
 "Weighted sum ≥ 75.", steps(("Equation", p("0.25e + 18 + 36 ≥ 75: e ≥ 84."))) + final("Option 1"), why_rows=SLIP("2", "3", "4"))
P.qa(19, T(19), O(19), "MCQ", "2", ["Algebra::Quadratic_Equations"], "Easy",
 "Roots r and r + 4.", steps(("Equation", p("r(r + 4) − (2r + 4) = 11: r² + 2r − 15 = 0, r = 3 or −5.")), ("Product", p("21 or 5."))) + final("Option 2"), why_rows=SLIP("1", "3", "4"))
P.qa(20, T(20), [], "TITA", "96", ["Geometry::Polygons_and_Quadrilaterals"], "Easy",
 "The diagonal is a diameter.", steps(("Sides", p("16 and 12: area 192.")), ("Midpoints", p("Half: 96."))) + final("96"))
P.qa(21, T(21), O(21), "MCQ", "2", ["Arithmetic::Time_Speed_and_Distance"], "Medium",
 "B: 8, 10, 12, … for 10 s each.",
 steps(("A", p("75 s.")), ("B", p("80 + 100 + 120 + 140 + 160 + 180 = 780 m in 60 s; 120 m at 20 m/s: 6 s. 66 s.")), ("Ratio", p("75 : 66 = 25 : 22."))) + final("Option 2"), why_rows=SLIP("1", "3", "4"))
P.qa(22, T(22), [], "TITA", "68", ["Arithmetic::Time_and_Work"], "Easy",
 "Count in rooms.", steps(("Done", p("A 50/12, B 48/16 = 3.")), ("Left", p("10 − 25/6 − 3 = 17/6 rooms at 1/24 a room per hour: 68."))) + final("68"))
