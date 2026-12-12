# -*- coding: utf-8 -*-
# Cope Launcher XAT Mock 2: Quantitative Ability (Q58–85).
# Decision Making (Q1–25), English & Logical Reasoning (Q26–57), General Knowledge (Q86–115): xcl2_dm.py, xcl2_valr.py, xcl2_gk.py.
from fmt import steps, final, table, p
from xatlib import Xat
import xcl2_figs as F

SCHEME = {"right": 1, "wrong": -0.25, "noNeg": [], "freeSkips": None, "name": "Marks as printed", "exam": "XAT pacing (2013 pattern)",
          "rule": "Each question in Part A carries the marks printed on it (1, 1.5 or 2) and General Knowledge questions carry 1 each. A correct answer earns them; a wrong answer loses a quarter of them",
          "mins": {"DM": 45, "VALR": 45, "XQA": 50, "GK": 20}}
X = Xat(3102, "xcl2.json", key="XCL02", scheme=SCHEME)
SLIP = lambda *o: [(x, "Does not fit the conditions.") for x in o]
def fin(a, v=""): return final(f"Option {'ABCDE'.index(a) + 1}" + (f": {v}" if v else ""))
DS = ["Statement I alone is sufficient to answer the question.", "Statement II alone is sufficient to answer the question.",
      "Statements I and II together are sufficient, but neither alone is sufficient.", "Either statement I or statement II alone is sufficient.",
      "Neither statement I nor statement II is necessary to answer the question."]

X.q(58, "D", ["Geometry::Quadrilaterals"], "Hard", "T₅ bisects both T₂T₄ and T₁T₆, so T₁T₂T₆T₄ is a parallelogram.",
 steps(("Set up", p("Let T₃T₄ = 4x, so T₄T₅ = T₅T₂ = 3x and T₂T₄ = 6x. T₇ divides T₂T₃ in the ratio T₂T₄ : T₃T₄ = 3 : 2 (angle-bisector ratio).")),
       ("Parallel", p("T₄T₆ ∥ T₁T₂ and T₄T₆ = T₁T₂ = 72. T₆T₇ lies on the same line, so triangle T₃T₆T₇ ~ triangle T₃T₁T₂.")),
       ("Scale", p("T₆T₇ = 72 × T₃T₇/T₃T₂ = 72 × 2/5 = 28.8.")), ("Total", p("T₄T₇ = 72 + 28.8 = 100.8 m."))) + fin("D", "100.8 m"), SLIP("1", "2", "3", "5"))
X.q(59, "B", ["Arithmetic::Averages"], "Medium", "Smallest 2 and range 9 make the largest 11.",
 steps(("Shape", p("Two modes, each appearing twice, with 2, 3, 10 once: 2, 3, x, x, y, y, z, 10, 11 with y the median and larger mode.")),
       ("Mean = y", p("26 + 2x + 2y + z = 9y, so 2x + z + 26 = 7y with 3 < x < y < z < 10.")), ("Only", p("(x, y, z) = (4, 6, 8): one list."))) + fin("B", "1"),
 SLIP("1", "3", "4", "5"))
X.q(60, "D", ["Arithmetic::Time_Speed_and_Distance"], "Medium", "Let the speeds be x, y, z.",
 steps(("Equations", p("5x + 3y + 6z = 200 and 9x + 6y + z = 310. Doubling the first and subtracting: x + 11z = 90.")),
       ("Integers", p("(x, z) = (13, 7), (24, 6) or (2, 8); only (13, 7) gives a whole y.")), ("Bhika", p("y = (200 − 65 − 42)/3 = 31."))) + fin("D", "31"), SLIP("1", "2", "3", "5"))
