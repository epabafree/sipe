# -*- coding: utf-8 -*-
# XAT 2023: Quantitative Ability & DI (Q49–76). VALR, Decision Making and GK: x2023_valr.py, x2023_dm.py, x2023_gk.py.
from fmt import steps, final, trap, table, p
from xatlib import Xat
import x2023_figs as F

X = Xat(2023)
SLIP = lambda *o: [(x, "Does not satisfy the conditions.") for x in o]
DS = ["Statement 1 alone is sufficient to answer the question, but statement 2 alone is not sufficient.",
      "Statement 2 alone is sufficient to answer the question, but statement 1 alone is not sufficient.",
      "Each statement alone is sufficient.",
      "Both statements together are sufficient, but neither of them alone is sufficient.",
      "Statements 1 & 2 together are not sufficient."]

X.q(49, "E", ["Number_System::Digits"], "Medium", "Second digit = first × third, all digits distinct, the fourth smallest.",
 steps(("First digit 1", p("Then second = third, not allowed.")),
       ("First digit 2", p("Second = 2 × third: (third 3, second 6) or (4, 8). The fourth digit must be smaller than all: 1. Codes 2631 and 2841.")),
       ("First digit 3", p("Second = 3 × third: third 2, second 6; fourth 1: 3621. (Third 3 repeats the 3.)")),
       ("Total", p("3 codes."))) + final("Option 5: 3"),
 [("1", "Misses some."), ("2", "Misses some."), ("3", "Counts an invalid code."), ("4", "Counts invalid codes.")])

X.q(50, "A", ["Number_System::Cyclicity"], "Medium", "Write out the sequence until it repeats.",
 steps(("Sequence", p("1, 2, 4, 8, 16, 7, 14, 5, 10, 1, … repeats every 9 presses (after press 9 the display is back to 1).")),
       ("68 presses", p("68 = 7 × 9 + 5, so the display matches the one after 5 presses: 1 → 2 → 4 → 8 → 16 → 7."))) + final("Option 1: 7"),
 [("2", "Off by one cycle."), ("3", "Off by one."), ("4", "Off by one."), ("5", "Off by one.")],
 q="Haruka’s calculator has a special △ key:\n\nRule 1: If the display shows a one-digit number, pressing △ replaces it with twice its value.\n\nRule 2: If the display shows a two-digit number, pressing △ replaces it with the sum of its two digits.\n\nHaruka enters 1 and then presses △ repeatedly. After 68 presses, what will be the displayed number?")

X.q(51, "E", ["Arithmetic::Averages"], "Easy", "Average 40 and nobody exactly 40.",
 steps(("Must", p("If all five scored above 40 the average would exceed 40. So at least one scored below 40.")),
       ("Others", p("Each other option fails for some valid set of marks (five scores above 10, total 200, none equal to 40)."))) + final("Option 5"),
 [("1", "Fails for 20, 41, 41, 49, 49."), ("2", "Fails for 11, 11, 11, 83, 84."), ("3", "Fails for 11, 11, 11, 83, 84."), ("4", "Fails for 20, 41, 41, 49, 49.")])

X.q(52, "A", ["Modern_Maths::Probability"], "Medium", "Count adjacent pairs on an 8 × 8 grid.",
 steps(("Adjacent pairs", p("Each row has 7 side-by-side pairs: 8 × 7 = 56; columns give another 56. Total 112.")),
       ("All pairs", p(r"\(\binom{64}{2} = 2016\).")),
       ("Probability", p("112/2016 = 1/18."))) + final(r"Option 1: \(\tfrac{112}{2016}\)"),
 [("2", "Far too large."), ("3", "Not this count."), ("4", "Slip."), ("5", "Slip.")],
 opts=[r"\(\tfrac{112}{2016}\)", r"\(\tfrac{1}{3}\)", r"\(\tfrac{512}{100034}\)", r"\(\tfrac{3}{97}\)", r"\(\tfrac{7}{108}\)"])

