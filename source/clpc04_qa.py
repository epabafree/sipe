# -*- coding: utf-8 -*-
# Cope Launcher PC 4 (2023): QA (22 of 22).
from fmt import steps, final, trap, why, table, p
from clpc04 import P

Q = P.Q["QA"]
SLIP = lambda *o: [(x, "Arithmetic slip.") for x in o]
def T(n): return Q[n]["q"].replace("\n", " ")

P.qa(1, T(1), Q[1]["opts"], "MCQ", "2", ["Geometry::Coordinate_Geometry"], "Easy",
 "Diagonals bisect each other: A + C = B + D.",
 steps(("B", p("B = A + C − D = (a − 3 − 4, 1 + b − 5) = (a − 7, b − 4)."))) + final("Option 2"),
 why_rows=SLIP("1", "3", "4"))

P.qa(2, T(2), [], "TITA", "10", ["Arithmetic::Time_and_Work"], "Easy",
 "The three groups cover each worker twice.",
 steps(("Sum", p(r"\(\tfrac1{12} + \tfrac1{15} + \tfrac1{20} = \tfrac15\) = twice the combined rate.")), ("All four", p("1/10 per day: 10 days."))) + final("10"))

P.qa(3, T(3), Q[3]["opts"], "MCQ", "1", ["Modern_Maths::Set_Theory"], "Medium",
 "Max: the smallest set. Min: squeeze everyone into at least two sets.",
 steps(("Max", p("All 57 lemon-tea lovers like the other two: 57.")),
       ("Min", p("225 likings among 110 guests: if each likes at least two, triples = 225 − 2 × 110 = 5.")), ("Difference", p("52."))) + final("Option 1"),
 why_rows=SLIP("2", "3", "4"))

P.qa(4, r"Let \(\log_2 x = \log_y 16\) and xy = 32, where x and y are positive reals not equal to 1. What is the value of \(\left(\log_2 \tfrac{x}{y}\right)^2\)?", [], "TITA", "9", ["Algebra::Logarithms_and_Exponents"], "Medium",
 r"Put \(a = \log_2 x\), \(b = \log_2 y\).",
 steps(("Equations", p(r"\(a = \tfrac4b\) so ab = 4; xy = 32 gives a + b = 5.")), ("Square", p(r"\((a - b)^2 = 25 - 16 = 9\)."))) + final("9"))

P.qa(5, T(5), Q[5]["opts"], "MCQ", "4", ["Arithmetic::Mixture_and_Alligation"], "Medium",
 "Each draw keeps (1 − 8/V) of the milk.",
 steps(("Volume", p(r"\(V(1 - r^2) = 15.2\) with \(V = \tfrac{8}{1 - r}\): 8(1 + r) = 15.2, r = 0.9, V = 80.")),
       ("Target", p("0.9⁵ ≈ 0.59, 0.9⁶ ≈ 0.53: six draws in all, four more."))) + final("Option 4"),
 why_rows=[("1", "Counts too few."), ("2", "Counts all six, not the extra."), ("3", "Stops at 59%.")])

P.qa(6, T(6), [], "TITA", "3000", ["Number_System::Miscellaneous"], "Easy",
 "Numbers a b b 2a with a = 1–4.",
 steps(("Averages", p("Thousands: average a = 2.5. Middle digits: average 4.5 in both places. Units: average 5.")),
       ("Average", p("2500 + 450 + 45 + 5 = 3000."))) + final("3000"))

P.qa(7, T(7), [], "TITA", "116", ["Geometry::Polygons_and_Quadrilaterals"], "Medium",
 "Height h = AD; BC is the hypotenuse over a 15 cm offset.",
 steps(("Legs", p("h + BC = 54 − 29 = 25 and BC² − h² = 225, so BC − h = 9: h = 8.")), ("Area", p("½ × 29 × 8 = 116."))) + final("116"))