X.q(61, "C", ["Modern_Maths::Probability"], "Hard", "P(head) = 3/5, P(tail) = 2/5.",
 steps(("Target", p("With t tails in 10 rounds Vikas gains 5t − 2(10 − t) = 7t − 20; he needs at least 30, so t ≥ 8.")),
       ("Sum", p(r"\[\frac{^{10}C_8 2^8 3^2 + {}^{10}C_9 2^9 3 + 2^{10}}{5^{10}}\]")), ("Simplify", p(r"\(\dfrac{2^8(405 + 60 + 4)}{5^{10}} = \dfrac{469 \times 2^8}{5^{10}}\)."))) + fin("C"),
 SLIP("1", "2", "4", "5"), opts=[r"\(\dfrac{463 \times 2^8}{5^{10}}\)", r"\(\dfrac{467 \times 2^8}{5^{10}}\)", r"\(\dfrac{469 \times 2^8}{5^{10}}\)", r"\(\dfrac{461 \times 2^8}{5^{10}}\)", r"\(\dfrac{465 \times 2^8}{5^{10}}\)"])

X.group("62-64", "Four articles, five years",
 context="The bar graph shows the number of units (in hundreds) of four articles – P, Q, R and S – sold by Zectton Ltd. from 2007 to 2011.\n\n" + F.UNITS,
 directions="Answer questions 62 to 64 based on the following information.",
 setsol=steps(("Units ('00)", table(["", "P", "Q", "R", "S"], [["2007", "4", "8", "10", "5"], ["2008", "5", "5.5", "7.5", "9"], ["2009", "8.5", "4.5", "4", "6"], ["2010", "4.5", "7", "6.5", "2"], ["2011", "7", "9", "3.5", "4"], ["Total", "29", "34", "31.5", "26"]]))),
 concept=p("Read each bar carefully; revenue = units × price, so keep units and prices separate until the last step."))
X.q(62, "E", ["DI::Graphs_and_Charts"], "Medium", "2009 prices are 1.21 × 2007 prices.",
 steps(("At 2007 prices", p("9 × 850 + 7 × 450 + 5 × 400 + 10 × 600 = 18,800.")), ("2009", p("18,800 × 1.21 = ₹22,748: not listed."))) + fin("E"), SLIP("1", "2", "3", "4"))
X.q(63, "E", ["DI::Graphs_and_Charts"], "Medium", "Let the 2008 price be p.",
 steps(("2009", p("2,300 units × 1.2p = 2,760p.")), ("2011", p("2,350 units × 1.1p = 2,585p.")), ("Gap", p("175/2,585 ≈ 6.8%."))) + fin("E", "6.8%"), SLIP("1", "2", "3", "4"))
X.q(64, "D", ["DI::Graphs_and_Charts"], "Easy", "Total units × price.",
 steps(("Revenue", p("p = 2,900 × 18 = 52,200; q = 3,400 × 12 = 40,800; r = 3,150 × 16 = 50,400; s = 2,600 × 20 = 52,000.")), ("Order", p("p > s > r > q."))) + fin("D"),
 SLIP("1", "2", "3", "5"))
X.q(65, "D", ["Arithmetic::Miscellaneous"], "Easy", "256 teams halve each round.",
 steps(("Rounds", p("256 → 128 → 64 → 32 → 16 → 8 → 4 → 2 → 1: 8 rounds.")), ("Semi-finalist", p("Plays every round up to the semi-final: 7 matches."))) + fin("D", "7"), SLIP("1", "2", "3", "5"))
X.q(66, "A", ["Number_System::Equations"], "Medium", "10m + 12p + 15c = 180 with c < p < m.",
 steps(("Divisibility", p("12p + 15c must be a multiple of 10: p a multiple of 5, c even.")), ("Solutions", p("(m, p, c) = (6, 5, 4) or (9, 5, 2): 15 or 16 books."))) + fin("A", "15"),
 SLIP("2", "3", "4", "5"))
X.q(67, "B", ["Arithmetic::Mixtures"], "Easy", "Wine is 40% of the cocktail, 30% after.",
 steps(("Wine removed", p("The 17 ml taken out carried 40% wine = 6.8 ml, and the wine dropped by 10% of the glass.")), ("Volume", p("0.1x = 6.8, x = 68 ml."))) + fin("B", "68"), SLIP("1", "3", "4", "5"),
 opts=["51", "68", "85", "40", "Cannot be determined"])
