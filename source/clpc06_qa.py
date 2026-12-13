# -*- coding: utf-8 -*-
# Cope Launcher PC 6 (2023): QA (22 of 22).
from fmt import steps, final, trap, why, table, p
from clpc06 import P

Q = P.Q["QA"]
SLIP = lambda *o: [(x, "Arithmetic slip.") for x in o]
def T(n): return Q[n]["q"].replace("\n", " ")

P.qa(1, T(1), Q[1]["opts"], "MCQ", "2", ["Geometry::Polygons_and_Quadrilaterals", "Geometry::Coordinate_Geometry"], "Medium",
 "Coordinates with side s.",
 steps(("Q", p("A(0, 0), C(s, s), D(0, s), P(s, s/2): DP meets AC at (2s/3, 2s/3).")),
       ("Area", p("Shoelace on A, Q, P, B: 5s²/12 = 60, so s² = 144."))) + final("Option 2"),
 why_rows=SLIP("1", "3", "4"))
P.qa(2, T(2), Q[2]["opts"], "MCQ", "4", ["Arithmetic::Time_and_Work"], "Easy",
 "X: 4% a day; Y: 5%.",
 steps(("Four days", p("36% done; 64% left in 24 days: Z does 8/3% a day.")), ("Compare", p("8/3 vs 4: one-third less."))) + final("Option 4"),
 why_rows=SLIP("1", "2", "3"))
P.qa(3, r"If one root of \(x^2 - 4ax + a + f(b) = 0\) is three times the other, the minimum value of f(b) is", [r"\(\tfrac16\)", r"\(-\tfrac16\)", r"\(-\tfrac1{10}\)", r"\(-\tfrac1{12}\)"], "MCQ", "4", ["Algebra::Quadratic_Equations"], "Medium",
 "Roots r and 3r.",
 steps(("Vieta", p(r"4r = 4a so r = a; \(3a^2 = a + f(b)\), f(b) = 3a² − a.")), ("Minimum", p("At a = 1/6: −1/12."))) + final("Option 4"),
 why_rows=SLIP("1", "2", "3"))
P.qa(4, T(4), [], "TITA", "22", ["Arithmetic::Profit_and_Loss"], "Medium",
 "Quantities 2y and y; prices x and x + 5.",
 steps(("Equations", p("2xy + (x + 5)y = 840 and 2(x + 10)y + (x + 15)y = 1,290.")), ("Solve", p("Subtracting: 30y = 450, y = 15; then x = 17.")), ("Answer", p("17 + 5 = 22."))) + final("22"))
P.qa(5, T(5), Q[5]["opts"], "MCQ", "3", ["Modern_Maths::Permutations_and_Combinations"], "Medium",
 "30 distinct arrangements; each place averages 9/5.",
 steps(("Count", p("5!/(2! 2!) = 30.")), ("Place sum", p("Each place sums to 30 × (1 + 2 + 3 + 2 + 1)/5 = 54.")), ("Total", p("54 × 11,111 = 5,99,994."))) + final("Option 3"),
 why_rows=SLIP("1", "2", "4"))
P.qa(6, r"Let m be an integer such that \(2x^2 + mx + 7 = 0\) has no real roots and \(x^2 + (m - 3)x + 2 = 0\) has two distinct real roots. The number of possible values of m is", Q[6]["opts"], "MCQ", "2", ["Algebra::Quadratic_Equations"], "Medium",
 "Two discriminant conditions.",
 steps(("First", p("m² < 56: −7 ≤ m ≤ 7.")), ("Second", p("(m − 3)² > 8: m ≤ 0 or m ≥ 6.")), ("Count", p("−7 to 0 and 6, 7: 10."))) + final("Option 2"),
 why_rows=[("1", "Only 6, 7."), ("3", "Slip."), ("4", "First condition only.")])
P.qa(7, T(7), Q[7]["opts"], "MCQ", "4", ["Algebra::Linear_Equations"], "Medium",
 "5-kg packages pay $50 each.",
 steps(("Split", p("50n + 8W = 8,760 and 5n + W = 1,020: n = 60 five-kg packages; 80 others weighing 720 kg.")),
       ("Max 6-kg", p("With x of 6 kg, the rest weigh 720 − 6x and can be at most 10 kg each: 720 − 6x ≤ 10(80 − x), x ≤ 20."))) + final("Option 4"),
 why_rows=[("1", "That’s the 5-kg count."), ("2", "Breaks the 10-kg cap."), ("3", "Breaks the 10-kg cap.")])
