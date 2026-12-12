# -*- coding: utf-8 -*-
# Cope Launcher PC 1 (2023): QA (22 of 22).
from fmt import steps, final, trap, why, table, p
from clpc01 import P

Q = P.Q["QA"]
SLIP = lambda *o: [(x, "Arithmetic slip.") for x in o]
def T(n): return Q[n]["q"].replace("\n", " ")

P.qa(1, T(1), Q[1]["opts"], "MCQ", "3", ["Algebra::Linear_Equations"], "Easy",
 "x + y is extreme at an end of the segment.",
 steps(("Ends", p(r"At \(y = 0\): \(x = 4.5\), so \(x + y = 4.5\). At \(x = 0\): \(y = 3\), so \(x + y = 3\). Since \(x + y = 4.5 - \tfrac{y}{2}\), these are the max and min.")),
       ("Sum", p("4.5 + 3 = 7.5."))) + final("Option 3"),
 why_rows=SLIP("1", "2", "4"))

P.qa(2, T(2), [r"\((6 + 4\sqrt2)\pi\)", r"\((3 + 2\sqrt2)\pi\)", r"\((3 + 4\sqrt2)\pi\)", r"\((6 + 2\sqrt2)\pi\)"], "MCQ", "1", ["Geometry::Circles", "Geometry::Triangles"], "Medium",
 "The circle is the excircle opposite P.",
 steps(("Triangle", p(r"Area 2 gives legs 2 and 2 and hypotenuse \(2\sqrt2\); semi-perimeter \(s = 2 + \sqrt2\).")),
       ("Exradius", p(r"\(r = \dfrac{\text{Area}}{s - QR} = \dfrac{2}{2 - \sqrt2} = 2 + \sqrt2\).")),
       ("Area", p(r"\(\pi(2 + \sqrt2)^2 = (6 + 4\sqrt2)\pi\)."))) + final("Option 1"),
 concept=p(r"<b>Excircle:</b> tangent to one side and the extensions of the other two; its radius is \(\dfrac{\text{Area}}{s - a}\)."),
 why_rows=[("2", "Radius squared only halfway."), ("3", "Expansion slip."), ("4", "Expansion slip.")])

P.qa(3, T(3), Q[3]["opts"], "MCQ", "3", ["Arithmetic::Time_and_Work"], "Easy",
 "Work in percent per day.",
 steps(("Tarak + Palak", p("40% in 10 days: 4% a day, split 3 : 7 → 1.2% and 2.8%.")),
       ("Jatak", p("All three did 60% in 12 days: 5% a day, so Jatak 1%.")),
       ("Fastest", p("Palak: 70 ÷ 2.8 = 25 days."))) + final("Option 3"),
 why_rows=SLIP("1", "2", "4"))

P.qa(4, T(4), [], "TITA", "23", ["Algebra::Linear_Equations"], "Easy",
 "Use the son’s age s.",
 steps(("Equations", p(r"Shan \(= 3s\), Sarah \(= 3s - 9\). Six years ago: \(3s - 15 = s + d\), so \(d = 2s - 15\). Then \(6(d + 5) = 7(s + 5)\).")),
       ("Solve", p(r"\(6(2s - 10) = 7s + 35 \Rightarrow s = 19\), \(d = 23\)."))) + final("23"))

P.qa(5, T(5), Q[5]["opts"], "MCQ", "3", ["Modern_Maths::Permutations_and_Combinations"], "Easy",
 "The options count choices of characters, not their order.",
 steps(("Letters", p("C(5, 2) = 10.")), ("Digits", p("C(7, 3) = 35, minus the 5 sets containing both banned digits: 30.")),
       ("Codes", p("10 × 30 = 300 (as the options show, a code here is the set of characters chosen; arranging them would multiply by 5!)."))) + final("Option 3"),
 why_rows=[("1", "Miscount."), ("2", "Miscount."), ("4", "Miscount.")])