X.q(53, "B", ["Number_System::HCF_and_LCM"], "Medium", "Seven distinct multiples of g sum to at least 28g.",
 steps(("Bound", p("g(1 + 2 + … + 7) = 28g ≤ 1740 and g must divide 1740.")),
       ("Largest", p("1740 = 2² × 3 × 5 × 29; the largest divisor with 1740/g ≥ 28 is 60 (1740/60 = 29: use 1, 2, …, 6 and 8 times 60)."))) + final("Option 2: 60"),
 [("1", "Not the largest."), ("3", "Doesn’t divide 1740."), ("4", "Doesn’t divide 1740."), ("5", "60 works.")])

X.Q[54]["override"] = "C"
X.q(54, "C", ["Geometry::Triangles"], "Hard", "X-to-slip-2 is a median of the triangle formed with slips 1 and 3.",
 steps(("Apollonius", p(r"With ball speed v and slip gap d: \((4v)^2 = \tfrac12[(3v)^2 + (5v)^2] - d^2\), so \(d = v\) (in metres, v in m/s). The asked distance is 4v.")),
       ("Statement 1", p("v = 3.6 km/h = 1 m/s, so the distance is 4 m. Sufficient.")),
       ("Statement 2", p("2d = 2 m gives d = 1, so v = 1 and the distance is 4 m. Sufficient.")),
       ("Note", p("These numbers make 3v + 2v = 5v, which puts X on the line of slips, against the setup. Because of this the question was scored for all candidates in the exam."))) + final("Option 3"),
 [("1", "Statement 2 also fixes v."), ("2", "Statement 1 also works."), ("4", "Each works alone."), ("5", "Each works alone.")],
 opts=DS)

X.q(55, "C", ["Geometry::Trigonometry"], "Medium", r"Let \(a = \sin^2 15^\circ\), \(b = \sin^2 75^\circ = \cos^2 15^\circ\), so a + b = 1.",
 steps(("Numerator", r"\[a^3 + b^3 + 6ab\]\[= (a + b)^3 - 3ab(a + b) + 6ab\]\[= 1 + 3ab\]"),
       ("Denominator", r"\[a^2 + b^2 + 5ab\]\[= (a + b)^2 + 3ab = 1 + 3ab\]"),
       ("Ratio", p("1."))) + final("Option 3: 1"),
 [("1", "Not equal."), ("2", "Slip."), ("4", "That is ½ sin 30°."), ("5", "1 is listed.")],
 q=r"Find the value of \(\dfrac{N}{D}\), where" "\n\n" r"\[N = \sin^6 15^\circ + \sin^6 75^\circ\]\[+\, 6\sin^2 15^\circ \sin^2 75^\circ\]" "\n\n" r"\[D = \sin^4 15^\circ + \sin^4 75^\circ\]\[+\, 5\sin^2 15^\circ \sin^2 75^\circ\]",
 opts=[r"\(\sin 15^\circ + \sin 75^\circ\)", r"\(\tfrac{6}{5}\)", "1", r"\(\sin 15^\circ \cos 15^\circ\)", "None of the above"])

X.q(56, "D", ["Arithmetic::Boats_and_Streams"], "Medium", "Equal distances when they meet.",
 steps(("Meeting", p("Rahim travels 5 min, the speedboat 4 min: 5(r − c) = 4(s − c).")),
       ("Statement 2", p("r − c = 10 km/h, so s − c = 12.5. Without s, c and r stay unknown.")),
       ("Statement 1", p("s = 30 alone leaves r and c linked by one equation.")),
       ("Together", p("c = 17.5, r = 27.5 km/h."))) + final("Option 4"),
 [("1", "One equation, two unknowns."), ("2", "Gives upstream speed only."), ("3", "Neither works alone."), ("5", "Together they work.")], opts=DS)

