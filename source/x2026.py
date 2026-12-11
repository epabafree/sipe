# -*- coding: utf-8 -*-
# XAT 2026: Quantitative Ability & DI (Q1–28). Decision Making, VALR and GK: x2026_dm.py, x2026_valr.py, x2026_gk.py.
from fmt import steps, final, trap, why, table, p
from xatlib import Xat
import x2026_figs as F

X = Xat(2026)
SLIP = lambda *o: [(x, "Arithmetic slip.") for x in o]

X.q(1, "D", ["Arithmetic::Progressions"], "Easy",
 "The three radii are in AP; soldiers stand 1 m apart along each circumference.",
 steps(("Radii", p("70, 105 and 140 m (an AP from 70 to 140).")),
       ("Soldiers per circle", p("A circle of radius r holds 2πr soldiers at 1 m spacing: 440, 660 and 880.")),
       ("Total", p("440 + 660 + 880 = 1980."))) + final("Option 4: 1980"),
 [("1", "Only the middle circle."), ("2", "Two circles."), ("3", "Only the outer circle."), ("5", "Only the inner circle.")])

X.q(2, "A", ["Modern_Maths::Set_Theory"], "Easy",
 "Everyone in marketing or finance is shortlisted.",
 steps(("Shortlisted", p("120 − 45 = 75 students take marketing or finance (or both).")),
       ("Overlap", p("|M ∪ F| = |M| + |F| − |M ∩ F|, so 75 = 60 + 50 − |M ∩ F| and |M ∩ F| = 35.")),
       ("Minimum", p("The overlap is forced, so 35 is also the minimum. Operations does not affect it."))) + final("Option 1: 35"),
 [("2", "That is the finance count."), ("3", "That is the marketing count."), ("4", "Uses the 45 not shortlisted."), ("5", "Slip.")])

X.q(3, "C", ["Geometry::Trigonometry"], "Easy",
 "Work with the height above eye level.",
 steps(("Height above the eye", p("56 − 6 = 50 ft.")),
       ("Distances", p(r"At 45° the archer is 50 ft from the tree; at 30° he is \(50\sqrt3\) ft away.")),
       ("Move", p(r"\(AB = 50\sqrt3 - 50 = 50(\sqrt3 - 1)\) ft."))) + final(r"Option 3: \(50(\sqrt3 - 1)\)"),
 [("1", "That is the distance from B."), ("2", "Uses the full 56 ft."), ("4", r"Divides instead of multiplying by \(\sqrt3\)."), ("5", "Not a difference of distances.")],
 opts=[r"\(50\sqrt3\)", r"\(56\sqrt3\)", r"\(50(\sqrt3 - 1)\)", r"\(50\left(1 - \tfrac{1}{\sqrt3}\right)\)", r"\(\tfrac{50}{\sqrt3}\)"])

X.q(4, "D", ["Arithmetic::Time_Speed_and_Distance"], "Medium",
 "Take the distance as 12 units so the speeds are whole numbers.",
 steps(("Speeds", p("Distance 12: Jamshedpur → Kolkata at 3 per hour, Kolkata → Jamshedpur at 4 per hour.")),
       ("After one hour", p("They have closed 3 + 4 = 7, leaving 5. Now the first bus runs at 1.5.")),
       ("Meeting", p("5 ÷ (1.5 + 4) = 10/11 h more, so 1 + 10/11 = 21/11 h."))) + final("Option 4: 21/11 hours"),
 [("1", "Ignores the slowdown."), ("2", "Slip."), ("3", "Slip."), ("5", "Only the time after the first hour.")])

X.group("5-7", "Loans by area of farm plots",
 setsol=steps(("Chhuttan", p("Perimeter 250 with 4 : 1 sides: 2(4w + w) = 250, so w = 25, l = 100, area 2500 m².")),
              ("Areas in G", p("A = 3G and A = (G + D)/2 give D = 5G. A, B and D share a width and B’s length is A’s plus D’s, so B = A + D = 8G.")),
              ("Limits", p("Every plot is 1000–10,000 m². B = 8G ≤ 10,000, so G ≤ 1250; G ≥ 1000.")),
              ("Loan and interest", p("Loan = ₹10 per m²; interest = 10% of the loan."))),
 concept=p("Express every area through one unknown, then apply the range limits to the largest plot."))