P.qa(8, r"If, for every even natural number n, \(4^{6n+1} + x\) and \(4^{12n} - x\) are divisible by 5, how many values of x lie between −8 and 10?", [], "TITA", "3", ["Number_System::Remainders"], "Easy",
 "4 to an odd power ≡ 4; to an even power ≡ 1 (mod 5).",
 steps(("Conditions", p("4 + x ≡ 0 and 1 − x ≡ 0 (mod 5): x ≡ 1.")), ("Values", p("−4, 1, 6: 3."))) + final("3"))
P.qa(9, r"Three taps A, B and C fill a tank. C takes 3.5 times as long as A and B together. A takes 1.25 times as long as B and C together. A, B and C together take \(2\tfrac29\) hours. Find the time B takes alone (in hours).", [r"\(6\tfrac23\)", r"\(7\tfrac12\)", r"\(6\tfrac13\)", r"\(8\tfrac16\)"], "MCQ", "1", ["Arithmetic::Time_and_Work"], "Medium",
 "Rates: a + b = 3.5c, b + c = 1.25a, a + b + c = 9/20.",
 steps(("C", p("4.5c = 9/20: c = 1/10.")), ("A", p("2.25a = 9/20: a = 1/5.")), ("B", p("9/20 − 1/5 − 1/10 = 3/20: 6⅔ hours."))) + final("Option 1"),
 why_rows=SLIP("2", "3", "4"))
P.qa(10, T(10), [], "TITA", "32", ["Number_System::Factors_and_Divisibility"], "Medium",
 "N ≡ 6 (mod 120) and divisible by 9.",
 steps(("Candidates", p("126, 246, 366, 486, 606, 726: multiples of 9 are 126 and 486.")), ("Groups", p("486 ÷ 15: 32 groups."))) + final("32"))
P.qa(11, T(11), Q[11]["opts"], "MCQ", "1", ["Algebra::Functions"], "Medium",
 "y = 0 gives f(0) = 2; y = 1 gives a recurrence.",
 steps(("Recurrence", p("f(n + 1) = 5f(n) − f(n − 1).")), ("Values", p("2, 5, 23, 110, 527, 2,525, 12,098, 57,965."))) + final("Option 1"),
 why_rows=SLIP("2", "3", "4"))
P.qa(12, T(12), Q[12]["opts"], "MCQ", "2", ["Algebra::Progressions_and_Series", "Arithmetic::Profit_and_Loss"], "Medium",
 "Revenue for n items: 5 + 10 + … + 5n.",
 steps(("Condition", p("2.5n(n + 1) ≥ 1.4 × 150n: n + 1 ≥ 84.")), ("Answer", p("n = 83."))) + final("Option 2"),
 why_rows=SLIP("1", "3", "4"))
P.qa(13, T(13), Q[13]["opts"], "MCQ", "2", ["Algebra::Inequalities_and_Absolute_Value"], "Medium",
 "12xy = (3x)(4y).",
 steps(("AM–GM", p("Three factors 3x, 4y, 36 − 3x − 4y sum to 36: product at most 12³ = 1,728."))) + final("Option 2"),
 why_rows=[("1", "11³."), ("3", "13³."), ("4", "Slip.")])
P.qa(14, T(14), Q[14]["opts"], "MCQ", "1", ["Arithmetic::Simple_and_Compound_Interest"], "Medium",
 "Bhim keeps 50,000 idle.",
 steps(("Owed", p("2,50,000 × 1.12² = 3,13,600.")), ("From Chinu", p("2,00,000 × 1.1⁴ = 2,92,820.")), ("Left", p("2,92,820 + 50,000 − 3,13,600 = 29,220."))) + final("Option 1"),
 why_rows=SLIP("2", "3", "4"))