X.q(57, "A", ["Arithmetic::Percentages"], "Medium", "Let them have played P and won 0.4P.",
 steps(("50%", p("0.4P + n = 0.5(P + n), so n = 0.2P.")),
       ("60%", p("0.4P + n + 15 = 0.6(P + n + 15): 0.6P + 15 = 0.72P + 9, so P = 50."))) + final("Option 1: 50"),
 [("2", "Fails the second condition."), ("3", "Fails."), ("4", "n follows from P."), ("5", "Fails.")])

X.q(58, "E", ["Geometry::Triangles"], "Medium", "AD is common to both right triangles.",
 steps(("Difference", p("Since BE = BD + DE = 3:") + r"\[AB^2 - AE^2 = BD^2 - DE^2\]\[= (BD + DE)(BD - DE)\]\[= 3(BD - DE)\]"),
       ("Add 6CD", p("CD = 5 − BD, so the expression is 3BD − 3DE + 30 − 6BD = 30 − 3(BD + DE) = 21."))) + final("Option 5: 21"),
 SLIP("1", "2", "3", "4"),
 q=r"ABC is a triangle with BC = 5. D is the foot of the perpendicular from A on BC. E is a point on CD such that BE = 3. The value of \(AB^2 - AE^2 + 6CD\) is:")

X.q(59, "D", ["Arithmetic::Simple_and_Compound_Interest"], "Medium", "Interest is on the principal still owed each year.",
 steps(("Repayments", p("Year 1: 0.2P repaid; year 2: 0.4P; year 3: 0.4P.")),
       ("Interest", p("10% of P + 0.8P + 0.4P = 0.22P.")),
       ("Gain", p("Stocks give 2P; he paid P + 0.22P. Gain 0.78P = 97,500, so P = 1,25,000."))) + final("Option 4: 125000"),
 SLIP("1", "2", "3", "5"))

X.q(60, "A", ["Arithmetic::Progressions"], "Medium", "Equal ratios at months 4 and 6.",
 steps(("Ratio", p(r"\(\dfrac{x/16}{x - 60000} = \dfrac{x/64}{x - 90000}\), so 4(x − 90000) = x − 60000.")),
       ("Solve", p("3x = 3,00,000: x = ₹1,00,000."))) + final("Option 1: Rs. 100000"), SLIP("2", "3", "4", "5"))

X.q(61, "D", ["Arithmetic::Profit_and_Loss"], "Easy", "Take the printed price as 100.",
 steps(("Prices", p("Bought at 75, sold at 90.")), ("Profit", p("15/75 = 20%."))) + final("Option 4: 20"),
 [("1", "Subtracts the discounts."), ("2", "Profit on the printed price."), ("3", "Slip."), ("5", "20 is listed.")])

X.q(62, "B", ["Algebra::Modulus"], "Medium", "Break at x = −3, 2 and 4.",
 steps(("Pieces", p("x ≤ −3: A = −9. −3 ≤ x ≤ 2: A = 2x − 3 (from −9 to 1). 2 ≤ x ≤ 4: A = 4x − 7 (1 to 9). x ≥ 4: A = 9.")),
       ("Max |A|", p("9."))) + final("Option 2: 9"),
 [("1", "Not reachable."), ("3", "Not the maximum."), ("4", "Not the maximum."), ("5", "A is bounded.")],
 q=r"Given \(A = |x + 3| + |x - 2| - |2x - 8|\). The maximum value of \(|A|\) is:")

X.q(63, "D", ["Geometry::Coordinate_Geometry"], "Easy", "A and B share x = a, so AB is vertical.",
 steps(("Base", p("AB = (b + 4c) − (b − 2c) = 6c.")),
       ("Height", p("Horizontal distance from C: a − (−2a) = 3a.")),
       ("Area", p("½ × 6c × 3a = 9ac."))) + final("Option 4: 9ac"),
 [("1", "b cancels out."), ("2", "b cancels out."), ("3", "Wrong pair."), ("5", "9ac is listed.")])

