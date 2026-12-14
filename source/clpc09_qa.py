# -*- coding: utf-8 -*-
# Cope Launcher PC 9 (2023): QA (22 of 22).
from fmt import steps, final, trap, why, table, p
from clpc09 import P

Q = P.Q["QA"]
SLIP = lambda *o: [(x, "Arithmetic slip.") for x in o]
def T(n): return Q[n]["q"].replace("\n", " ")
def O(n): return [o.replace("\n", " ") for o in Q[n]["opts"]]

P.qa(1, T(1), O(1), "MCQ", "2", ["Arithmetic::Profit_and_Loss"], "Easy",
 "He pays for 40 kg at 90% and sells 42 kg.", steps(("Cost", p("40 × 0.9 = 36 units of marked price.")), ("Sale", p("42 units: 42 ÷ 36 = 1.1667, so 16.67%."))) + final("Option 2"), why_rows=SLIP("1", "3", "4"))
P.qa(2, T(2), O(2), "MCQ", "3", ["Geometry::Triangles", "Geometry::Coordinate_Geometry"], "Medium",
 "Put D at the origin.", steps(("Points", p("D(0, 0), A(0, 24), B(−b, 0), C(32 − b, 0).")), ("Midpoints", p("(−b/2, 0) and ((32 − b)/2, 12): 16 apart across, 12 up. Distance 20."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
P.qa(3, r"\(A_1, A_2, \ldots, A_{27}\) are in arithmetic progression and \[A_4 + A_8 + A_{12}\]\[+ A_{16} + A_{20} + A_{24} = 288.\] What is \(A_1 + A_2 + \cdots + A_{27}\)?", [], "TITA", "1296", ["Algebra::Progressions_and_Series"], "Easy",
 "Pair terms equidistant from A14.", steps(("Middle", p("A4 + A24 = A8 + A20 = A12 + A16 = 2·A14, so 6·A14 = 288 and A14 = 48.")), ("Sum", p("27 × 48 = 1,296."))) + final("1296"))
P.qa(4, T(4), O(4), "MCQ", "4", ["Modern_Maths::Permutations_and_Combinations"], "Medium",
 "Complement: all digits different.", steps(("Count", p("1001 to 9999: 8,999 numbers. All different: 9 × 9 × 8 × 7 = 4,536.")), ("Answer", p("8,999 − 4,536 = 4,463."))) + final("Option 4"),
 why_rows=[("1", "Counts 1000 or 10000."), ("2", "Slip."), ("3", "Slip.")])
P.qa(5, T(5), [], "TITA", "220", ["Arithmetic::Time_Speed_and_Distance"], "Easy",
 "Remaining distance d.", steps(("Equation", p("d/40 − d/60 = 1.5 hours: d = 180.")), ("Total", p("40 + 180 = 220."))) + final("220"))
P.qa(6, T(6), [], "TITA", "75", ["Arithmetic::Average"], "Easy",
 "40% gave 20%.", steps(("Share", p("20% of 150n over 0.4n people: 0.2 × 150 ÷ 0.4 = 75."))) + final("75"))
P.qa(7, T(7), O(7), "MCQ", "2", ["Geometry::Mensuration"], "Easy",
 "Inner box: 12 − 2t, 10 − 2t, 8 − 2t.", steps(("t = 3/2", p("9 × 7 × 5: 2(63 + 35 + 45) = 286 ✓."))) + final("Option 2"), why_rows=SLIP("1", "3", "4"))
P.qa(8, r"If \((\log_n 2n)(\log_4 n)(\log_{2n} 3n) = \log_{2n} 8n^3\), then 3n is equal to", O(8), "MCQ", "3", ["Algebra::Logarithms_and_Exponents"], "Medium",
 "Chain the logs.", steps(("Left", p(r"\(\log_n 2n \cdot \log_{2n} 3n = \log_n 3n\); times \(\log_4 n\) gives \(\log_4 3n\).")), ("Right", p(r"\(8n^3 = (2n)^3\), so the right side is 3.")), ("Solve", p("3n = 4³ = 64."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
P.qa(9, T(9), [], "TITA", "804", ["Modern_Maths::Permutations_and_Combinations"], "Easy",
 "Exchanges are one box each way.", steps(("Inside", p("12 × 8 × 7 = 672.")), ("Between", p("12 × 11 = 132.")), ("Total", p("804."))) + final("804"))
P.qa(10, T(10), O(10), "MCQ", "1", ["Arithmetic::Mixture_and_Alligation"], "Medium",
 "Weight w, silver s.", steps(("Equations", p("s + 20 = 0.8(w + 20); s + 12 = 0.75(w + 15).")), ("Solve", p("w = 65, s = 48: copper 17, so 48 : 17."))) + final("Option 1"), why_rows=SLIP("2", "3", "4"))
P.qa(11, T(11).replace("cm2", "cm²"), O(11), "MCQ", "3", ["Geometry::Circles", "Geometry::Polygons_and_Quadrilaterals"], "Medium",
 "A cyclic parallelogram is a rectangle.", steps(("Diameter", p("πr² = 962.5: r = 17.5, diagonal 35.")), ("Sides", p("21 and √(35² − 21²) = 28: area 588."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
P.qa(12, T(12).replace("|x – 1| – |x|", "|x − 1| − |x|"), [], "TITA", "10", ["Algebra::Inequalities_and_Absolute_Value"], "Hard",
 "Split at −1.5, 0, 1.",
 steps(("x ≥ 1", p("x − 1 − x + 2x + 3 = 2x + 2 ≥ 2x + 4: never.")), ("0 ≤ x < 1", p("1 − x − x + 2x + 3 = 4 ≥ 2x + 4: x ≤ 0, so x = 0.")),
       ("−1.5 ≤ x < 0", p("1 − x + x + 2x + 3 = 2x + 4: always; x = −1.")), ("x < −1.5", p("1 − x + x − 2x − 3 = −2x − 2 ≥ 2x + 4: x ≤ −1.5; x = −2 … −9.")),
       ("Count", p("0, −1, and −2 to −9: 10."))) + final("10"))
P.qa(13, T(13), O(13), "MCQ", "3", ["Number_System::Miscellaneous"], "Easy",
 "n and n + 1.", steps(("Equation", p("(2n + 1)² − n² − (n + 1)² = 2n(n + 1) = 84: n = 6.")), ("Answer", p("49 − 36 = 13."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
P.qa(14, T(14).replace("x^(2)", "x²"), O(14), "MCQ", "2", ["Algebra::Quadratic_Equations"], "Medium",
 "Both discriminants squares.", steps(("Discriminants", p("16 − 4N = 4(4 − N) and 4(4 + N): 4 − N and 4 + N must both be positive perfect squares summing to 8.")), ("Only", p("4 + 4: N = 0 (roots 0, −4 each time)."))) + final("Option 2"),
 why_rows=[("1", "N = 0 works."), ("3", "Only one."), ("4", "Only one.")])
P.qa(15, T(15), [], "TITA", "5", ["Arithmetic::Time_and_Work"], "Easy",
 "Add the daily crews.", steps(("Crews", p("10, 14, 11, 15, 12, 16, 13, 17, 14, 18, 15, 19, 16: 190 man-days.")), ("38 men", p("190 ÷ 38 = 5."))) + final("5"))
P.qa(16, T(16), O(16), "MCQ", "2", ["Number_System::Miscellaneous"], "Medium",
 "Work backwards: before = 2 × (after + ½).", steps(("Stock", p("10 → 21 → 43 → 87 → 175.")), ("Bought", p("First 88, third 22: 66."))) + final("Option 2"), why_rows=SLIP("1", "3", "4"))
P.qa(17, r"Let \(f(x) = 2x^3 + px^2 + qx - 4\) with f(2) = 0, where p and q are non-zero. If a, b and c are three integral roots of f(x) = 0 with a = b, find q − p.", O(17), "MCQ", "4", ["Algebra::Equations_and_Polynomials"], "Hard",
 "Product of roots = 2.", steps(("Roots", p("a²c = 2 with 2 a root: a = ±1, c = 2.")), ("a = −1", p("2(x + 1)²(x − 2) has no x² term: p = 0, not allowed.")),
       ("a = 1", p(r"\[2(x - 1)^2(x - 2)\]\[= 2x^3 - 8x^2 + 10x - 4\] so p = −8, q = 10 and q − p = 18."))) + final("Option 4"), why_rows=SLIP("1", "2", "3"))
P.qa(18, T(18), O(18), "MCQ", "2", ["Geometry::Coordinate_Geometry"], "Easy",
 "A right isosceles triangle.", steps(("Area", p("Height b, base 2b: area b². Only 49 is a perfect square."))) + final("Option 2"), why_rows=[("1", "Not a square."), ("3", "Not a square."), ("4", "Not a square.")])
P.qa(19, T(19), [], "TITA", "6", ["Modern_Maths::Set_Theory"], "Medium",
 "Pairwise overlaps from ‘at least one’.", steps(("Pairs", p("M∩S 24 + 31 − 49 = 6; S∩H 7; M∩H 5.")), ("Union", p("24 + 31 + 35 − 18 + 2 = 74.")), ("None", p("80 − 74 = 6."))) + final("6"))
P.qa(20, T(20), O(20), "MCQ", "1", ["Arithmetic::Time_and_Work"], "Easy",
 "f + d = 12.", steps(("Rates", p("f/8 − d/6 = 1/24: 3f − 4d = 1.")), ("Solve", p("3(12 − d) − 4d = 1: d = 5."))) + final("Option 1"), why_rows=SLIP("2", "3", "4"))
P.qa(21, T(21), O(21), "MCQ", "2", ["Geometry::Polygons_and_Quadrilaterals"], "Hard",
 "Tilt the outer rectangle by θ.", steps(("Area", p("(6 cos θ + 12 sin θ)(6 sin θ + 12 cos θ) = 72 + 180 sin θ cos θ = 72 + 90 sin 2θ.")), ("Max", p("θ = 45°: 162."))) + final("Option 2"), why_rows=SLIP("1", "3", "4"))
P.qa(22, T(22), [], "TITA", "15", ["Algebra::Inequalities_and_Absolute_Value"], "Easy",
 "Sum of distances to ±7 equals 14.", steps(("Range", p("Any x from −7 to 7: 15 integers."))) + final("15"))