X.q(68, "E", ["Geometry::Coordinate_Geometry"], "Medium", "The line through (1, 2) and (4, 6) is 4x − 3y = −2.",
 steps(("Parallel", p("The third vertex lies on 4x − 3y = −10, parallel to the base, so the height is fixed: 8/5.")), ("Area", p("½ × 5 × 8/5 = 4 whatever the vertex."))) + fin("E"),
 [("1", "Not needed."), ("2", "Not needed."), ("3", "Not needed."), ("4", "Neither is needed.")], opts=DS)
X.q(69, "B", ["Algebra::Progressions"], "Medium", "With all terms positive and c < d, the ratio exceeds 1.",
 steps(("I", p("−1, 2, −4, 8, −16 gives a > e; −16, 8, −4, 2, −1 gives a < e.")), ("II", p("r > 1, so a < e."))) + fin("B"),
 [("1", "Can go either way."), ("3", "II alone works."), ("4", "I fails."), ("5", "II is needed.")], opts=DS)
X.q(70, "A", ["Arithmetic::Time_Speed_and_Distance"], "Hard", "Take the track as 120 m.",
 steps(("At A", p("Lap times 24, 15, 20 s: together at A first after 120 s.")),
       ("Anywhere", p("Tolu–Molu meet every 120/3 = 40 s, Tolu–Golu every 120/11 s; all three together first at LCM(40, 120/11) = 120 s.")), ("Ratio", p("1 : 1."))) + fin("A", "1 : 1"),
 SLIP("2", "3", "4", "5"))
X.q(71, "E", ["Arithmetic::Profit_and_Loss"], "Medium", "Let costs be x, y and sales 6a, 5a packets.",
 steps(("No profit", p("0.2x × 6a = 0.3y × 5a gives 4x = 5y.")), ("Profit", p("0.6ax + 1.25ay = 800,000 gives only the product ax.")), ("Verdict", p("x − y can’t be found."))) + fin("E"), SLIP("1", "2", "3", "4"))
X.q(72, "C", ["Geometry::Triangles"], "Medium", "Integer right triangles with a side 39 and all sides ≤ 48.",
 steps(("Triangle", p("(15, 36, 39) only.")), ("x and y", p("Altitude x = 15 × 36/39; circumradius y = 39/2.")), ("Product", p("x × y = 15 × 36/2 = 270."))) + fin("C", "270"), SLIP("1", "2", "4", "5"))

X.group("73-74", "Science and engineering graduates",
 context=("The pie charts relate to US residents aged 25 or older with a science and engineering bachelor’s degree in 2012. A first chart splits them into native and foreign born (no values are printed); "
          "the charts below give the region of birth of the foreign born, and the country of birth of those born in Asia.\n\n" + F.REGION + "\n\n" + F.ASIA),
 directions="Answer questions 73 and 74 based on the following information.", concept=p("Chain the shares: a slice of a slice is (angle/360) × percentage."))
X.q(73, "B", ["DI::Graphs_and_Charts"], "Medium", "Korea 19% of Asia = 1,14,000.",
 steps(("Asia", p("6,00,000; China 14% = 84,000.")), ("Latin America", p("60/210 × 6,00,000 ≈ 1,71,429.")), ("Ratio", p("60 : (210 × 0.14) = 60 : 29.4 = 100 : 49."))) + fin("B", "100 : 49"),
 SLIP("1", "3", "4", "5"))
X.q(74, "C", ["DI::Graphs_and_Charts"], "Medium", "Foreign born = 14/85 of 2,04,000 = 33,600.",
 steps(("India", p("33,600 × 210/360 × 33% = 6,468."))) + fin("C", "6,468"), SLIP("1", "2", "4", "5"))