P.qa(6, r"In an arithmetic progression, the sum and product of the first five terms are 25 and 2520. If one of these five terms is \(-\tfrac12\), the greatest of the five terms is:", [], "TITA", "16", ["Algebra::Progressions_and_Series"], "Medium",
 "Write the terms as a − 2d … a + 2d.",
 steps(("Middle term", p("5a = 25, a = 5.")),
       ("Product", p(r"\[(25 - 4d^2)(25 - d^2) \cdot 5 = 2520\]\[\Rightarrow (d^2 - 1)(4d^2 - 121) = 0\]")),
       ("Pick d", p(r"\(d = \pm1\) gives 3 to 7 with no \(-\tfrac12\). \(d = \pm\tfrac{11}{2}\) gives −6, −½, 5, 10.5, 16."))) + final("16"))

P.qa(7, T(7), [r"\(2\sqrt{13}\)", r"\(8\sqrt3\)", r"\(4\sqrt{14}\)", r"\(4\sqrt{13}\)"], "MCQ", "4", ["Geometry::Triangles"], "Medium",
 "Equal heights: BD : DC = 3 : 1.",
 steps(("Cosine rule", p(r"With side a, BD = ¾a and ∠B = 60°: \(AD^2 = a^2 + \tfrac{9}{16}a^2 - \tfrac34 a^2 = \tfrac{13}{16}a^2\).")),
       ("Solve", p(r"\(13 = \tfrac{\sqrt{13}}{4}a \Rightarrow a = 4\sqrt{13}\)."))) + final("Option 4"),
 why_rows=SLIP("1", "2", "3"))

P.qa(8, T(8), Q[8]["opts"], "MCQ", "3", ["Arithmetic::Mixture_and_Alligation"], "Easy",
 "Each draw keeps 90% of the milk.",
 steps(("Two water swaps", p("20 × 0.9 × 0.9 = 16.2 L.")),
       ("Third swap", p("16.2 × 0.9 = 14.58, plus 2 L of milk added back: 16.58 L."))) + final("Option 3"),
 why_rows=[("1", "Forgets the 2 L of milk added."), ("2", "Slip."), ("4", "Treats the third swap as water.")])

P.qa(9, r"The number of integer solutions of \((x^2 - 17)^{x^2 - 5x - 24} = 1\) is", [], "TITA", "4", ["Algebra::Surds_and_Indices"], "Medium",
 "a^b = 1: b = 0, a = 1, or a = −1 with b even.",
 steps(("b = 0", p("x² − 5x − 24 = 0: x = 8 or −3 (base 47 or −8, non-zero).")),
       ("a = 1", p("x² = 18: no integer.")),
       ("a = −1", p("x² = 16: x = 4 gives b = −28, x = −4 gives b = 12, both even."))) + final("4"),
 concept=p("<b>a<sup>b</sup> = 1 checklist:</b> exponent 0 (base ≠ 0), base 1, base −1 with an even exponent."))

P.qa(10, T(10), [], "TITA", "11", ["Arithmetic::Average"], "Medium",
 "Day 4 is counted in both four-day averages (each day = one hour).",
 steps(("Totals", p("Week: 38 × 7 = 266. First four: 128. Last four: 160.")),
       ("Day 4", p("128 + 160 − 266 = 22 pizzas in that hour.")),
       ("30 minutes", p("22 ÷ 2 = 11."))) + final("11"))

