# -*- coding: utf-8 -*-
# Cope Launcher PC 3 (2023): QA (21 of 22; Q5 left out).
from fmt import steps, final, trap, why, table, p
from clpc03 import P

Q = P.Q["QA"]
SLIP = lambda *o: [(x, "Arithmetic slip.") for x in o]
def T(n): return Q[n]["q"].replace("\n", " ")

P.qa(1, T(1), Q[1]["opts"], "MCQ", "2", ["Arithmetic::Time_Speed_and_Distance"], "Hard",
 "Speeds 7 : 4; track whole cycles.",
 steps(("Cycle", p("In the time Hima runs 7 lengths, Rachita runs 4, and both are back where a fresh pattern starts. Over 28 of Hima’s lengths they return to the start, having met 26 times.")),
       ("27th meeting", p("It is like the first: head-on after 308 ÷ 22 = 14 s, with Rachita 8 × 14 = 112 m from B.")),
       ("From A", p("308 − 112 = 196 m."))) + final("Option 2"),
 why_rows=[("1", "Distance from B."), ("3", "Slip."), ("4", "Slip.")])

P.qa(2, r"If \(ab^2 + b^2c = 13\) and \(bc + ca = 33\), where a, b, c are distinct natural numbers, the maximum possible value of abc is", [], "TITA", "30", ["Number_System::Factors_and_Divisibility"], "Medium",
 "13 is prime.",
 steps(("First", p(r"\(b^2(a + c) = 13\): b = 1, a + c = 13.")),
       ("Second", p(r"\(c(a + b) = 33\): c = 3 (a = 10) or c = 11 (a = 2).")),
       ("Maximum", p("10 × 1 × 3 = 30."))) + final("30"))

P.qa(3, T(3), Q[3]["opts"], "MCQ", "3", ["Arithmetic::Mixture_and_Alligation"], "Hard",
 "Let the original be 11k and 13k; remove m, add c.",
 steps(("Equations", p(r"\(c = m - 10\); A removed \(= \tfrac{11}{24}m = c - 120\); and A left : C = 22 : 23.")),
       ("Solve", p("m = 240, c = 230, then 11k − 110 = 22 × 10, so k = 30.")),
       ("B", p("13 × 30 = 390 litres."))) + final("Option 3"),
 why_rows=SLIP("1", "2", "4"))

P.qa(4, T(4), Q[4]["opts"], "MCQ", "1", ["Arithmetic::Average"], "Medium",
 "a + b = 20, c + d = 32, a < b < c < d.",
 steps(("Largest", p("a = 9, b = 11, c = 12, d = 20: average 14.5.")),
       ("Smallest", p("c ≤ 15 (since c < d), so b ≤ 14 and a ≥ 6; d ≥ 17: a = 6, d = 17, average 11.5.")),
       ("Difference", p("3."))) + final("Option 1"),
 why_rows=SLIP("2", "3", "4"))

P.qa(6, r"Let f be a function with \(f(x + y) = f(x)\,f(y)\) for all natural numbers x, y. If f(1) = 4 and \(\displaystyle\sum_{k=1}^{n} f(k) = 1364\), then n is", Q[6]["opts"], "MCQ", "3", ["Algebra::Functions", "Algebra::Progressions_and_Series"], "Easy",
 r"\(f(k) = 4^k\).",
 steps(("Sum", p(r"\[4 + 16 + \dots + 4^n\]\[= \tfrac43(4^n - 1) = 1364,\] so \(4^n = 1024\).")), ("n", p("n = 5."))) + final("Option 3"),
 why_rows=[("1", "Sum 340."), ("2", "Sum 5460."), ("4", "Too big.")])

P.qa(7, T(7), Q[7]["opts"], "MCQ", "2", ["Arithmetic::Profit_and_Loss"], "Medium",
 "Work with the marked price M.",
 steps(("Revenue", p("85% sold at 0.8M, 15% at 0.72M: 0.788M per product.")),
       ("Profit", p("0.788M = 1.25 × 3,940 = 4,925, so M = 6,250.")),
       ("Price", p("0.8 × 6,250 = 5,000."))) + final("Option 2"),
 why_rows=SLIP("1", "3", "4"))