P.qa(8, T(8), Q[8]["opts"], "MCQ", "4", ["Arithmetic::Ratio_and_Proportion"], "Easy",
 "3k + 15 : 4k + 15 = 6 : 7.",
 steps(("k", p("21k + 105 = 24k + 90: k = 5.")), ("Total", p("12 × 5 = 60."))) + final("Option 4"),
 why_rows=SLIP("1", "2", "3"))

P.qa(9, r"Let \(a_1, a_2, \dots, a_n\) be an arithmetic progression with \(a_7 = 3\). If \(a_1 \times a_4\) is as small as possible and the sum of the first n terms is zero, then the value of \(n! - 4d\) is", Q[9]["opts"], "MCQ", "1", ["Algebra::Progressions_and_Series"], "Medium",
 r"\(a_1 = 3 - 6d\), \(a_4 = 3 - 3d\).",
 steps(("Minimise", p(r"\((3 - 6d)(3 - 3d) = 18d^2 - 27d + 9\), least at d = ¾, so a₁ = −1.5.")),
       ("n", p(r"\(2a_1 + (n - 1)d = 0\): −3 + ¾(n − 1) = 0, n = 5.")), ("Value", p("120 − 3 = 117."))) + final("Option 1"),
 why_rows=SLIP("2", "3", "4"))

P.qa(10, T(10), Q[10]["opts"], "MCQ", "2", ["Arithmetic::Profit_and_Loss"], "Easy",
 "Target profit 80 kurta-equivalents.",
 steps(("Split", p("80 at 40%, 120 at 20%, 120 at p%.")), ("Equation", p("32 + 24 + 1.2p = 80 (in units of x): p = 20%."))) + final("Option 2"),
 why_rows=SLIP("1", "3", "4"))

P.qa(11, r"Let x and y be integers with x > y. If \(x^2 - xy + x = 24\) and \(y^2 - xy - y = 32\), then 3x − 2y is", [], "TITA", "17", ["Algebra::Equations_and_Polynomials"], "Medium",
 "Factor out x − y + 1.",
 steps(("Factor", p("x(x − y + 1) = 24 and −y(x − y + 1) = 32, so x : (−y) = 3 : 4.")),
       ("Solve", p("x = 3k, y = −4k: 3k(7k + 1) = 24 gives k = 1. x = 3, y = −4.")), ("Value", p("9 + 8 = 17."))) + final("17"))

P.qa(12, T(12), Q[12]["opts"], "MCQ", "3", ["Modern_Maths::Permutations_and_Combinations"], "Hard",
 "Five odd tiles: split 3, 1, 1.",
 steps(("Pattern", p("An odd sum needs an odd number of odd tiles. Five odds among three players: one player 3 odds, the other two 1 odd + 2 evens each.")),
       ("Count", p("Choose the 3-odd player (3) × his odds C(5, 3) = 10 × next player’s odd (2) × his evens C(4, 2) = 6: 3 × 10 × 2 × 6 = 360."))) + final("Option 3"),
 why_rows=[("1", "Misses the choice of player."), ("2", "Miscount."), ("4", "Miscount.")])

P.qa(13, T(13), [], "TITA", "16", ["Algebra::Quadratic_Equations"], "Easy",
 "Equal totals.",
 steps(("Equation", p(r"\[\tfrac{6800}{n} - \tfrac{6800}{n + 18} = 225\]\[n(n + 18) = 544\]")), ("Root", p("n = 16."))) + final("16"))

P.qa(14, T(14), Q[14]["opts"], "MCQ", "3", ["Geometry::Triangles"], "Medium",
 "∠AED = 180° − 116° = 64° = ∠B.",
 steps(("Similar", p("Triangles AED and ABC share ∠A, so AE/AB = ED/BC = 3/7.")), ("AE", p("19.6 × 3/7 = 8.4."))) + final("Option 3"),
 why_rows=SLIP("1", "2", "4"))