X.q(64, "E", ["Number_System::Factors"], "Hard", "Factor the left side.",
 steps(("Factor", p("x(x − p) − y(y + p) = (x + y)(x − y − p) = 7p.")),
       ("Cases", p("x + y ≥ 2, so (x + y, x − y − p) is (7, p), (p, 7), (7p, 1) or, for p = 7, (49, 1) / (7, 7).")),
       ("Parity", p("x + y and x − y must have the same parity. (7, x − y = 2p): odd vs even. (7p, x − y = p + 1): opposite parity. (p, p + 7) needs y < 0. No case works.")),
       ("So", p("No positive integers satisfy the equation, so none of 1, 3, 5, 7 can be the minimum."))) + final("Option 5: None of the above"),
 [("1", "Not achievable."), ("2", "Not achievable."), ("3", "Not achievable."), ("4", "Not achievable.")])

X.q(65, "C", ["Algebra::Sequences_and_Series"], "Medium", "Take reciprocals.",
 steps(("Pattern", p(r"\(\dfrac{1}{a_{n+1}} = 1 + \dfrac{1}{a_n}\), and \(a_1 = 1\), so \(a_n = \tfrac1n\).")),
       ("Telescope", p(r"\(a_n a_{n+1} = \tfrac1n - \tfrac{1}{n+1}\). Summing from 1 to 2008: \(1 - \tfrac{1}{2009} = \tfrac{2008}{2009}\)."))) + final(r"Option 3: \(\tfrac{2008}{2009}\)"),
 [("1", "Slip."), ("2", "Inverted."), ("4", "Slip."), ("5", "Slip.")],
 q=r"Consider \(a_{n+1} = \dfrac{1}{1 + \frac{1}{a_n}}\) for n = 1, 2, …, 2008, 2009, where \(a_1 = 1\). Find the value of \(a_1a_2 + a_2a_3 + a_3a_4 + \dots + a_{2008}a_{2009}\).",
 opts=[r"\(\tfrac{2009}{1000}\)", r"\(\tfrac{2009}{2008}\)", r"\(\tfrac{2008}{2009}\)", r"\(\tfrac{6000}{2009}\)", r"\(\tfrac{2008}{6000}\)"])

X.q(66, "E", ["Geometry::Mensuration"], "Easy", "Unfold two faces into a 2 × 4 rectangle.",
 steps(("Unfold", p(r"Across the floor and up a wall: a straight line over a 4 × 2 rectangle, \(\sqrt{16 + 4} = 2\sqrt5\) m."))) + final(r"Option 5: \(2\sqrt5\) metres"),
 [("1", "Along three edges."), ("2", "Floor diagonal plus an edge."), ("3", "Through the air: the ant can’t fly."), ("4", "Slip.")],
 opts=["6 metres", r"\((2\sqrt2 + 2)\) metres", r"\(2\sqrt3\) metres", r"\(2\sqrt6\) metres", r"\(2\sqrt5\) metres"])

X.q(67, "B", ["Algebra::Linear_Equations"], "Easy", "Undo the steps.",
 steps(("Sum", p("(2a − 20)/5 + (2b − 20)/5 = 16 gives a + b = 60.")),
       ("Max difference", p("59 − 1 = 58."))) + final("Option 2: 58"), SLIP("1", "3", "4", "5"))

