# -*- coding: utf-8 -*-
# Cope Launcher PC 5 (2023): QA (22 of 22).
from fmt import steps, final, trap, why, table, p
from clpc05 import P

Q = P.Q["QA"]
SLIP = lambda *o: [(x, "Arithmetic slip.") for x in o]
def T(n): return Q[n]["q"].replace("\n", " ")

P.qa(1, T(1), [], "TITA", "7", ["Arithmetic::Ratio_and_Proportion"], "Easy",
 "Each carton has N balls.",
 steps(("White", p("N/10 + N/9 = 133, so N = 630.")), ("Red", p("567 − 560 = 7."))) + final("7"))
P.qa(2, T(2), Q[2]["opts"], "MCQ", "3", ["Arithmetic::Time_Speed_and_Distance"], "Easy",
 "250 km in all; 150 km left, half an hour to make up.",
 steps(("Equation", p(r"\(\tfrac{150}{v} - \tfrac{150}{v + 10} = \tfrac12\): \(v^2 + 10v - 3000 = 0\), v = 50."))) + final("Option 3"),
 why_rows=SLIP("1", "2", "4"))
P.qa(3, T(3).replace("A1", "A₁").replace("B1", "B₁").replace("A15", "A₁₅").replace("B11", "B₁₁").replace("A9", "A₉"), [], "TITA", "507", ["Algebra::Progressions_and_Series"], "Medium",
 "Same ratio r.",
 steps(("r", p(r"\(27r^{14} = 117r^{10}\): \(r^4 = \tfrac{13}{3}\).")), ("A₉", p(r"\(27r^8 = 27 \times \tfrac{169}{9} = 507\)."))) + final("507"))
P.qa(4, T(4), Q[4]["opts"], "MCQ", "3", ["Geometry::Polygons_and_Quadrilaterals", "Geometry::Triangles"], "Medium",
 "AE = 12, BE = 9, AB = 15: right angle at E.",
 steps(("Shape", p("The right triangles on AB and CD make EGFH a square: each side is 9 + 12 = 21.")), ("Area", p("441."))) + final("Option 3"),
 why_rows=[("1", "Side 23."), ("2", "Side 22."), ("4", "Side 20.")])
P.qa(5, T(5), Q[5]["opts"], "MCQ", "4", ["Algebra::Inequalities_and_Absolute_Value"], "Easy",
 "x = 2y.",
 steps(("Limits", p("4y ≤ 6 and −5y ≤ 3: y = 0 or 1.")), ("Sums", p("x + y = 0 or 3."))) + final("Option 4"),
 why_rows=[("1", "Also 3."), ("2", "Also 0."), ("3", "Not possible.")])
P.qa(6, r"What is the sum of all possible 3-digit natural numbers ‘abc’ that, when increased by \(33\tfrac13\%\), give ‘cab’, and when ‘cab’ is increased by \(33\tfrac13\%\), it becomes ‘bca’?", Q[6]["opts"], "MCQ", "3", ["Number_System::Miscellaneous"], "Medium",
 "Each step multiplies by 4/3.",
 steps(("Search", p("abc × 4/3 = cab and cab × 4/3 = bca: 243 → 324 → 432 and 486 → 648 → 864.")), ("Sum", p("243 + 486 = 729."))) + final("Option 3"),
 why_rows=[("1", "Adds a wrong number."), ("2", "Slip."), ("4", "Slip.")])
P.qa(7, T(7), Q[7]["opts"], "MCQ", "4", ["Arithmetic::Profit_and_Loss"], "Medium",
 "Cost c per kg; usual price 1.25c.",
 steps(("Sale", p("He charges 0.8 × 1.25c = c for 900 g.")), ("Profit", p("c ÷ 0.9c − 1 = 11.11%."))) + final("Option 4"),
 why_rows=SLIP("1", "2", "3"))
P.qa(8, T(8), Q[8]["opts"], "MCQ", "3", ["Algebra::Functions"], "Medium",
 "Write out terms.",
 steps(("First terms", p("1, 1, 3, 6, 8, 8, 7, 7, 9, 12, 14, 14, 13, 13, … : every six steps the values rise by 6.")),
       ("2024", p("2024 = 6 × 337 + 2, and f(6k + 2) = 6k + 1: f(2024) = 2023."))) + final("Option 3"),
 why_rows=[("1", "Off by two."), ("2", "Off by one."), ("4", "Slip.")])
P.qa(9, T(9), [r"\(62.5\pi\)", r"\(46.5\pi\)", r"\(56.25\pi\)", r"\(75.25\pi\)"], "MCQ", "1", ["Geometry::Circles"], "Medium",
 "Intersecting chords, then the perpendicular-chord identity.",
 steps(("CP", p("9 × 4 = 3 × CP: CP = 12.")), ("Radius", p(r"For perpendicular chords \(4R^2 = 9^2 + 4^2 + 12^2 + 3^2 = 250\): \(R^2 = 62.5\)."))) + final("Option 1"),
 why_rows=SLIP("2", "3", "4"))
P.qa(10, r"How many integer values of x do not satisfy \[|x - 1| + |x + 4| + |6 - x| + |x - 9|\]\[> 20?\]", [], "TITA", "8", ["Algebra::Inequalities_and_Absolute_Value"], "Medium",
 "The sum is smallest (= 20) between 1 and 6.",
 steps(("Values", p("At x = 3: 2 + 7 + 3 + 6 = 18. The sum is 18 for 1 ≤ x ≤ 6 and rises by 2 per step outside.")),
       ("Count ≤ 20", p("x = 0 and 7 give 20; −1 and 8 give 22. So x = 0 to 7 fail: 8 values."))) + final("8"))