X.q(5, "E", ["Arithmetic::Simple_and_Compound_Interest"], "Easy",
 "Find Chhuttan’s area first.",
 steps(("Area", p("2500 m², so the loan is ₹25,000.")),
       ("Interest", p("10% of ₹25,000 = ₹2500."))) + final("Option 5: ₹2500"),
 SLIP("1", "2", "3", "4"))
X.q(6, "C", ["Arithmetic::Simple_and_Compound_Interest"], "Medium",
 "Make G as large as B allows.",
 steps(("Total area", p("G + 3G + 5G + 8G + 2500 = 17G + 2500.")),
       ("Largest G", p("B = 8G ≤ 10,000 gives G = 1250: 21,250 + 2500 = 23,750 m².")),
       ("Loan", p("23,750 × ₹10 = ₹237,500."))) + final("Option 3: ₹237,500"),
 [("1", "A value is reachable."), ("2", "Ignores B’s limit."), ("4", "Slip."), ("5", "Slip.")])
X.q(7, "B", ["Arithmetic::Simple_and_Compound_Interest"], "Medium",
 "With a common width of 25 m, lengths scale with area.",
 steps(("Length of B", p("B = 8G, so its length is 8G/25.")),
       ("Smallest G", p("G ≥ 1000 gives 8000 ÷ 25 = 320 m."))) + final("Option 2: 320 metres"),
 SLIP("1", "3", "4", "5"))

X.q(8, "C", ["Number_System::Divisibility"], "Medium",
 "Use divisibility by 4 and by 11.",
 steps(("By 4", p("The last two digits y4 must be divisible by 4: y is even.")),
       ("By 11", p("(7 + 5 + 6 + 4) − (3 + x + y) = 19 − x − y must be a multiple of 11, so x + y = 8.")),
       ("Candidates", p("(x, y) = (8, 0), (6, 2), (4, 4), (2, 6), (0, 8).")),
       ("Statements", p("I (both even) leaves all five. II (x = y) leaves only (4, 4)."))) + final("Option 3: II only"),
 [("1", "All five pairs are even."), ("2", "II alone is enough."), ("4", "I alone fails."), ("5", "II settles it.")],
 opts=["I only", "Both I and II together", "II only", "Either I or II, by itself, is minimally sufficient", "The answer cannot be obtained even with both additional pieces of information"],
 q=X.text(8).replace("UNIQUEL Y", "UNIQUELY").replace("MINIMALL Y", "MINIMALLY"))

X.q(9, "D", ["Arithmetic::Time_Speed_and_Distance"], "Hard",
 "Use the distances covered between the two meetings.",
 steps(("Ratio", p("Up to the first meeting they cover half the lap together; between meetings, a full lap. With lap L: 60 ÷ (L/2 − 60) = (L − 180) ÷ 180.")),
       ("Lap", p("This gives L²/2 = 150L, so L = 300 m. Speeds on the water: Ayub : Rana = 60 : 90 = 2 : 3.")),
       ("Ayub’s speed", p("Rana goes with the flow: 3 + 3 = 6 km/h, so Ayub’s ground speed is 4 km/h against the flow and his own speed is 7 km/h.")),
       ("Clockwise lap", p("With the flow: 10 km/h. 300 m takes 0.03 h = 108 s = 1 min 48 s."))) + final("Option 4: 1 minute 48 seconds"),
 [("1", "Against the flow."), ("2", "Slip."), ("3", "A value is found."), ("5", "Half the lap.")])

X.q(10, "D", ["Number_System::Indices"], "Easy",
 "Every step adds one 5.",
 steps(("Form", p(r"125 = \(5^3\). Multiplying by 10 adds a 2 and a 5; by 15 adds a 3 and a 5. After a tens and b fifteens: \(2^a 3^b 5^{3+a+b}\).")),
       ("Check", p("The power of 5 must be 3 more than the other two powers added. Option 4: 476 + 455 + 3 = 934, not 1034."))) + final(r"Option 4: \(2^{476}3^{455}5^{1034}\)"),
 [("1", "235 + 453 + 3 = 691."), ("2", "253 + 824 + 3 = 1080."), ("3", "689 + 912 + 3 = 1604."), ("5", "689 + 453 + 3 = 1145.")],
 q="125 is multiplied by either 10 or 15. The resulting number is again multiplied by either 10 or 15, and this process continues.\n\nWhich of the following CANNOT be a resulting number at any point in time?",
 opts=[r"\(2^{235}3^{453}5^{691}\)", r"\(2^{253}3^{824}5^{1080}\)", r"\(2^{689}3^{912}5^{1604}\)", r"\(2^{476}3^{455}5^{1034}\)", r"\(2^{689}3^{453}5^{1145}\)"])