X.q(68, "A", ["Geometry::Quadrilaterals"], "Medium", "Equilateral side from the area; AB is its height.",
 steps(("Side", p(r"\(\tfrac{\sqrt3}{4}s^2 = 4\sqrt3\), so s = 4, and the height (= AB) is \(2\sqrt3\).")),
       ("Angle", p("AQ ∥ PC, so AQ meets AD at 60° and AB at 30°.")),
       ("Area", p(r"BQ = AB tan 30° = 2. Area = ½ × \(2\sqrt3\) × 2 = \(2\sqrt3\)."))) + final(r"Option 1: \(2\sqrt3\)"),
 SLIP("2", "3", "4", "5"),
 q=r"ABCD is a trapezoid where BC is parallel to AD and perpendicular to AB, with BC < AD. P is a point on AD such that CPD is an equilateral triangle. Q is a point on BC such that AQ is parallel to PC. If the area of triangle CPD is \(4\sqrt3\), find the area of triangle ABQ.",
 opts=[r"\(2\sqrt3\)", r"\(4\sqrt3\)", "4", r"\(8\sqrt3\)", "None of the above"])

X.q(69, "E", ["Arithmetic::Mixtures_and_Alligations"], "Easy", "Lime comes only from the jar.",
 steps(("Ratio", p("The bigger jar is 85 : 5 : 10 water : lime : sugar, so water is 85 out of 100."))) + final("Option 5: 85"),
 [("1", "Slip."), ("2", "Slip."), ("3", "Slip."), ("4", "Slip.")],
 trap("The data about the glass is not needed: the final ratio already gives the answer."))

X.q(70, "B", ["Modern_Maths::Permutations_and_Combinations"], "Medium", "List the scores from the top.",
 steps(("Scores", p("Section 1 gives 2c − 0.5(10 − c) = 2.5c − 5; sections 2 and 3 give multiples of 3 and 5 up to 80.")),
       ("Top", p("100, 97.5, 97, 95, 94.5, 94, …"))) + final("Option 2: 94"),
 [("1", "Seventh."), ("3", "Not reachable."), ("4", "Fourth."), ("5", "94 is listed.")])

X.group("71-73", "Money and well-being on four islands",
 context=X.G["71-73"]["text"].replace("following.Comprehension:", "following.\n\n").replace("[[IMG:p035_5]]", F.G1 + "\n\n" + F.G2).replace("[[IMG:p036_4]]",
   F.G3 + "\n\nIndex of monetization: percentage of the fish catch sold outside the islands. Momentary affect: mood captured at various points in a day over several days. ESM: expressed sentiment method. ‘Life satisfaction’ and ‘satisfaction with life’ mean the same."),
 directions="Go through the information given below, and answer the THREE questions that follow.",
 concept=p("Read each graph for its shape and ranges; for ‘can be inferred’, reject any rule that one island breaks."))
X.q(71, "C", ["DI::Graphs_and_Charts"], "Easy", "Steep rise, then flattening.",
 steps(("Shape", p("Satisfaction climbs fast at low GDP and levels off at high GDP: a logarithmic curve."))) + final(r"Option 3: y = log(x)"),
 [("1", "A straight line doesn’t flatten."), ("2", "Gets steeper."), ("4", "Falls."), ("5", "Gets steeper.")],
 opts=["y = x", r"\(y = x^2\)", r"\(y = \log(x)\)", r"\(y = \dfrac{1}{x^2}\)", r"\(y = e^x\)"])
X.q(72, "E", ["DI::Graphs_and_Charts"], "Medium", "Compare the box plots’ spreads.",
 steps(("D panel", p("Niijhum Dwip’s monetization index runs from about 25 to 100, the widest range.")),
       ("Others", p("A–D are ‘whenever’ rules that some pair of islands breaks."))) + final("Option 5"),
 [("1", "Gizo has higher affect balance and the same satisfaction as Roviana."), ("2", "Not consistent."), ("3", "Not consistent."), ("4", "Not consistent.")])
X.q(73, "C", ["DI::Graphs_and_Charts"], "Medium", "Fishing ÷ economic on each radar.",
 steps(("Ratios", p("Roviana about 2 ÷ 1; Gizo 2 ÷ 1.5; Niijhum Dwip 1.5 ÷ 1.5; Chittagong 1 ÷ 2.")),
       ("Highest", p("Roviana."))) + final("Option 3: Roviana"),
 [("1", "About 1.3."), ("2", "About 0.5."), ("4", "About 1."), ("5", "The ratios differ.")])