P.qa(11, T(11), Q[11]["opts"], "MCQ", "3", ["Arithmetic::Simple_and_Compound_Interest"], "Easy",
 "Tarun’s two interests.",
 steps(("Tarun", p("2,40,000 × 9% = 21,600; 2,00,000 × (1.05² − 1) = 20,500: 42,100.")), ("Sharan", p("42,100 ÷ 0.08 = 5,26,250."))) + final("Option 3"),
 why_rows=SLIP("1", "2", "4"))
P.qa(12, r"If the differences between the roots of \(2x^2 + 3bx + c = 0\) and \(2x^2 + 3cx + b = 0\) are equal and b ≠ c, then 6(b + c) is", [r"\(-8\)", r"\(-\tfrac{16}{3}\)", r"\(-\tfrac83\)", r"\(-16\)"], "MCQ", "2", ["Algebra::Quadratic_Equations"], "Medium",
 "Equal root differences mean equal discriminants.",
 steps(("Equate", p(r"\(9b^2 - 8c = 9c^2 - 8b\): \(9(b + c) = -8\).")), ("Answer", p(r"\(6(b + c) = -\tfrac{16}{3}\)."))) + final("Option 2"),
 why_rows=SLIP("1", "3", "4"))
P.qa(13, T(13), [], "TITA", "25", ["Arithmetic::Mixture_and_Alligation"], "Medium",
 "Track liquid A.",
 steps(("A", p(r"\(40 \cdot \tfrac{100}{100 + y} + 0.52y\) in \(40 + 2y\) ml; B’s share is 2y%.")), ("Check y = 25", p("A = 32 + 13 = 45 in 90 ml: B is 50% = 2 × 25%."))) + final("25"))
P.qa(14, T(14), Q[14]["opts"], "MCQ", "4", ["Geometry::Mensuration"], "Easy",
 "Volumes 27 = 3 + 24: sides 1, 1, 1, 2, 2, 2.",
 steps(("Areas", p("Original side 3: 54. New: 3 × 6 + 3 × 24 = 90.")), ("Increase", p("36/54 = 66.67%."))) + final("Option 4"),
 why_rows=SLIP("1", "2", "3"))
P.qa(15, r"If a, b, c > 1 and N > 0 with \(\log_a N = 48\), \(\log_b N = 80\) and \(\log_{abc} N = 24\), what is \(\log_c N\)?", [], "TITA", "120", ["Algebra::Logarithms_and_Exponents"], "Medium",
 r"Flip: \(\log_N a = \tfrac1{48}\), etc.",
 steps(("Sum", p(r"\(\tfrac1{48} + \tfrac1{80} + \log_N c = \tfrac1{24}\): \(\log_N c = \tfrac1{120}\).")), ("Answer", p("120."))) + final("120"))
P.qa(16, T(16), Q[16]["opts"], "MCQ", "2", ["Arithmetic::Time_and_Work"], "Medium",
 "g green, r red: g/4 − r/12 = 1.",
 steps(("Count", p("r = 3g − 12, so n = 4g − 12: a multiple of 4. 18 isn’t."))) + final("Option 2"),
 why_rows=[("1", "g = 6."), ("3", "g = 7."), ("4", "g = 8.")])
P.qa(17, T(17), Q[17]["opts"], "MCQ", "4", ["Modern_Maths::Set_Theory"], "Medium",
 "Relay ⊂ long jump, relay ∩ pole vault = ∅.",
 steps(("Regions", p("LJ only a, PV only 1, LJ + PV 12, relay + LJ r: a + r = 27.")),
       ("Condition", p("Exactly one (a + 1) > more than one (12 + r): a − r > 11, so a ≥ 20."))) + final("Option 4"),
 why_rows=[("1", "Fails the condition."), ("2", "Not minimal."), ("3", "Not minimal.")])
P.qa(18, T(18), [], "TITA", "2000", ["Arithmetic::Time_Speed_and_Distance"], "Easy",
 "Close a 1,000 m gap.",
 steps(("Speeds", p("125 and 83⅓ m/min: gap closes at 41⅔ m/min, 24 minutes.")), ("John", p("83⅓ × 24 = 2,000 m."))) + final("2000"))
P.qa(19, r"If \(X_1 = -2\) and \(X_n = X_{n+1} + (n + 2)\) for every positive integer n, then \(X_{99}\) is", Q[19]["opts"], "MCQ", "3", ["Algebra::Progressions_and_Series"], "Easy",
 r"\(X_{n+1} = X_n - (n + 2)\).",
 steps(("Sum", p("X₉₉ = −2 − (3 + 4 + … + 100) = −2 − 5,047 = −5,049."))) + final("Option 3"),
 why_rows=[("1", "Adds 1 + 2."), ("2", "Slip."), ("4", "Slip.")])
P.qa(20, T(20), [], "TITA", "54", ["Geometry::Triangles"], "Medium",
 "Centroid splits medians 2 : 1.",
 steps(("Triangle BGC", p("BG = CG = 6 at a right angle: area 18.")), ("ABC", p("3 × 18 = 54."))) + final("54"))
P.qa(21, T(21), Q[21]["opts"], "MCQ", "2", ["Arithmetic::Percentages"], "Easy",
 "Round III is 40% of his score.",
 steps(("Total", p("52 ÷ 0.4 = 130.")), ("Gap", p("10% of 130 = 13: less than 14."))) + final("Option 2"),
 why_rows=[("1", "13 isn’t below 12."), ("3", "13 isn’t below 11."), ("4", "13 isn’t above 13.")])
P.qa(22, T(22), [], "TITA", "10", ["Arithmetic::Time_and_Work"], "Easy",
 "Units: A 2, B 3, C 5 a day; work 80.",
 steps(("Three days", p("30 units.")), ("Rest", p("50 ÷ 5 = 10 days."))) + final("10"))