P.qa(11, T(11), [r"\(\left(\tfrac{a}{27}, \tfrac{b}{e}\right)\)", r"\(\left(\tfrac{a}{36}, \tfrac{c}{e}\right)\)", r"\(\left(\tfrac{a}{12}, \tfrac{bd}{18}\right)\)", r"\(\left(\tfrac{a}{6}, \tfrac{c}{d}\right)\)"], "MCQ", "4", ["Number_System::Factors_and_Divisibility"], "Medium",
 "Find the smallest integer values.",
 steps(("Chain", p("b = 2c, and 4c = 9d = 12e, so c is a multiple of 9: c = 9, d = 4, e = 3, b = 18, a = 108 (times any integer).")),
       ("Check", p("c/d = 9/4 is not an integer; every other pair is."))) + final("Option 4"),
 why_rows=[("1", "4 and 6."), ("2", "3 and 3."), ("3", "9 and 4.")])

P.qa(12, r"\(f(x) = ax^2 + bx + c\) is a quadratic with \(f(x) \ge 0\) for all real x. If \(f(3) = 0\) and \(f(6) = 9\), find \(f(-1) - f(-3)\).", Q[12]["opts"], "MCQ", "2", ["Algebra::Quadratic_Equations"], "Easy",
 "A non-negative quadratic with a root touches there.",
 steps(("Form", p(r"\(f(x) = a(x - 3)^2\), and \(9a = 9\).")), ("Value", p("16 − 36 = −20."))) + final("Option 2"),
 why_rows=[("1", "Adds."), ("3", "Slip."), ("4", "f(−3) only.")])

P.qa(13, r"The average of x, y and z is 35, with x : z = 2 : 5 and y = x + 15. Also z = ab − 25, where a and b are natural numbers. What is the minimum possible average of a and b?", [], "TITA", "10", ["Arithmetic::Average", "Number_System::Factors_and_Divisibility"], "Easy",
 "Find z, then split ab.",
 steps(("z", p("2k + (2k + 15) + 5k = 105: k = 10, z = 50.")),
       ("ab = 75", p("Pairs (1, 75), (3, 25), (5, 15): the closest pair 5 and 15 averages 10."))) + final("10"))

P.qa(14, T(14), Q[14]["opts"], "MCQ", "4", ["Arithmetic::Time_Speed_and_Distance"], "Easy",
 "Time left for the taxi.",
 steps(("Used", p("Train 375/75 = 5 h, walk 20 min, bus 250/50 = 5 h: 10 h 20 min.")),
       ("Taxi", p("125 km in at most 1 h 40 min: x ≥ 125 ÷ 5/3 = 75 km/h."))) + final("Option 4"),
 why_rows=SLIP("1", "2", "3"))

P.qa(15, r"a and b are real numbers. If a and −a are roots of \(2x^3 + bx^2 - 6x + 9 = 0\), what is b?", Q[15]["opts"], "MCQ", "2", ["Algebra::Equations_and_Polynomials"], "Medium",
 "Third root r; use Vieta.",
 steps(("Pairs", p(r"\(a(-a) + ar - ar = -a^2 = -3\), so \(a^2 = 3\).")),
       ("Product", p(r"\(-a^2 r = -\tfrac92 \Rightarrow r = \tfrac32\).")),
       ("Sum", p(r"\(r = -\tfrac{b}{2} \Rightarrow b = -3\)."))) + final("Option 2"),
 why_rows=[("1", "Sign slip."), ("3", "Slip."), ("4", "Slip.")])

P.qa(16, T(16), Q[16]["opts"], "MCQ", "4", ["Algebra::Progressions_and_Series"], "Easy",
 "Both lists are evenly spaced.",
 steps(("Odds", p("5, 7, …, 2n + 1: average n + 3.")), ("Evens", p("6, 8, …, 2n: average n + 3.")), ("Difference", p("0."))) + final("Option 4"),
 why_rows=[("1", "Not tied to 2023."), ("2", "Not n-dependent."), ("3", "Off by one end.")])

