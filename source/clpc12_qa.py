# -*- coding: utf-8 -*-
# Cope Launcher PC 12 (2023): QA (20 of 22; Q3 and Q14 left out).
import charts
from charts import _t
from fmt import steps, final, trap, why, table, p
from clpc12 import P

Q = P.Q["QA"]
SLIP = lambda *o: [(x, "Arithmetic slip.") for x in o]
def T(n): return Q[n]["q"].replace("\n", " ").replace("x^(2)", "x²").replace(" – ", " − ")
def O(n): return [o.replace("\n", " ") for o in Q[n]["opts"]]
INK, MUT, SH = "#111827", "#6b7280", "#cbd5e1"


def _lattice():
    rows = ["F", "AA", "NNN", "AAAA", "TTT", "II", "C"]
    dx, dy, cx = 56, 27, 140
    pos = {}
    for r, row in enumerate(rows):
        n = len(row)
        for k, ch in enumerate(row):
            pos[(r, k)] = (cx + (k - (n - 1) / 2) * dx, 18 + r * dy, ch)
    b = ""
    for (r, k), (x, y, ch) in pos.items():
        for (r2, k2) in ((r + 1, k), (r + 1, k + 1), (r + 1, k - 1)):
            if (r2, k2) in pos:
                x2, y2, _ = pos[(r2, k2)]
                if abs(abs(x2 - x) - dx / 2) < 1:
                    b += f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{MUT}" stroke-width="1.2"/>'
    for (r, k), (x, y, ch) in pos.items():
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="#fff" stroke="{INK}"/>' + _t(x, y + 4, ch, 12, bold=True)
    return charts.raw("sipe_CLPC12_QA_07", 280, 200, b,
                      "A diamond of letters joined by lines: F at the top; A A; N N N; A A A A across the middle; T T T; I I; C at the bottom. Each letter links down-left and down-right to the next row.")


def _square():
    s, o = 160, 15
    X = lambda x: o + x / 2 * s
    Y = lambda y: o + (2 - y) / 2 * s
    pt = lambda *ps: " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in ps)
    H, E, F, G = (0.4, 1.2), (1.2, 1.6), (1.6, 0.8), (0.8, 0.4)
    b = f'<polygon points="{pt(H, E, F, G)}" fill="{SH}"/>'
    for tri in (((1, 2), E, (1, 1.5)), ((2, 1), F, (1.5, 1)), ((1, 0), G, (1, 0.5)), ((0, 1), H, (0.5, 1))):
        b += f'<polygon points="{pt(*tri)}" fill="{SH}"/>'
    b += f'<rect x="{X(0)}" y="{Y(2)}" width="{s}" height="{s}" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    for u, v in (((0, 2), (1, 0)), ((1, 2), (2, 0)), ((0, 1), (2, 2)), ((0, 0), (2, 1)), ((1, 2), (1, 0)), ((0, 1), (2, 1))):
        b += f'<line x1="{X(u[0]):.1f}" y1="{Y(u[1]):.1f}" x2="{X(v[0]):.1f}" y2="{Y(v[1]):.1f}" stroke="{INK}" stroke-width="1.1"/>'
    for n, (x, y), (ddx, ddy) in (("A", (0, 2), (-9, -3)), ("B", (2, 2), (9, -3)), ("C", (2, 0), (9, 12)), ("D", (0, 0), (-9, 12)), ("P", (1, 2), (0, -5)),
                                  ("Q", (2, 1), (10, 4)), ("R", (1, 0), (0, 14)), ("S", (0, 1), (-10, 4))):
        b += _t(X(x) + ddx, Y(y) + ddy, n, 12, bold=True)
    return charts.raw("sipe_CLPC12_QA_15", 195, 195, b,
                      "Square ABCD with midpoints P, Q, R, S of AB, BC, CD, DA. Lines A–R, P–C, S–B and D–Q form a small central square; the midlines PR and SQ are drawn too. The central square and four small triangles at its sides are shaded, forming a pinwheel.")


def _circles():
    b = ""
    for k in range(5):
        b += f'<circle cx="{40 + k * 52}" cy="42" r="34" fill="none" stroke="{INK}" stroke-width="1.5"/>'
    return charts.raw("sipe_CLPC12_QA_19", 290, 84, b, "Five equal circles in a row, centres equally spaced on a line, each overlapping only its neighbours.")


P.qa(1, T(1), O(1), "MCQ", "2", ["Arithmetic::Average"], "Easy",
 "Heights sum to 14.", steps(("Max", p("Make the other two 1 and 2: the pair has 11, average 5.5."))) + final("Option 2"), why_rows=SLIP("1", "3", "4"))