X.q(11, "B", ["Modern_Maths::Probability"], "Hard",
 "Let a lazy candidate clear with probability p; a diligent one with 10p.",
 steps(("Clearers", p("Per candidate: 0.1 × 10p + 0.3p + 0.6q = 1.3p + 0.6q.")),
       ("Confused share", p("0.6q = 0.4(1.3p + 0.6q) gives 0.36q = 0.52p, so q = 13p/9.")),
       ("Maximum", p("10p ≤ 1, so p ≤ 1/10 and q ≤ 13/90."))) + final("Option 2: 13/90"),
 [("1", "Slip."), ("3", "Ignores the cap on 10p."), ("4", "Ignores the cap."), ("5", "Slip.")])

X.q(12, "C", ["Algebra::Linear_Equations"], "Medium",
 "Write the wrong marking as an equation.",
 steps(("As marked", p("With c correct, w wrong and u blank: 4c − w − 2u = 46 and c + w + u = 20.")),
       ("Solve", p("The only whole-number fit is c = 14, w = 2, u = 4.")),
       ("Corrected", p("4 × 14 − 2 × 2 − 4 = 48."))) + final("Option 3: 48"),
 SLIP("1", "2", "4", "5"))

X.q(13, "B", ["Algebra::Functions"], "Easy",
 "Build f(1, y) first.",
 steps(("f(1, y)", p("f(1, y) = f(0, f(0, y)) + 0 = (y + 1) + 1 = y + 2.")),
       ("f(2, y)", p("f(2, y) = f(1, f(1, y)) + 1 = (y + 2) + 2 + 1 = y + 5.")),
       ("Value", p("f(2, 2) = 7."))) + final("Option 2: 7"),
 [("1", "Drops the + x term."), ("3", "7 is listed."), ("4", "Slip."), ("5", "Slip.")],
 q=r"Let \(f: \mathbb{R}^2 \to \mathbb{R}\) be a real-valued function with \(f(0, y) = y + 1\) and \(f(x + 1, y) = f(x, f(x, y)) + x\). What is the value of \(f(2, 2)\)?")

X.q(14, "B", ["Number_System::Primes"], "Medium",
 "The primes below 25 add to 100.",
 steps(("Sum", p("2 + 3 + 5 + 7 + 11 + 13 + 17 + 19 + 23 = 100, so b_i = 100 − a_i.")),
       ("Integer", p(r"\(X_i = \tfrac{100}{a_i} - 1\) is an integer only when a_i divides 100: a_i = 2 (X = 49) or 5 (X = 19).")),
       ("Smallest", p("19."))) + final("Option 2: 19"),
 [("1", "Not reached."), ("3", "Not reached."), ("4", "Not reached."), ("5", "Not reached.")],
 q=r"Let \(a_1 < a_2 < \dots < a_n\) be all the prime numbers less than 25. Define \(X_i = \tfrac{b_i}{a_i}\), where \(b_i\) is the sum of all \(a_k\) with k from 1 to n and \(k \ne i\). Let B be the set of all integer-valued \(X_i\). What is the smallest element of B?")

X.q(15, "D", ["Geometry::Circles"], "Medium",
 "Place the circles’ centres at (±5, 5) with the tangent on the x-axis.",
 F.SQ + steps(("Corner", p("By symmetry the square has side s, centred at x = 0; its top corner (s/2, s) lies on the circle centred (5, 5).")),
       ("Equation", p(r"\((s/2 - 5)^2 + (s - 5)^2 = 25\) gives \(s^2 - 12s + 20 = 0\), so s = 2 (s = 10 does not fit under the circles).")),
       ("Area", p("4 sq. cm."))) + final("Option 4: 4 sq. cm"),
 [("1", "Slip."), ("2", "4 is listed."), ("3", "Slip."), ("5", "The other root, too big to fit.")],
 opts=[r"\(4\sqrt2\) sq. cm", "None of the other options is correct", "40 sq. cm", "4 sq. cm", "100 sq. cm"])

