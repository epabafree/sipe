# -*- coding: utf-8 -*-
# Cope Launcher PC 13 (2023): QA (22 of 22).
from fmt import steps, final, trap, why, table, p
from clpc13 import P

Q = P.Q["QA"]
SLIP = lambda *o: [(x, "Arithmetic slip.") for x in o]
def T(n): return Q[n]["q"].replace("\n", " ").replace("x^(2)", "x²").replace(" – ", " − ")
def O(n): return [o.replace("\n", " ") for o in Q[n]["opts"]]

P.qa(1, T(1), O(1), "MCQ", "3", ["Algebra::Inequalities_and_Absolute_Value", "Algebra::Functions"], "Medium",
 "|x| − [x] = 10 needs x negative.", steps(("x", p("For x ≥ 0 the difference is below 1. For x < 0 it is −x − [x], which reaches 10 only at x = −5.")), ("y", p("2·5 + 3|y| = 12: |y| = 2/3; y = −2/3 is listed."))) + final("Option 3"),
 why_rows=[("1", "|y| is 2/3."), ("2", "|y| is 2/3."), ("4", "|y| is 2/3.")])
P.qa(2, r"What is the sum of the series \(\dfrac{2}{2^4 - 2^2} + \dfrac{3}{3^4 - 3^2} + \dfrac{4}{4^4 - 4^2} + \cdots\) up to the 19th term?", O(2), "MCQ", "3", ["Algebra::Progressions_and_Series"], "Hard",
 "n/(n⁴ − n²) = 1/((n − 1)n(n + 1)).", steps(("Telescope", p(r"\(\tfrac{1}{(n-1)n(n+1)} = \tfrac12\left(\tfrac{1}{(n-1)n} - \tfrac{1}{n(n+1)}\right)\).")), ("Sum n = 2…20", p(r"\(\tfrac12\left(\tfrac12 - \tfrac{1}{420}\right) = \tfrac{209}{840}\)."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
P.qa(3, T(3), O(3), "MCQ", "2", ["Geometry::Triangles", "Geometry::Coordinate_Geometry"], "Medium",
 "B(0, 0), A(0, 10), C(20, 0).", steps(("D", p("On AC with BD = 10: D = (8, 6).")), ("Area", p("½ × 10 × 8 = 40."))) + final("Option 2"), why_rows=SLIP("1", "3", "4"))
P.qa(4, T(4), [], "TITA", "648", ["Algebra::Linear_Equations"], "Easy",
 "Cost = aL + bL².", steps(("Solve", p("20a + 400b = 500, 30a + 900b = 900: a = 15, b = 0.5.")), ("24 m", p("360 + 288 = 648."))) + final("648"))
P.qa(5, r"If \(|x^2 - 9x + 20| > x^2 - 9x + 20\), how many of these are true? I. x cannot take any value greater than 5. II. x can take any value less than 4. III. x can take any value between 4 and 5.", [], "TITA", "2", ["Algebra::Inequalities_and_Absolute_Value"], "Easy",
 "|f| > f means f < 0.", steps(("Range", p("(x − 4)(x − 5) < 0: 4 < x < 5.")), ("Count", p("I and III true; II false: 2."))) + final("2"))
P.qa(6, T(6), O(6), "MCQ", "3", ["Arithmetic::Mixture_and_Alligation"], "Medium",
 "Each cycle: lose 32 A and 8 B, add 40 B.", steps(("A", p("350 → 318 → 286 → 254 → 222 → 190 ml.")), ("Below 50%", p("After 5 cycles A is 190/400 = 47.5%."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
P.qa(7, r"If \[\log_2(\log_3(\log_5 a)) = \log_3(\log_5(\log_2 b))\]\[= \log_5(\log_2(\log_3 c)) = 0,\] then a + b + c is", [], "TITA", "166", ["Algebra::Logarithms_and_Exponents"], "Easy",
 "Unwrap from outside in.", steps(("a", p("log₅a = 3: a = 125.")), ("b", p("log₂b = 5: b = 32.")), ("c", p("log₃c = 2: c = 9.")), ("Sum", p("166."))) + final("166"))
P.qa(8, T(8), [], "TITA", "8", ["Arithmetic::Time_Speed_and_Distance"], "Hard",
 "B: 720 m out (144 s), back (144 s), then a full lap (360 s).",
 steps(("Out", p("Same direction, gap closes at 20 m/s: meet at 90 s.")), ("Back", p("Opposite directions at 30 m/s: 168, 228, 288 s.")), ("Lap", p("Same direction again, every 90 s: 378, 468, 558, 648 s (B’s finish).")), ("Count", p("8."))) + final("8"))
P.qa(9, T(9), O(9), "MCQ", "1", ["Number_System::Miscellaneous"], "Medium",
 "Chain squares: 16, 25, 36, 49, 64, 81.", steps(("Numbers", p("1649, 3649, 8164.")), ("Difference", p("8164 − 1649 = 6515."))) + final("Option 1"), why_rows=SLIP("2", "3", "4"))
P.qa(10, r"The sequence \(A_1, A_2, \ldots\) has \(A_1 = 211\), \(A_2 = 375\), \(A_3 = 420\), \(A_4 = 523\) and \[A_n = A_{n-1} - A_{n-2}\]\[+ A_{n-3} - A_{n-4}\] for n ≥ 5. What is \(A_{303} - A_{101}\)?", O(10), "MCQ", "3", ["Algebra::Progressions_and_Series"], "Hard",
 "The sequence repeats every 10.", steps(("Period", p("Adding consecutive recurrences gives A_n = −A_(n−5), so the period is 10.")), ("Reduce", p("A₃₀₃ = A₃ = 420; A₁₀₁ = A₁ = 211: 209."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
P.qa(11, T(11), O(11), "MCQ", "2", ["Arithmetic::Profit_and_Loss"], "Medium",
 "Profit = 20[x²/100 + (40 − x)(100 − x)/100].", steps(("Minimise", p("x² − 70x + 2000 is least at x = 35: 1225 − 2450 + 2000 = 775.")), ("Profit", p("20 × 7.75 × 2 = 310."))) + final("Option 2"), why_rows=SLIP("1", "3", "4"))
P.qa(12, T(12), O(12), "MCQ", "3", ["Geometry::Polygons_and_Quadrilaterals"], "Hard",
 "Cut at fraction t of the way down.", steps(("Perimeters", p("Top: 6 + L + 20t. Bottom: 18 + L + 20(1 − t).")), ("Equal", p("20t − 20(1 − t) = 12: t = 4/5, a 4 : 1 split."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
P.qa(13, T(13), [], "TITA", "171700", ["Algebra::Progressions_and_Series"], "Medium",
 "Σ k(101 − k).", steps(("Sum", p("101 × 5050 − 338350 = 171700."))) + final("171700"))
P.qa(14, T(14), [], "TITA", "4096", ["Algebra::Progressions_and_Series"], "Easy",
 "12288 = 3 × 4⁶.", steps(("Pair", p("It follows 4⁶ = 4096."))) + final("4096"))
P.qa(15, T(15), O(15), "MCQ", "1", ["Modern_Maths::Probability"], "Easy",
 "Condition on the moved ball.", steps(("Sum", p("6/14 × 9/16 + 8/14 × 8/16 = 59/112."))) + final("Option 1"), why_rows=SLIP("2", "3", "4"))
P.qa(16, T(16), O(16), "MCQ", "2", ["Algebra::Functions"], "Medium",
 "Use x = 0 and x = 1.", steps(("x = 1", p("2[f(1) + f(2)] = 2.")), ("x = 0", p("2f(0) + f(1) + f(2) = 0: f(0) = −½."))) + final("Option 2"), why_rows=SLIP("1", "3", "4"))
P.qa(17, T(17), O(17), "MCQ", "2", ["Geometry::Triangles", "Modern_Maths::Permutations_and_Combinations"], "Medium",
 "Equal sides a, base b ≠ a, b < 2a.", steps(("Count", p("a = 1: 0; 2: 2; 3: 4; 4: 6; 5: 8; 6–9: 8 each.")), ("Total", p("52."))) + final("Option 2"), why_rows=SLIP("1", "3", "4"))
P.qa(18, T(18), [], "TITA", "77", ["Algebra::Inequalities_and_Absolute_Value"], "Medium",
 "Add 1 to each number.", steps(("Identity", p("(a + 1)(b + 1)(c + 1) = abc + ab + bc + ca + (a + b + c) + 1, so the expression is (a + 1)(b + 1)(c + 1) − 13.")), ("Max", p("a + 1, b + 1, c + 1 are distinct and sum to 14; the product is largest when they are closest: 3, 5, 6 gives 90.")), ("Answer", p("90 − 13 = 77, at (a, b, c) = (2, 4, 5)."))) + final("77"))
P.qa(19, T(19), O(19), "MCQ", "1", ["Geometry::Circles"], "Medium",
 "The tangents meet at the centre of the centres’ triangle.", steps(("Inradius", p("Centres form an equilateral triangle of side 2r; the common point is its incentre, r/√3 from each contact point.")), ("Solve", p("r/√3 = 4: r = 4√3."))) + final("Option 1"), why_rows=SLIP("2", "3", "4"))
P.qa(20, T(20), O(20), "MCQ", "2", ["Arithmetic::Time_Speed_and_Distance"], "Easy",
 "Ravi’s speed : Sonu’s = 10 : 9.", steps(("Race 2", p("Ravi runs 220 while Sonu runs 198: Ravi still wins."))) + final("Option 2"), why_rows=[("1", "Ravi is faster."), ("3", "Sonu is 2 m short."), ("4", "It can be worked out.")])
P.qa(21, T(21).replace("x^(2)", "x²"), O(21), "MCQ", "4", ["Algebra::Quadratic_Equations"], "Easy",
 "Quadratic in |x|.", steps(("Roots", p("|x| = 2 or 7: x = ±2, ±7."))) + final("Option 4"), why_rows=SLIP("1", "2", "3"))
P.qa(22, T(22), [], "TITA", "5000", ["Arithmetic::Simple_and_Compound_Interest"], "Easy",
 "1.06² − 1.08 = 0.0436.", steps(("Principal", p("218 ÷ 0.0436 = 5000."))) + final("5000"))