P.qa(8, T(8).replace("1/3", "⅓"), Q[8]["opts"], "MCQ", "2", ["Arithmetic::Time_and_Work"], "Medium",
 "Two equations in A and B.",
 steps(("Rates", p(r"\(a + b = \tfrac15\), \(2a + \tfrac{b}{3} = \tfrac13\): a = 4/25, so A alone takes 6.25 days.")),
       ("Day", p("Starting Monday, six full days end Saturday; the job finishes on the 7th day, Sunday."))) + final("Option 2"),
 why_rows=[("1", "One day too many."), ("3", "Two days too many."), ("4", "One day short.")])

P.qa(9, T(9), [], "TITA", "3", ["Number_System::Factors_and_Divisibility"], "Easy",
 "Six raises each.",
 steps(("2018", p("(x + 12) + (y + 30) = 49, so x + y = 7.")), ("Primes", p("2 + 5: difference 3."))) + final("3"))

P.qa(10, T(10), Q[10]["opts"], "MCQ", "3", ["Geometry::Circles"], "Medium",
 "Isosceles trapezium in a circle: use Ptolemy.",
 steps(("Diagonal", p(r"∠ACB = 90° (AB is a diameter): \(AC^2 = 16^2 - 4^2 = 240\).")),
       ("Ptolemy", p(r"\(AC \cdot BD = AB \cdot CD + AD \cdot BC\): 240 = 16·CD + 16, CD = 14."))) + final("Option 3"),
 concept=p("<b>Ptolemy:</b> in a cyclic quadrilateral, product of diagonals = sum of products of opposite sides."),
 why_rows=SLIP("1", "2", "4"))

P.qa(11, T(11), [], "TITA", "12", ["Arithmetic::Percentages"], "Easy",
 "A = a, B = 2a in 2019.",
 steps(("2021", p("A: 1.3 × 0.85a = 1.105a. B: 2a × 0.8 × 1.4 = 2.24a. Sum 3.345a = 13.38, a = 4.")), ("2019", p("4 + 8 = 12."))) + final("12"))

P.qa(12, T(12), Q[12]["opts"], "MCQ", "2", ["Number_System::Factors_and_Divisibility"], "Medium",
 "Last two digits divisible by 4 both ways.",
 steps(("Ends", p("abc needs bc divisible by 4 and cba needs ba divisible by 4, so a and c are even and non-zero: 2, 4, 6 or 8.")),
       ("b", p("10b + c is divisible by 4 when b is even and c is 4 or 8, or b is odd and c is 2 or 6. The same rule must hold for a, so a and c come from the same pair.")),
       ("Count", p("a, c both in {4, 8}: 4 × 5 even b = 20. Both in {2, 6}: 4 × 5 odd b = 20. Total 40."))) + final("Option 2"),
 why_rows=[("1", "Half the cases."), ("3", "Allows c = 0."), ("4", "Allows c = 0.")])

P.qa(13, r"If \(16^{n-1} + 768 = 4^{2n-1}\), then the value of \(n^3\) is", [], "TITA", "27", ["Algebra::Surds_and_Indices"], "Easy",
 "Everything in powers of 4.",
 steps(("Rewrite", p(r"\(4^{2n-2}(4 - 1) = 768\), so \(4^{2n-2} = 256 = 4^4\).")), ("n", p("n = 3, n³ = 27."))) + final("27"))

P.qa(14, r"If both roots of \(x^2 - 2kx + k^2 - 4 = 0\) are greater than −4 but less than 5, then k lies in the interval", Q[14]["opts"], "MCQ", "4", ["Algebra::Quadratic_Equations"], "Easy",
 "The roots are k ± 2.",
 steps(("Bounds", p("k − 2 > −4 and k + 2 < 5: −2 < k < 3."))) + final("Option 4"),
 why_rows=[("1", "Upper bound off."), ("2", "Wrong side."), ("3", "Lower bound off.")])