P.qa(15, T(15), Q[15]["opts"], "MCQ", "3", ["Arithmetic::Time_Speed_and_Distance"], "Easy",
 "Same distance, times 36 and 40 minutes.",
 steps(("Speeds", p("v : (v − 8) = 40 : 36, v = 80 km/h.")), ("Distance", p("80 × 0.6 = 48 km."))) + final("Option 3"),
 why_rows=SLIP("1", "2", "4"))

P.qa(16, T(16), Q[16]["opts"], "MCQ", "2", ["Arithmetic::Ratio_and_Proportion"], "Medium",
 "7b + 9g = 200 with boys 4b + 3b, girls 2g + 7g.",
 steps(("Solutions", p("(b, g) = (26, 2), (17, 9), (8, 16).")),
       ("Extremes", p("Cricket 4b + 2g is largest at (26, 2): 108. Badminton 3b + 7g is largest at (8, 16): 136.")), ("Average", p("(108 + 136) ÷ 2 = 122."))) + final("Option 2"),
 why_rows=SLIP("1", "3", "4"))

P.qa(17, T(17), Q[17]["opts"], "MCQ", "1", ["Arithmetic::Percentages"], "Easy",
 "Total characters stay the same.",
 steps(("Pages", p("40 × 64 × 75 = 1,92,000; ÷ (50 × 80) = 48 pages: a 20% increase."))) + final("Option 1"),
 why_rows=SLIP("2", "3", "4"))

P.qa(18, T(18), Q[18]["opts"], "MCQ", "3", ["Arithmetic::Simple_and_Compound_Interest"], "Easy",
 "80,000 in each.",
 steps(("Business", p("80,000 × 1.3 × 0.9 = 93,600: return 13,600.")), ("Bank", p("80,000 × 1.21 = 96,800: return 16,800.")), ("Difference", p("3,200."))) + final("Option 3"),
 why_rows=SLIP("1", "2", "4"))

P.qa(19, r"If \(f(x) = \max\{2x,\; 33 - 3x^2\}\) for positive real x, what is the minimum possible value of f(x)?", [], "TITA", "6", ["Algebra::Functions"], "Easy",
 "The max of a rising and a falling curve is least where they cross.",
 steps(("Cross", p(r"\(3x^2 + 2x - 33 = 0\): x = 3.")), ("Value", p("f(3) = 6."))) + final("6"))

P.qa(20, T(20), [r"\(7 : 5\pi\)", r"\(7 : 2\pi\)", r"\(35 : 2\pi\)", r"\(14 : 5\pi\)"], "MCQ", "4", ["Geometry::Circles"], "Easy",
 "The diagonal is a diameter: 3-4-5.",
 steps(("Ratio", p(r"Sides 4k, 3k, diameter 5k: perimeter 14k, circumference 5πk."))) + final("Option 4"),
 why_rows=[("1", "Half the perimeter."), ("2", "Uses the radius wrongly."), ("3", "Slip.")])

P.qa(21, T(21), [], "TITA", "80", ["Arithmetic::Time_Speed_and_Distance"], "Easy",
 "Right angle: Pythagoras on 2-hour distances.",
 steps(("Equation", p(r"Speeds v and \(\tfrac43 v\): \(\sqrt{(2v)^2 + (\tfrac83 v)^2} = \tfrac{10}{3}v = 200\), v = 60.")), ("Faster", p("80 km/h."))) + final("80"))

P.qa(22, r"If \(|x + (1 + c)| + |x - 2| = 4\) has infinitely many solutions, the least real value of c is", Q[22]["opts"], "MCQ", "4", ["Algebra::Inequalities_and_Absolute_Value"], "Medium",
 "Sum of distances to two points equals their gap on a whole interval.",
 steps(("Gap", p("Points −(1 + c) and 2 must be 4 apart: |3 + c| = 4.")), ("c", p("c = 1 or −7; least −7."))) + final("Option 4"),
 why_rows=[("1", "The larger value."), ("2", "Slip."), ("3", "Slip.")])