P.qa(2, T(2), [], "TITA", "220", ["Algebra::Linear_Equations"], "Medium",
 "Per head = fixed/n + lunch.", steps(("Equations", p("c/200 + l = 175, c/150 + l = 190: c = 9000, l = 130.")), ("100 students", p("90 + 130 = 220."))) + final("220"))
P.qa(4, T(4).replace("n^(2)", "n²"), O(4), "MCQ", "3", ["Algebra::Functions", "Algebra::Progressions_and_Series"], "Medium",
 "Subtract consecutive sums.", steps(("Step", p("F(n) = n²F(n) − (n − 1)²F(n − 1): F(n)/F(n − 1) = (n − 1)/(n + 1).")), ("Ratio", p("F(200)/F(201) = 202/200 = 1.01."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
P.qa(5, T(5), O(5), "MCQ", "4", ["Arithmetic::Mixture_and_Alligation"], "Medium",
 "Equal concentrations after swapping w.", steps(("Formula", p("w = 12 × 24 ÷ (12 + 24) = 8 (the swap makes both mixes the same as the overall blend)."))) + final("Option 4"), why_rows=SLIP("1", "2", "3"))
P.qa(6, T(6).replace("ΔABC = 60°", "∠ABC = 60°"), O(6), "MCQ", "3", ["Geometry::Triangles", "Geometry::Coordinate_Geometry"], "Hard",
 "Height from A is 20.", steps(("Set up", p("B(0, 0), C(c, 0), A(20/√3, 20). The orthocentre O has x = 20/√3.")),
       ("Areas", p("½·c·20 = 5 × ½·(c/2)·y_O: y_O = 8.")), ("BO ⊥ AC", p("(20/√3)(c − 20/√3) = 160: c − 20/√3 = 8√3.")), ("OC", p("√((8√3)² + 8²) = 16."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
P.qa(7, "In how many ways can one spell ‘FANATIC’ starting from the top F and moving downwards along the lines to the bottom C?" + _lattice(), [], "TITA", "20", ["Modern_Maths::Permutations_and_Combinations"], "Easy",
 "Each step goes down-left or down-right.", steps(("Moves", p("6 steps, 3 each way to end at C: 6!/(3!3!) = 20."))) + final("20"))
P.qa(8, T(8), [], "TITA", "20", ["Arithmetic::Time_and_Work"], "Medium",
 "Rates in % a day.", steps(("Together", p("36% in 4 days: S + R + M = 9.")), ("After", p("64% in 8 days: R + M = 8, so S = 1.")), ("Split", p("3R = 5M: R = 5, M = 3. Fastest R: 20 days."))) + final("20"))
P.qa(9, T(9), O(9), "MCQ", "4", ["Modern_Maths::Permutations_and_Combinations"], "Medium",
 "Cases by number of zeros.", steps(("Two zeros", p("a00 with a odd: 5.")), ("One zero", p("a0c or ab0 with a + other odd: 2 × 40 = 80.")), ("Total", p("85."))) + final("Option 4"), why_rows=SLIP("1", "2", "3"))
P.qa(10, r"The integer sequence \(x_1, x_2, x_3, \ldots\) satisfies \(x_{n+2} = x_{n+1} - x_n\) for n ≥ 1. The sum of the first 1492 terms is 1985 and the sum of the first 1985 terms is 1492. Find the sum of the first 2025 terms.", [], "TITA", "986", ["Algebra::Progressions_and_Series"], "Hard",
 "The sequence repeats every 6.", steps(("Cycle", p("a, b, b − a, −a, −b, a − b: sums 0 over a cycle. Partial sums by n mod 6: a, a + b, 2b, 2b − a, b − a, 0.")),
       ("Solve", p("1492 ≡ 4: 2b − a = 1985. 1985 ≡ 5: b − a = 1492. So b = 493.")), ("2025 ≡ 3", p("2b = 986."))) + final("986"))
P.qa(11, T(11).replace("Between", "Strictly between").replace("between 35%", "strictly between 35%"), O(11), "MCQ", "4", ["Modern_Maths::Set_Theory"], "Medium",
 "Both = G + K − 2000.", steps(("Ranges", p("G from 1701 to 1799, K from 701 to 899.")), ("Both", p("Least 402, most 698: difference 296."))) + final("Option 4"),
 why_rows=[("1", "Slip."), ("2", "Slip."), ("3", "Slip.")])
P.qa(12, T(12), O(12), "MCQ", "3", ["Geometry::Polygons_and_Quadrilaterals", "Geometry::Coordinate_Geometry"], "Medium",
 "Coordinates.", steps(("Points", p("B(0, 0), C(8, 0), A(−3, 3√3), D(13, 5√3).")), ("Shoelace", p("47√3."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
P.qa(13, r"How many integral solutions (x, y) satisfy \(|x - 10^5| + |y - 30^3| \le 2\)?", [], "TITA", "13", ["Algebra::Inequalities_and_Absolute_Value"], "Easy",
 "Shift: |a| + |b| ≤ 2.", steps(("Count", p("1 (sum 0) + 4 (sum 1) + 8 (sum 2) = 13."))) + final("13"))
P.qa(15, T(15).replace("In the given figure", "In the figure") + _square(), O(15), "MCQ", "1", ["Geometry::Polygons_and_Quadrilaterals", "Geometry::Coordinate_Geometry"], "Hard",
 "Use side 2 with D at the origin.", steps(("Central square", p("AR, PC, SB, DQ meet at (0.4, 1.2), (1.2, 1.6), (1.6, 0.8), (0.8, 0.4): area 0.8.")),
       ("Blades", p("Each triangle (e.g. P, E and the point where PR crosses SB) has area 0.05: 0.2 in all.")), ("Ratio", p("Shaded 1 of 4: 1 : 3."))) + final("Option 1"), why_rows=SLIP("2", "3", "4"))
P.qa(16, T(16), [], "TITA", "106000", ["Arithmetic::Partnership"], "Medium",
 "Year 1: capital × time equal (k each).", steps(("Year 2", p("A 0.9k, B 1.2k, C 1.08k: total 3.18k.")), ("Total", p("36,000 × 3.18/1.08 = 1,06,000."))) + final("106000"))
P.qa(17, T(17).replace("a_(n)", "aₙ"), O(17), "MCQ", "1", ["Algebra::Progressions_and_Series", "Arithmetic::Average"], "Medium",
 "Total wrong = Σ aₙ.", steps(("Wrong", p("Σ (40 − 2n) for n = 1 to 20 = 380.")), ("Average", p("20 − 3.8 = 16.2."))) + final("Option 1"), why_rows=SLIP("2", "3", "4"))
P.qa(18, r"If \(3^{|x + 2|} - |3^{x+1}| = 2 \times 3^{x+1}\), which of the following is necessarily true?", O(18), "MCQ", "2", ["Algebra::Logarithms_and_Exponents", "Algebra::Inequalities_and_Absolute_Value"], "Medium",
 "3^(x+1) is positive.", steps(("Simplify", p(r"\(3^{|x+2|} = 3 \cdot 3^{x+1} = 3^{x+2}\): |x + 2| = x + 2, so x ≥ −2."))) + final("Option 2"),
 why_rows=[("1", "Not necessary: x = −2 works."), ("3", "Not necessary."), ("4", "Only x ≥ −2 is forced.")])
P.qa(19, T(19).replace("as shown in the figure.", "as shown.") + _circles(), O(19), "MCQ", "3", ["Geometry::Circles"], "Medium",
 "Circle area c, each overlap l.", steps(("Equations", p("End removed: c − l = 24. Middle removed: c − 2l = 22. So l = 2, c = 26.")), ("Total", p("5c − 4l = 122."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
P.qa(20, T(20), O(20), "MCQ", "3", ["Algebra::Quadratic_Equations"], "Easy",
 "(x − 2a)(x − 14) = −1.", steps(("Factors", p("1 × −1 or −1 × 1: x = 13 with 2a = 12, or x = 15 with 2a = 16.")), ("a", p("6 or 8."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
P.qa(21, T(21), [], "TITA", "40", ["Arithmetic::Time_Speed_and_Distance", "Algebra::Progressions_and_Series"], "Medium",
 "Distance over total time T.", steps(("Distance", p("T(30 + 7.5 + 1.875 + …) = 40T.")), ("Average", p("40."))) + final("40"))
P.qa(22, r"For a natural number N, \(\tfrac{1}{10}\log_5 1024 - \log_5 N + \tfrac15 \log_5 3125 = 0\). The value of N is", O(22), "MCQ", "3", ["Algebra::Logarithms_and_Exponents"], "Easy",
 "1024 = 2¹⁰, 3125 = 5⁵.", steps(("Simplify", p(r"\(\log_5 2 - \log_5 N + 1 = 0\): N = 10."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