P.qa(15, T(15), [], "TITA", "150", ["Geometry::Triangles", "Arithmetic::Time_Speed_and_Distance"], "Hard",
 "Right angle at the faster tiger’s new spot.",
 steps(("Speeds", p("Slower is 200 m from the deer; with ∠D = 60° and a right angle at B, the faster is 200 × cos 60° = 100 m away: it ran 200 m. Speeds 1 : 2.")),
       ("Catch", p("Faster runs 100 m more; slower runs 50 m: 200 − 50 = 150 m."))) + final("150"))
P.qa(16, "A 3 × 3 magic square has equal row, column and diagonal sums. Its top row starts 54, 72; the bottom-left cell is 62; x is the right cell of the middle row. Find x.", [], "TITA", "52", ["Algebra::Linear_Equations"], "Medium",
 "In a 3 × 3 magic square the sum is three times the centre.",
 steps(("Centre", p("Top-right a, middle-left k: column 1 and the anti-diagonal give a = k − 10 and centre b = 64; sum 192.")), ("x", p("k = 192 − 116 = 76; x = 192 − 76 − 64 = 52."))) + final("52"))
P.qa(17, T(17), Q[17]["opts"], "MCQ", "3", ["Arithmetic::Time_Speed_and_Distance"], "Medium",
 "Relative speeds 20 then 5 km/h.",
 steps(("To the middle", p("0.25 km at 20 km/h: 1/80 h; car goes 1 km.")), ("Past the front", p("0.25 km at 5 km/h: 0.05 h; car goes 3.75 km.")), ("Total", p("4.75 km."))) + final("Option 3"),
 why_rows=SLIP("1", "2", "4"))
P.qa(18, r"For how many positive integers x does \(\log_{0.6}\!\left(\log_6 \tfrac{x^2 + x}{x + 4}\right) < 0\) not hold?", [], "TITA", "8", ["Algebra::Logarithms_and_Exponents"], "Medium",
 "Base below 1 flips the inequality.",
 steps(("Condition", p(r"Holds when \(\log_6 \tfrac{x^2 + x}{x + 4} > 1\): \(x^2 - 5x - 24 > 0\), x > 8.")), ("Fails", p("x = 1 to 8: 8 values."))) + final("8"))
P.qa(19, T(19), Q[19]["opts"], "MCQ", "4", ["Arithmetic::Percentages"], "Easy",
 "Under 30: 120 women + 100 men.",
 steps(("Coffee", p("40% of 220 = 88 of 500: 17.6%."))) + final("Option 4"),
 why_rows=SLIP("1", "2", "3"))
P.qa(20, T(20).replace("(a1)_(new)", "a₁(new)").replace("(a2)_(new)", "a₂(new)").replace("a1", "a₁").replace("aN", "a_N"), Q[20]["opts"], "MCQ", "1", ["Arithmetic::Average", "Modern_Maths::Permutations_and_Combinations"], "Hard",
 "+20 − 10 = +10 raises the average by 5: N = 2.",
 steps(("Pair", p("a₁ + a₂ = 150, a₂ ≤ 99, and a₁ + 20 ≤ a₂ − 10.")), ("Range", p("51 ≤ a₁ ≤ 60: 10 sets."))) + final("Option 1"),
 why_rows=[("2", "Slip."), ("3", "Slip."), ("4", "Ignores the new condition.")])
P.qa(21, "A regular hexagon of side 9 cm has identical circles drawn at each vertex, with a 2 cm gap between neighbouring circles along each side. Find the area (in sq. cm) of the parts of the circles outside the hexagon. (Use π = 22/7.)", [], "TITA", "154", ["Geometry::Circles", "Geometry::Polygons_and_Quadrilaterals"], "Medium",
 "Radius (9 − 2)/2 = 3.5; each outside part is 240°.",
 steps(("Each", p("240/360 of a circle (interior angle 120°).")), ("Total", p("6 × ⅔ × 22/7 × 3.5² = 154."))) + final("154"))
P.qa(22, r"For how many positive integers x does \((x - 3)^{3/2} - 5(x - 3) > 0\) not hold?", [], "TITA", "28", ["Algebra::Inequalities_and_Absolute_Value"], "Medium",
 r"Put \(t = \sqrt{x - 3}\).",
 steps(("Holds", p("t³ > 5t², t > 5: x > 28.")), ("Fails", p("x = 1, 2 (undefined) and 3 to 28: 28 values."))) + final("28"))