X.q(16, "B", ["Arithmetic::Profit_and_Loss"], "Medium",
 "The daily spend is a common multiple of 9, 22 and 50.",
 steps(("Spend", p("Integer prices: spend S is a multiple of LCM(9, 22, 50) = 4950.")),
       ("Mangoes", p("S − 15 must be a multiple of 35. 4950 − 15 = 4935 = 35 × 141 works.")),
       ("Profit", p("141 kg sold at ₹50: 7050 − 4935 = ₹2115."))) + final("Option 2: ₹2115"),
 SLIP("1", "3", "4") + [("5", "₹2115 is listed.")])

X.q(17, "C", ["Number_System::Miscellaneous"], "Easy",
 "Go through z, then y.",
 steps(("z = 1", p("x + y² = 49: y = 1 to 6, 6 solutions.")),
       ("z = 2", p("x + y² = 42: y = 1 to 6, 6 solutions.")),
       ("z = 3", p("x + y² = 23: y = 1 to 4, 4 solutions. z = 4 is too big.")),
       ("Total", p("16."))) + final("Option 3: 16"),
 SLIP("1", "2", "5") + [("4", "16 is listed.")],
 q=r"How many solutions (x, y, z) of the equation \(x + y^2 + z^3 = 50\) exist, where x, y and z are positive integers?")

X.q(18, "B", ["Geometry::Triangles"], "Medium",
 "The corner on the hypotenuse gives x/90 + y/60 = 1.",
 steps(("Area", p("The plot is 2700 m², so the rectangle is 1200 m².")),
       ("Sides", p("y = 60(1 − x/90) and xy = 1200 give x² − 90x + 1800 = 0: x = 30 or 60, with y = 40 or 20.")),
       ("Cheapest wall", p("Perimeters 140 m and 160 m. 140 × ₹5000 = ₹700,000."))) + final("Option 2: ₹700,000"),
 [("1", "Slip."), ("3", "Slip."), ("4", "Slip."), ("5", "Slip.")])

X.q(19, "C", ["Geometry::Triangles"], "Hard",
 "Find where P is from the condition on CD.",
 F.LAMP + steps(("Line PA", p("Put A at (0, 0), B at (0.5, 0), D at (0, 0.5). F, one-sixth along DC, is (1/6, 0.5). PA through F has slope 3, so P on x = 0.25 is at height 0.75.")),
       ("Sides", p(r"\(PA = \sqrt{0.25^2 + 0.75^2} = \tfrac{\sqrt{10}}{4}\) m.")),
       ("One structure", p(r"Sticks PA, PB, AB, BC, CD, DA: \(\tfrac{\sqrt{10}}{2} + 2\) m.")),
       ("Twenty", p(r"\(10\sqrt{10} + 40 = 10(\sqrt{10} + 4)\) m."))) + final(r"Option 3: \(10(\sqrt{10} + 4)\) m"),
 [("1", "Slip."), ("2", "Wrong apex height."), ("4", "Wrong apex height."), ("5", "Not a total.")],
 opts=["70 m", r"\(20(\sqrt5 + 1)\) m", r"\(10(\sqrt{10} + 4)\) m", r"\(40(\sqrt3 + 1)\) m", r"\(\tfrac{40}{\sqrt3}\) m"])

X.q(20, "A", ["Arithmetic::Time_Speed_and_Distance"], "Easy",
 "The straight-line gap between the gates is a 3-4-5 hypotenuse.",
 steps(("First path", p("80 + 80 + 20 = 180 m. Net displacement: 60 m east, 80 m south, so the gates are 100 m apart.")),
       ("Second path", p("Semicircle on a 100 m diameter: 50π ≈ 157 m.")),
       ("Time", p("337 m at 5 km/h (83.3 m per minute) ≈ 4.05 minutes."))) + final("Option 1: 4 minutes"),
 [("2", "Too short."), ("3", "Too long."), ("4", "Too long."), ("5", "Too long.")])