X.q(75, "A", ["Geometry::Mensuration"], "Hard", "Cuts add new circular faces; curved area is unchanged.",
 steps(("Original", p(r"Height = radius = r, slant \(r\sqrt2\): total area \(\pi r^2(1 + \sqrt2)\).")),
       ("New faces", p(r"26 cuts, each adding two circles of radius kr/27: \[2\pi r^2 \sum_{k=1}^{26} \frac{k^2}{729} = \frac{12402}{729}\pi r^2\] \[= \frac{1378}{81}\pi r^2\]")),
       ("Times more", p(r"\(\dfrac{1378}{81(1 + \sqrt2)} = \dfrac{1378(\sqrt2 - 1)}{81}\)."))) + fin("A"), SLIP("2", "3", "4", "5"),
 q="A carat in the shape of a right circular cone is divided into 27 pieces of equal thickness by cuts parallel to the base. If the semi-vertical angle is 45°, the combined total surface area of the pieces is how many times more than the total surface area of the carat?",
 opts=[r"\(\dfrac{1378(\sqrt2 - 1)}{81}\)", r"\(1 + \dfrac{1378(\sqrt2 + 1)}{81}\)", r"\(1 + \dfrac{1378(\sqrt2 - 1)}{81}\)", r"\(\dfrac{1378(\sqrt2 + 1)}{81}\)", "None of the above"])
X.q(76, "A", ["Arithmetic::Time_and_Work"], "Hard", "Rates 1, 2, 3 units a day; total 90 units.",
 steps(("x", p("x% takes 0.9x/6 = 0.15x days, an integer: x = 40 (6 days, 36 units).")),
       ("Who goes", p("Cost per unit: Ashi 2, Harpu 1.5, Kangki 2. Dropping Ashi (54 units at 5/day = 10.8 days) or Harpu breaks the integer condition; dropping Kangki leaves 54 units at 3/day = 18 days at the same cost per unit as dropping Ashi.")),
       ("Total", p("6 + 18 = 24 days."))) + fin("A", "24"), SLIP("2", "3", "4", "5"))

X.group("77-78", "Sharing 84 candies", directions="Answer questions 77 and 78 based on the following information.",
 setsol=steps(("Split", p("Exactly 75% get 1 each or 2 each (all equal); the other 25% get at least 3, and at least 20% of the class get 3–5. So n is a multiple of 4 below 25.")),
              ("Feasible", p("Only n = 20 (5 students share 69 or 54) and n = 24 (6 students share 66 or 48) work; for each, count the ways to give the rest."))),
 concept=p("Turn percentage conditions into integer counts first; then count distributions student by student."))
X.q(77, "A", ["Modern_Maths::Permutations_and_Combinations"], "Hard", "Choose the 75% group, then share the rest among the 25%.",
 steps(("n = 20", p(r"\(^{20}C_{15}\) choices; 405 ways to share either remainder: \(^{20}C_{15} \times 810\).")), ("n = 24", p(r"\(^{24}C_{18}\) choices; 1,458 ways each: \(^{24}C_{18} \times 2916\).")),
       ("Total", p(r"\(162\,[\,^{20}C_{15} \times 5 + {}^{24}C_{18} \times 18\,]\)."))) + fin("A"), SLIP("2", "3", "4", "5"),
 opts=[r"\(162[^{20}C_{15} \times 5 + {}^{24}C_{18} \times 18]\)", r"\(81[^{20}C_{15} \times 5 + {}^{24}C_{18} \times 18]\)", r"\(^{20}C_{15} \times 810 + {}^{24}C_{18} \times 1458\)",
       r"\(^{20}C_{15} \times 405 + {}^{24}C_{18} \times 2916\)", r"\(81[^{20}C_{15} \times 5 + {}^{24}C_{18} \times 36]\)"])
X.q(78, "E", ["Modern_Maths::Permutations_and_Combinations"], "Medium", "Smaller classes leave too many candies for the few big takers.",
 steps(("Check", p("With n = 16 the 4 big takers would need 72 or 60 candies with at least 4 of them on 3–5: impossible. n = 20 works."))) + fin("E", "20"), SLIP("1", "2", "3", "4"))