P.qa(15, T(15), Q[15]["opts"], "MCQ", "3", ["Arithmetic::Simple_and_Compound_Interest"], "Medium",
 "CI − SI over 2 years = interest on the first year’s interest.",
 steps(("Rate", p("Annual SI 2,750; extra 550 = 2,750 × r, so r = 20%.")), ("Half", p("2,750 ÷ 0.2 = 13,750; savings 27,500."))) + final("Option 3"),
 why_rows=[("1", "Doubles twice."), ("2", "Only half."), ("4", "Slip.")])

P.qa(16, T(16), [], "TITA", "1", ["Algebra::Progressions_and_Series"], "Medium",
 "Terms a, ar, ar².",
 steps(("AP", p(r"\(2(ar - 7) = (a - 1) + (ar^2 - 21)\) gives \(a - 2ar + ar^2 = 8\); with the sum 56, ar = 16.")),
       ("Ratios", p("a = 8, r = 2 or a = 32, r = ½: product 1."))) + final("1"))

P.qa(17, T(17), Q[17]["opts"], "MCQ", "3", ["Modern_Maths::Permutations_and_Combinations"], "Easy",
 "Complement: no digit 9.",
 steps(("Count", p("9,000 four-digit numbers; without a 9: 8 × 9 × 9 × 9 = 5,832. With a 9: 3,168."))) + final("Option 3"),
 why_rows=[("1", "Slip."), ("2", "That’s the no-9 count."), ("4", "Slip.")])

P.qa(18, T(18), [], "TITA", "75", ["Arithmetic::Time_Speed_and_Distance"], "Easy",
 "Time saved = 5/4 h.",
 steps(("Equation", p(r"\[\tfrac{1500}{x} - \tfrac{1500}{x + 5} = \tfrac54\]\[x^2 + 5x - 6000 = 0\]")), ("Root", p("(x − 75)(x + 80) = 0: 75 km/h."))) + final("75"))

P.qa(19, T(19), [], "TITA", "5", ["Arithmetic::Ratio_and_Proportion"], "Easy",
 "Each gets 5 laddoos.",
 steps(("Given up", p("Bhim gives 9 − 5 = 4 to Chutki, Raju gives 1.")), ("Split", p("₹25 in 4 : 1 = ₹20 and ₹5. Bhim should get ₹5 more than the ₹15 Raju offered."))) + final("5"))

P.qa(20, r"Which of the following statements is true about the solutions of \(|x^2 - 5x| = 6\)?", Q[20]["opts"], "MCQ", "2", ["Algebra::Inequalities_and_Absolute_Value"], "Easy",
 "Two quadratics.",
 steps(("Solve", p(r"\(x^2 - 5x = 6\): 6, −1. \(x^2 - 5x = -6\): 2, 3.")), ("Sum", p("6 − 1 + 2 + 3 = 10."))) + final("Option 2"),
 why_rows=[("1", "Four solutions."), ("3", "Four solutions."), ("4", "Four solutions.")])

P.qa(21, T(21), [r"\(7\sqrt{15}\)", r"\(48\sqrt5\)", r"\(14\sqrt{15}\)", r"\(24\sqrt5\)"], "MCQ", "4", ["Geometry::Triangles"], "Easy",
 "8, 8, 14 is obtuse.",
 steps(("Which", p("14² > 8² + 8², so 8-8-14 is obtuse; the triangle is 14, 14, 8.")),
       ("Area", p(r"Height on base 8: \(\sqrt{196 - 16} = 6\sqrt5\); area \(24\sqrt5\)."))) + final("Option 4"),
 why_rows=[("1", "The 8-8-14 triangle."), ("2", "Doubled."), ("3", "Slip.")])

P.qa(22, T(22), [], "TITA", "12", ["Arithmetic::Time_and_Work"], "Medium",
 "P1 = n, P2 = n − 6, P3 = n − 8 hours.",
 steps(("Equation", p(r"\[\tfrac1n + \tfrac1{n-6} = \tfrac1{n-8}\]\[n^2 - 16n + 48 = 0\]")), ("Root", p("n = 12 (n = 4 gives negative times)."))) + final("12"))