X.q(21, "E", ["Modern_Maths::Permutations_and_Combinations"], "Medium",
 "Start with the last four digits.",
 steps(("First digit", p("The digits add to 33. The last four add to a multiple of 4, so the first digit is 9 (24) or 5 (28).")),
       ("Threes", p("Both the first three and the last three must add to multiples of 3. Checking leaves 5-7-9-8-4, 5-7-9-4-8, 5-4-9-8-7, 5-4-9-7-8.")),
       ("Second digit", p("It is 7 or 4, never 8."))) + final("Option 5: 8 is the second digit"),
 [("1", "5-7-9-4-8."), ("2", "True in every key."), ("3", "5-7-9-8-4."), ("4", "5-4-9-8-7.")],
 q=X.text(21).replace("DEFINITEL Y F ALSE", "DEFINITELY FALSE"))

X.q(22, "B", ["Algebra::Equations_and_Polynomials"], "Medium",
 "Work in cubic metres: 85,000 litres is 85 m³.",
 steps(("Equation", p(r"\(m^3 - n^3 - mn = 85\).")),
       ("Try m", p(r"m = 7: \(n^3 + 7n = 258\), and n = 6 gives 216 + 42 = 258.")),
       ("Answer", p("m = 7."))) + final("Option 2: 7"),
 [("1", "7 works."), ("3", "No n fits."), ("4", "No n fits."), ("5", "No n fits.")],
 q=X.text(22).replace("respectively.Initially", "respectively. Initially").replace("\n\n3\n\n", "\n\n").replace("(1 meter =1000 liters)", "(1 m³ = 1000 litres)"))

X.group("23-25", "Employees of a paint supplier", context=X.G["23-25"]["text"].replace("[[IMG:p015_4]]", "").replace("oÀce", "office").replace("IT ,", "IT,") + "\n\n" + F.SUNBURST,
 setsol=steps(("Hidden values", p("x: Hyderabad totals 77 and its known slices add to 65, so x = 12. y: IT totals 146, Mumbai IT is 84 + w and Bengaluru IT is 38 + y. z: juniors total 210.")),
              ("u, v, w", p("u + v + w = 55 (Mumbai junior women). Reading the slice sizes: u = 20, v = 25, w = 10, so y = 14 and z = 15.")),
              ("Totals", table(["Group", "Count"], [["Mumbai", "236"], ["Hyderabad", "77"], ["Bengaluru", "141"], ["IT (all)", "146"], ["Mid-level (all)", "133"]]))),
 concept=p("Use the stated totals for exact values; read the chart only for what the totals cannot fix."))
X.q(23, "B", ["DI::Graphs_and_Charts"], "Medium",
 "u + v + w = 55; compare slice sizes with known ones.",
 steps(("Constraint", p("u + v + w = 55, which all five options satisfy.")),
       ("Chart", p("v’s slice is a little smaller than M; 30, u’s a little larger than M; 15, and w’s close to F; 8. That fits 20, 25, 10."))) + final("Option 2: 20, 25, 10"),
 [("1", "u too large, w too small."), ("3", "w too large."), ("4", "v too large."), ("5", "u too large.")],
 q=X.text(23).replace("MOST LIKEL Y", "MOST LIKELY"))
X.q(24, "A", ["DI::Graphs_and_Charts"], "Medium",
 "Total each option.",
 steps(("Totals", p("IT (all offices) 146, Bengaluru 141, Mumbai Sales 77, mid-level (all) 133."))) + final("Option 1: IT, all offices"),
 [("2", "141."), ("3", "77."), ("4", "The totals are fixed."), ("5", "133.")],
 opts=[o.replace("oÀces", "offices").replace("oÀce", "office") for o in X.opts(24)])
X.q(25, "D", ["DI::Graphs_and_Charts"], "Medium",
 "Bengaluru junior women: y = 14 in IT, z = 15 in Finance.",
 steps(("Option 4", p("14 ≠ 15, so it cannot be true.")),
       ("Others", p("Hyderabad: 31 senior vs 22 junior. Sales 91 vs Finance 115. Bengaluru Finance 75 vs IT 52. Mumbai: 125 junior vs 67 mid."))) + final("Option 4"),
 [("1", "31 > 22."), ("2", "91 < 115."), ("3", "75 > 52."), ("5", "125 > 67.")],
 opts=["In the Hyderabad office, the number of senior employees is more than the number of junior employees.",
       "All three offices put together, the number of Sales employees is less than the number of Finance employees.",
       "In the Bengaluru office, the number of Finance employees is more than the number of IT employees.",
       "Number of female junior employees at Finance and IT departments in the Bengaluru office are equal.",
       "In the Mumbai office, the number of junior employees is more than the number of mid-level employees."])