X.q(79, "E", ["Number_System::HCF_and_LCM"], "Medium", "x must divide both fares, so x ≤ their HCF.",
 steps(("Try t", p("HCF of 49 + (t − 1)² and 10 + t for t = 21…29: 1, 2, 1, 34, 5, 2, 1, 2, 1.")), ("Max", p("34 (t = 24): not among the options."))) + fin("E"), SLIP("1", "2", "3", "4"),
 q="Two tourists hired cabs from two companies at ₹[49 + (t − 1)²] and ₹[10 + t] respectively, where t is the number of hours hired. Both hired for the same whole number of hours between 20 and 30. If each amount paid was a whole multiple of x, what is the maximum possible whole value of x?")
X.q(80, "D", ["Geometry::Circles"], "Medium", "The chord can be at most the smaller circle’s diameter, 2R.",
 steps(("Position", p(r"Then the chord passes through the small circle’s centre, and \(x = \sqrt{(2R)^2 - R^2} = \sqrt3 R\)."))) + fin("D"), SLIP("1", "2", "3", "5"),
 opts=["y is greatest at x = R", "y is greatest at x = 2√3 R", "y is greatest at x = 3R", "y is greatest at x = √3 R", "None of the above"])
X.q(81, "E", ["Algebra::Inequalities"], "Easy", "Write a = x, b = 2y, c = 3z.",
 steps(("AM–HM", p(r"\((a + b + c)\left(\tfrac1a + \tfrac1b + \tfrac1c\right) \ge 9\), with equality at a = b = c.")), ("Minimum", p("9: not listed."))) + fin("E"), SLIP("1", "2", "3", "4"),
 q=r"If x, y and z are positive real numbers, then the minimum value of \[(x + 2y + 3z)\left(\frac1x + \frac1{2y} + \frac1{3z}\right)\] is")
X.q(82, "A", ["Algebra::Quadratic_Equations"], "Medium", "Substitute a = b + c.",
 steps(("Equation", p("Coefficients become 2b, 2a, 2c: bx² + (b + c)x + c = 0.")), ("Roots", p("Discriminant (b + c)² − 4bc = (b − c)², a non-zero perfect square: roots −1 and −c/b."))) + fin("A"),
 SLIP("2", "3", "4", "5"), q="If a, b and c are three distinct integers such that b + c − a = 0, then the roots of the quadratic equation (a + b − c)x² + 2(2a − b − c)x + (a − b + c) = 0 are")
X.q(83, "A", ["LR::Venn_Diagrams"], "Medium", "10 play nothing, so 100 boys and 90 players.",
 steps(("Two-game regions", p("HF = (HC + FC)/2; all three = (HF + HC + FC)/3; 30 + two-game + all = 90.")), ("Hockey vs Football", p("(10 + HC) = (10 + FC) + 6.")),
       ("Solve", p("HC = 18, FC = 12, HF = 15, all three 15.")), ("Football", p("10 + 15 + 12 + 15 = 52."))) + fin("A", "52"), SLIP("2", "3", "4", "5"))

X.group("84-85", "Games at Junior King II", directions="Answer questions 84 and 85 based on the following information.",
 setsol=steps(("Girls", p("Girls = 1120n/(2n + 1); girls/5 must be whole: only n = 3 works, 640 boys and 480 girls.")),
              ("Fill in", table(["Game", "Boys", "Girls"], [["Badminton", "70", "96"], ["Table tennis", "80", "80"], ["Football", "160", "64"], ["Cricket", "150", "120"], ["Volleyball", "180", "120"]]))),
 concept=p("Use divisibility to pin the ratio, then fill a two-row table."))
X.q(84, "C", ["Arithmetic::Ratio_and_Proportion"], "Medium", "Girls: 96 + 80 + 64 + 0.8C + V = 480; boys: 70 + 80 + 160 + C + 1.5V = 640.",
 steps(("Solve", p("C = 150 boys, so 120 girls play cricket."))) + fin("C", "120"), SLIP("1", "2", "4", "5"))
X.q(85, "B", ["Arithmetic::Ratio_and_Proportion"], "Easy", "Boys: cricket 150, volleyball 180.", steps(("Difference", p("30."))) + fin("B", "30"), SLIP("1", "3", "4", "5"))

import xcl2_dm, xcl2_valr, xcl2_gk  # noqa: E402,F401