COV = table(["Age", "Total", "F", "M"], [
    ["All", "117,586*", "62,434", "53,825"], ["Unknown", "235", "", ""], ["0–18", "22,362", "11,147", "10,880"], ["19–30", "32,860", "18,768", "13,743"],
    ["31–40", "24,110", "12,693", "11,118"], ["41–50", "14,120", "7,264", "6,688"], ["51–60", "11,174", "5,567", "5,523"], ["61–70", "7,300", "3,756", "3,513"],
    ["71–80", "3,429", "1,875", "1,534"], ["81+", "1,996", "1,276", "708"]])
X.group("74-76", "Covid cases by age and gender",
 context=("The table gives the age and gender distribution of Covid-positive cases in a country. Part of the data is missing, shown as unknown categories. "
          "Of all cases, 1,327 have unknown gender. F = female, M = male.\n\n" + COV +
          "\n\n*Includes fewer than 5 cases in age groups 19–30 and 51–60 who reported gender as Other/Transgender.\n\n"
          "In the unknown age category, the shares of males and females in the total are the same as the shares of males (All) and females (All) in the total of all confirmed cases."),
 directions="Go through the information given below, and answer the THREE questions that follow.",
 setsol=steps(("Unknown gender by age", table(["Age", "Unknown gender"], [["0–18", "335 (1.50%)"], ["19–30", "349 (1.06%)"], ["31–40", "299 (1.24%)"], ["41–50", "168 (1.19%)"], ["51–60", "84 (0.75%)"], ["61–70", "31 (0.42%)"], ["71–80", "20 (0.58%)"], ["81+", "12 (0.60%)"], ["Unknown age", "29 (12.3%)"]]))),
 concept=p("Unknown = total − female − male in each row; compare as percentages of the row total."))
X.q(74, "D", ["DI::Data_Tables"], "Easy", "Apply the overall female share to 235.",
 steps(("Share", p("62,434 ÷ 117,586 ≈ 53.1%.")), ("Females", p("235 × 0.531 ≈ 125.")),
       ("Note", p("This question was dropped from scoring in the exam for ambiguity; the working above follows the stated assumption."))) + final("Option 4: 125"),
 SLIP("1", "2", "3", "5"))
X.q(75, "E", ["DI::Data_Tables"], "Easy", "Female ÷ total per age group.",
 steps(("Shares", p("81+: 1276/1996 ≈ 63.9%, far above 19–30 (57.1%) and the rest."))) + final("Option 5: 81+"),
 [("1", "51.5%."), ("2", "52.6%."), ("3", "51.4%."), ("4", "49.8%.")])
X.q(76, "D", ["DI::Data_Tables"], "Medium", "Use the unknown-gender percentages.",
 steps(("1", p("Unknown age: 29 of 235 (12.3%) have no gender, far above any age group. True.")),
       ("2", p("From 31–40 to 61–70 the share falls (1.24 → 0.42), so older patients give gender more often. False.")),
       ("3", p("81+: 0.60% vs 0–18: 1.50%. True.")),
       ("Note", p("This question was dropped from scoring in the exam for ambiguity."))) + final("Option 4: 1 and 3"),
 [("1", "Statement 1 is also true."), ("2", "Statement 2 is false."), ("3", "Statement 2 is false."), ("5", "Statement 2 is false.")],
 q="Which of the following is true for the ‘unknown gender’ category?\n\n1. Unknown-age patients are less likely (in percentage terms) to provide information about gender than any other age category.\n\n2. Between 31 and 80, as age increases, patients are less likely (in percentage terms) to provide information about gender.\n\n3. Elderly (81+) patients are more likely to give information about gender than the 0–18 age group.")

import x2023_valr, x2023_dm, x2023_gk  # noqa: E402,F401