P.qa(17, T(17), Q[17]["opts"], "MCQ", "4", ["Geometry::Polygons_and_Quadrilaterals", "Geometry::Coordinate_Geometry"], "Medium",
 "Points on the crease are equidistant from B and M.",
 steps(("Set up", p("Side 2, C at the origin, B = (0, 2), M = (1, 0), Q = (0, q).")),
       ("Equal distances", p(r"\((2 - q)^2 = 1 + q^2 \Rightarrow q = \tfrac34\).")),
       ("Ratio", p("CQ : QB = ¾ : 5⁄4 = 3 : 5."))) + final("Option 4"),
 why_rows=SLIP("1", "2", "3"))

P.qa(18, r"For real x, \([x]\) is the greatest integer not exceeding x. For what value of m is \(\displaystyle\sum_{n=1}^{m} \left[\log_2 \tfrac{n+1}{2}\right] = 72\)?", Q[18]["opts"], "MCQ", "3", ["Algebra::Logarithms_and_Exponents"], "Medium",
 "Group n by the value of the floor.",
 steps(("Blocks", p(r"The term is k for \(2^{k+1} - 1 \le n \le 2^{k+2} - 2\): 0 for n = 1–2, 1 for n = 3–6 (4 terms), 2 for 7–14 (8), 3 for 15–30 (16), 4 from 31.")),
       ("Running sum", p("4 + 16 + 48 = 68 up to n = 30; n = 31 adds 4: 72."))) + final("Option 3"),
 why_rows=[("1", "Sum is 59."), ("2", "Sum is 68."), ("4", "Sum is 80.")])

P.qa(19, T(19).replace("semiannually", "semi-annually"), [], "TITA", "10000", ["Arithmetic::Simple_and_Compound_Interest"], "Easy",
 "Annual interest Rs. 42,000.",
 steps(("Rahul", p("X = 42,000 ÷ 0.20 = 2,10,000.")),
       ("Rohit", p(r"10% per half-year: \(Y(1.1^2 - 1) = 0.21Y = 42{,}000\), Y = 2,00,000.")),
       ("Difference", p("10,000."))) + final("10000"))

P.qa(20, r"A function on the integers is given by \(f(n) = n - 3\) for \(n \ge 1000\) and \(f(n) = f(f(n + 5))\) for \(n < 1000\). If \(\displaystyle\sum_{n=501}^{1000} f(n) = k(a + b)\), what is a + b + k?", Q[20]["opts"], "MCQ", "2", ["Algebra::Functions"], "Hard",
 "Compute f just below 1000 and look for a pattern.",
 steps(("Near 1000", p("f(1000) = 997, f(999) = f(f(1004)) = f(1001) = 998, f(998) = f(f(1003)) = f(1000) = 997. Below 1000, f alternates: 998 for odd n, 997 for even n.")),
       ("Sum", p("250 odd and 250 even values from 501 to 1000: 250 × (998 + 997).")),
       ("Answer", p("k = 250, a + b = 1995: 2245."))) + final("Option 2"),
 why_rows=SLIP("1", "3", "4"))

P.qa(21, r"Let \(N = 2^x \times 3^y \times 5^z\) and \(M = 2^x + 3^y + 5^z\), where x, y, z are positive integers with \(x + y + z = 10\). If N < 6000, what is the sum of all possible values of HCF(M, N)?", [], "TITA", "26", ["Number_System::Factors_and_Divisibility"], "Hard",
 "List the few triples with N < 6000.",
 steps(("Triples", p(r"Only (7, 2, 1): N = 5760, M = 142, and (8, 1, 1): N = 3840, M = 264 stay under 6000.")),
       ("HCFs", p("HCF(142, 5760) = 2; HCF(264, 3840) = 24. Sum 26."))) + final("26"))

P.qa(22, T(22), [], "TITA", "28", ["Arithmetic::Time_and_Work"], "Medium",
 "Man-hours stay the same.",
 steps(("Hours", p("N + (N − 6) + (N − 8) + (N − 10) + (N − 12) + (N − 14) + (N − 16) + (N − 18) = 8N − 84.")),
       ("Equate", p("8N − 84 = 5N: N = 28."))) + final("28"))