PROFIT = table(["Month", "Ratan", "Shri", "Tamal", "Upanshu"], [
    ["Jan", "−20", "x", "−10", "2z"], ["Feb", "−10", "y", "−10", "2z"], ["Mar", "x", "−25", "x/2", "0"], ["Apr", "−25", "−20", "y", "−8"],
    ["May", "–", "y/2", "x", "−10"], ["Jun", "–", "−20", "−20", "0"], ["Jul", "–", "−30", "5", "−x"], ["Aug", "–", "–", "5", "y"],
    ["Sep", "–", "–", "10", "−20"], ["Oct", "–", "–", "−z", "−28"], ["Nov", "–", "–", "–", "z"], ["Dec", "–", "–", "–", "−15"]])
X.group("26-28", "Traders on probation", context=X.G["26-28"]["text"].replace("[[IMG:p017_5]]", "").replace("─", "−") + "\n\n" + PROFIT,
 setsol=steps(("Ratan", p("Still in after March but out after April: −30 + x ≥ −20 and x − 35 < −20, so 10 ≤ x ≤ 14.")),
              ("Upanshu’s x", p("Upanshu survives May–July: −10 + 0 − x ≥ −20, so x ≤ 10. Hence x = 10.")),
              ("y", p("Shri survives March–May (−45 + y/2 ≥ −20, so y ≥ 50) but is out after July (y/2 − 50 < −20, so y < 60). Upanshu survives May–October: y − 58 ≥ −10, so y ≥ 58. y is even (y/2 is a whole number): y = 58.")),
              ("z", p("Upanshu survives September–November: −48 + z ≥ −20, so z ≥ 28. His year totals 5z − 33.")),
              ("Profit table with x = 10, y = 58", p("Every other check (including Tamal surviving to September and leaving after October) holds for these values."))),
 concept=p("Each termination month gives an inequality that fails in that month and holds in every earlier one."))
X.q(26, "E", ["DI::Data_Tables"], "Hard",
 "Ratan’s and Shri’s exit months pin x.",
 steps(("Lower bound", p("Ratan survives March: −20 − 10 + x ≥ −20, so x ≥ 10.")),
       ("Upper bound", p("Upanshu survives May–July: −10 + 0 − x ≥ −20, so x ≤ 10."))) + final("Option 5: x = 10"),
 [("1", "Too loose."), ("2", "12 and 14 break Upanshu’s May–July check."), ("3", "Too loose."), ("4", "Too loose.")])
X.q(27, "A", ["DI::Data_Tables"], "Hard",
 "Use Shri’s checks with x = 10.",
 steps(("Shri", p("Survives March–May: y ≥ 50. Out after July: y/2 − 20 − 30 < −20, so y < 60.")),
       ("Upanshu", p("Survives May–October: −10 + 0 − 10 + y − 20 − 28 ≥ −10, so y ≥ 58.")),
       ("Even", p("y/2 is a whole number, so y = 58."))) + final("Option 1: y = 58"),
 [("2", "56 fails Upanshu’s six-month check."), ("3", "Too loose."), ("4", "Fails Upanshu’s check."), ("5", "Too loose.")])
X.q(28, "A", ["DI::Data_Tables"], "Hard",
 "Add Upanshu’s months with x = 10 and y = 58 (in ₹ ’000).",
 steps(("Total", p("2z + 2z + 0 − 8 − 10 + 0 − 10 + 58 − 20 − 28 + z − 15 = 5z − 33.")),
       ("Bound", p("September–November: −20 − 28 + z ≥ −20, so z ≥ 28. The total is at least 5 × 28 − 33 = 107, with no upper limit."))) + final("Option 1: at least ₹107,000"),
 [("2", "Too high a floor."), ("3", "Not fixed."), ("4", "Not fixed."), ("5", "No upper bound.")])

import x2026_dm, x2026_valr, x2026_gk  # noqa: E402,F401
