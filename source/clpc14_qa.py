# -*- coding: utf-8 -*-
# Cope Launcher PC 14 (2023): QA (22 of 22).
from fmt import steps, final, trap, why, table, p
from clpc14 import P

Q = P.Q["QA"]
SLIP = lambda *o: [(x, "Arithmetic slip.") for x in o]
def T(n): return Q[n]["q"].replace("\n", " ").replace("x^(2)", "x²").replace(" – ", " − ")
def O(n): return [o.replace("\n", " ") for o in Q[n]["opts"]]

P.qa(1, T(1), O(1), "MCQ", "3", ["Arithmetic::Time_Speed_and_Distance"], "Easy",
 "Track L.", steps(("Speeds", p("u + v = L/40, u − v = L/280.")), ("Faster", p("u = L/70: one lap in 70 s."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
P.qa(2, T(2), O(2), "MCQ", "2", ["Algebra::Quadratic_Equations", "Number_System::Factors_and_Divisibility"], "Medium",
 "Roots 2a, 2b with ab = 252.", steps(("Pairs", p("252 = 2²·3²·7 has 18 divisors: 9 unordered pairs, each giving a different k."))) + final("Option 2"), why_rows=SLIP("1", "3", "4"))
P.qa(3, T(3), [], "TITA", "72", ["Arithmetic::Average"], "Medium",
 "Equal boys and girls in each class.", steps(("Sizes", p("A: b boys, b girls (2b). B: 3·girls = 2b, so 2b/3 each (4b/3).")), ("Average", p("(140b + 100b) ÷ (10b/3) = 72."))) + final("72"))
P.qa(4, T(4), O(4), "MCQ", "3", ["Geometry::Triangles"], "Medium",
 "Remove triangle DEC.", steps(("DEC", p("DC = 16, ∠C = 60°: DE = 8√3, EC = 8, area 32√3.")), ("Answer", p("144√3 − 32√3 = 112√3."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
P.qa(5, "There are two tanks T₁ and T₂. Two pipes P₁ and P₂ fill them. Alone, P₁ takes 10 hours more to fill T₁ than T₂, and P₂ takes 15 hours more to fill T₁ than T₂. Working together, how many hours more will they take to fill T₁ than T₂?", [], "TITA", "6", ["Arithmetic::Time_and_Work"], "Hard",
 "T₁ is c times T₂.", steps(("Ratio", p("P₁ fills T₂ in a hours, so c − 1 = 10/a; P₂ fills T₂ in b hours, c − 1 = 15/b: b = 1.5a.")), ("Together", p("T₂ takes ab/(a + b) = 0.6a; T₁ takes c times that: extra (10/a)(0.6a) = 6."))) + final("6"))
P.qa(6, T(6).replace("n^(2)", "n²").replace("m^(2)", "m²"), O(6), "MCQ", "3", ["Algebra::Inequalities_and_Absolute_Value", "Number_System::Miscellaneous"], "Medium",
 "Count (n, x) for m = 51, 52.", steps(("m = 51", p("n² ≤ 544: n = 1…23, two x each: 46.")), ("m = 52", p("n² ≤ 441: n = 1…20 two each, n = 21 one (x = 0): 41.")), ("Total", p("87."))) + final("Option 3"), why_rows=SLIP("1", "2", "4"))
P.qa(7, T(7), O(7), "MCQ", "3", ["Algebra::Linear_Equations"], "Medium",
 "5X + 4Y = 200; break-even after giving g away.", steps(("Equation", p("55(X − g) + 45Y = 2000 gives X + Y = 11g.")), ("Check", p("22: X = 112, Y < 0 ✗. 42: not a multiple of 11. 44: X = 24, Y = 20 ✓."))) + final("Option 3"), why_rows=[("1", "22 gives negative Y."), ("2", "Both fail."), ("4", "22 fails.")])
P.qa(8, T(8), [], "TITA", "103", ["Number_System::Factors_and_Divisibility"], "Medium",
 "Keep them close to ∛40320 ≈ 34.", steps(("Best", p("32 × 35 × 36 = 40320: sum 103."))) + final("103"))
P.qa(9, T(9), O(9), "MCQ", "2", ["Arithmetic::Mixture_and_Alligation"], "Easy",
 "Weighted cost × 1.25.", steps(("Cost", p("(450 + 100 + 300 + 120) ÷ 10 = 97.")), ("Price", p("121.25."))) + final("Option 2"), why_rows=SLIP("1", "3", "4"))
P.qa(10, r"If \(\dfrac{2}{\log_p 8} + \dfrac{4}{\log_q 64} + \dfrac{6}{\log_r 512} \ge 2\), find the minimum possible value of \(p^2q + q^2r + r^2p\).", O(10), "MCQ", "2", ["Algebra::Logarithms_and_Exponents", "Algebra::Inequalities_and_Absolute_Value"], "Medium",
 "Each term is (2/3)·log₂ of a variable.", steps(("Condition", p("(2/3)log₂(pqr) ≥ 2: pqr ≥ 8.")), ("AM–GM", p("p²q + q²r + r²p ≥ 3pqr ≥ 24, at p = q = r = 2."))) + final("Option 2"), why_rows=SLIP("1", "3", "4"))
P.qa(11, T(11), [], "TITA", "180", ["Geometry::Polygons_and_Quadrilaterals"], "Easy",
 "Side triangles are √(20 × 80).", steps(("Sides", p("Each of AOD and BOC is 40.")), ("Total", p("20 + 80 + 80 = 180."))) + final("180"))
P.qa(12, r"Find the sum to infinity of \(\dfrac{3}{4!} + \dfrac{4}{5!} + \dfrac{5}{6!} + \dfrac{6}{7!} + \cdots\)", O(12), "MCQ", "4", ["Algebra::Progressions_and_Series"], "Medium",
 "k/(k + 1)! = 1/k! − 1/(k + 1)!.", steps(("Telescope", p("From k = 3: 1/3! = 1/6."))) + final("Option 4"), why_rows=SLIP("1", "2", "3"))
P.qa(13, T(13).replace("((–4, 3)", "(–4, 3)"), [o.replace("((", "(") for o in O(13)], "MCQ", "4", ["Geometry::Coordinate_Geometry"], "Easy",
 "S = P + R − Q.", steps(("Compute", p("(−2 + 3 − 4, −1 + 3 − 0) = (−3, 2)."))) + final("Option 4"), why_rows=SLIP("1", "2", "3"))
P.qa(14, T(14), O(14), "MCQ", "1", ["Algebra::Functions"], "Medium",
 "Step by twos.", steps(("Odds", p("f(3) = f(1) + 3, f(5) = f(1) + 18.")), ("Evens", p("f(4) = f(2) + 8, f(6) = f(2) + 32, so f(1) + f(2) = −32.")), ("Sum", p("2(f(1) + f(2)) + 29 = −35."))) + final("Option 1"), why_rows=SLIP("2", "3", "4"))
P.qa(15, T(15), [], "TITA", "70", ["Arithmetic::Mixture_and_Alligation"], "Easy",
 "20 litres carry 14 milk, 6 water.", steps(("V2", p("Milk 4x, water x: (4x + 14) − (x + 6) = 50, so x = 14.")), ("Total", p("5x = 70."))) + final("70"))
P.qa(16, T(16), O(16), "MCQ", "2", ["Modern_Maths::Permutations_and_Combinations"], "Medium",
 "One member per pair of committees.", steps(("Count", p("Each member is the unique link of one pair: C(7, 2) = 21."))) + final("Option 2"), why_rows=SLIP("1", "3", "4"))
P.qa(17, T(17), [], "TITA", "60", ["Arithmetic::Profit_and_Loss"], "Easy",
 "Profit per car: 2.2 lakh, then 1 lakh.", steps(("Equal", p("2.2x = 1(160 − x): x = 50, others 110.")), ("Gap", p("60."))) + final("60"))
P.qa(18, r"If \(\log_3 n + \log_3 m = 1\) and \(\log_3(n + m) - \log_3 n = 1\), find \(2(n^2 + m^2)\).", [], "TITA", "15", ["Algebra::Logarithms_and_Exponents"], "Easy",
 "nm = 3, n + m = 3n.", steps(("Solve", p("m = 2n, 2n² = 3: n² = 1.5, m² = 6.")), ("Answer", p("2 × 7.5 = 15."))) + final("15"))
P.qa(19, T(19), O(19), "MCQ", "2", ["Geometry::Circles"], "Medium",
 "Angles in a semicircle are right.", steps(("PA", p("√(400 − 144) = 16, so PB = 8.")), ("BQ", p("√(400 − 64) = √336 ≈ 18.33."))) + final("Option 2"), why_rows=SLIP("1", "3", "4"))
P.qa(20, r"\(A: a_1, a_2, \ldots\) and \(B: b_1, b_2, \ldots\) are arithmetic progressions with \(a_n - b_n = n - 1\). If \(a_5 = b_7\), what is \(a_{101} - b_{51}\)?", [], "TITA", "200", ["Algebra::Progressions_and_Series"], "Medium",
 "a₁ = b₁ and d₁ − d₂ = 1.", steps(("Solve", p("a₁ + 4d₁ = a₁ + 6d₂: 4d₁ = 6d₂, so d₁ = 3, d₂ = 2.")), ("Answer", p("100 × 3 − 50 × 2 = 200."))) + final("200"))
P.qa(21, T(21), O(21), "MCQ", "2", ["Modern_Maths::Set_Theory"], "Medium",
 "Both x of 60 at first.", steps(("Double", p("(x + 10)/80 = 2x/60: x = 6.")), ("Exactly one", p("14 + 24 = 38 before; plus 10 new: 48."))) + final("Option 2"), why_rows=SLIP("1", "3", "4"))
P.qa(22, T(22), O(22), "MCQ", "4", ["Arithmetic::Time_Speed_and_Distance"], "Medium",
 "Arrival times equally spaced from d/60 to d/20.", steps(("Times", p("t, 5t/3, 7t/3, 3t with t = d/60.")), ("Speeds", p("36 and 180/7 km/h."))) + final("Option 4"), why_rows=SLIP("1", "2", "3"))
