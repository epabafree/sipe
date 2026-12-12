# -*- coding: utf-8 -*-
# Cope Launcher XAT Mock 3: Data Interpretation & Quantitative Ability (Q62–101).
# Analytical Reasoning & Decision Making (Q1–30) and Verbal & Logical Ability (Q31–61): xcl3_dm.py, xcl3_valr.py.
from fmt import steps, final, table, p
from xatlib import Xat
import xcl3_figs as F

SCHEME = {"right": 1, "wrong": -0.25, "noNeg": [], "freeSkips": None, "name": "XAT-style (2013 pattern)", "exam": "XAT pacing (2013 pattern)",
          "rule": "<b>+1</b> for a correct answer and <b>−0.25</b> for a wrong one; an unanswered question scores 0",
          "mins": {"DM": 40, "VALR": 40, "XQA": 40}}
X = Xat(3103, "xcl3.json", key="XCL03", scheme=SCHEME)
SLIP = lambda *o: [(x, "Does not fit the conditions.") for x in o]
def fin(a, v=""): return final(f"Option {'ABCDE'.index(a) + 1}" + (f": {v}" if v else ""))
DS = ["Statement I alone is sufficient to answer the question.", "Statement II alone is sufficient to answer the question.",
      "Statements I and II together are sufficient, but neither alone is sufficient.", "Either statement I or statement II alone is sufficient.",
      "Both statements together are insufficient to answer the question."]

X.q(62, "D", ["Algebra::Graphs"], "Medium", "The region: x ≥ ½, 0 ≤ y ≤ 4, x + y ≤ 6.",
 steps(("Left edge", p("x > ½ gives y = 2x² > ½.")), ("Top", p("y < 4 at x < √2, and there x + y < √2 + 4 < 6, so the slanted side never binds.")), ("Range", p("½ < y < 4 (strictly inside)."))) + fin("D"),
 [("1", "9/2 is above the top edge."), ("2", "Stops too early."), ("3", "Includes boundary points, not ‘inside’."), ("5", "D fits.")],
 q="What is the range of the y-coordinates of points on the curve y = 2x² which lie inside the region bounded by the lines 2x − 1 = 0, y − 4 = 0, x + y = 6 and the x-axis?",
 opts=["½ < y < 9/2", "½ ≤ y ≤ 3/2", "½ ≤ y ≤ 4", "½ < y < 4", "None of the above"])
X.group("63-65", "Points on a curve in harmonic progression",
 context="Let Z₁, Z₂, …, Zₙ be n points on the curve y = p/x + q. The coordinates of Zᵢ are (xᵢ, yᵢ), i = 1, 2, 3, …, n, such that x₁, x₂, …, xₙ are in harmonic progression. The coordinates of Z₁ and Z₆₉ are (1/3, −3) and (1/71, 31) respectively.",
 directions="Answer questions 63 to 65 based on the following information.",
 setsol=steps(("AP", p("1/xᵢ are in AP: 3 and 71 sixty-eight steps apart, so 1/xᵢ = i + 2.")), ("Curve", p("y = p(i + 2) + q: 3p + q = −3 and 71p + q = 31 give p = ½, q = −9/2."))),
 concept=p("Harmonic progression means the reciprocals are in arithmetic progression; here y is linear in 1/x."))
X.q(63, "C", ["Algebra::Progressions"], "Medium", "y = 1/(2x) − 9/2.", steps(("Root", p("1/(2x) = 9/2 gives x = 1/9."))) + fin("C", "1/9"), SLIP("1", "2", "4", "5"),
 opts=["−1/9", "9", "1/9", "Both (A) and (B)", "None of the above"])
X.q(64, "D", ["Algebra::Progressions"], "Easy", "y ≥ 0 needs 1/(2x) ≥ 9/2.", steps(("Range", p("0 < x ≤ 1/9: no positive integer."))) + fin("D", "0"), SLIP("1", "2", "3", "5"))
X.q(65, "E", ["Algebra::Progressions"], "Medium", "yᵢ = (i + 2)/2 − 9/2.",
 steps(("Sum", p("½(3 + 4 + … + 16) − 14 × 9/2 = ½ × 133 − 63 = 3.5: not listed."))) + fin("E"), SLIP("1", "2", "3", "4"),
 q=r"What is the value of \(\displaystyle\sum_{i=1}^{14} y_i\)?", opts=["0", "3", "5/2", "4", "None of the above"])
X.q(66, "D", ["Algebra::Functions"], "Medium", "f(x + 1) = f(x) − f(x − 1) repeats every 6.",
 steps(("Values", p("With f(0) = a, f(1) = b: f(2) = b − a, f(3) = −a, f(4) = −b, f(5) = a − b. f(−2) = f(4) = −b, so f(−2) + f(0) = 0 gives b = a.")),
       ("Sign", p("f is a, a, 0, −a, −a, 0: positive at x ≡ 0 or 1 (mod 6).")), ("Count", p("100 to 114: 102, 103, 108, 109, 114 → 5."))) + fin("D", "5"), SLIP("1", "2", "3", "5"),
 q="A function f, defined on the real numbers, satisfies f(x − 1) + f(x + 1) = f(x) and f(−2) + f(0) = 0, where f(0) > 0. How many integer values of x in [100, 115) have f(x) > 0?")
X.q(67, "B", ["Geometry::Triangles"], "Medium", "QS = 2, PT = 2, TR = 4.",
 steps(("PS", p("Triangle PQS: PS² = 36 + 4 − 2·6·2·½ = 28, PS = 2√7.")), ("Similar", p("TX ∥ PS in triangle RPS: TX = PS × RT/RP = 2√7 × 4/6 = 4√7/3 cm."))) + fin("B"),
 SLIP("1", "3", "4", "5"), q="In triangle PQR each side is 6 cm. S and T are points on QR and PR such that QS : SR = PT : TR = 1 : 2. P and S are joined, and a line parallel to PS through T meets QR at X. What is the length of TX?",
 opts=["(2/3)√7 cm", "(4/3)√7 cm", "(6/5)√11 cm", "(3/5)√11 cm", "None of the above"])
X.q(68, "D", ["Algebra::Progressions"], "Medium", "Each diagonal is √5 times the breadth.",
 steps(("Breadths", p(r"\(1, \sqrt5, 5, \dots\): breadth of Rₙ = \(5^{(n-1)/2}\), length twice that.")), ("Match", p(r"\(10^{(n-1)/2} \times 2^{(3-n)/2} = 2 \times 5^{(n-1)/2}\)."))) + fin("D"),
 SLIP("1", "2", "3", "5"), q="R₁, R₂, …, Rₙ are rectangles with length : breadth = 2 : 1. For n ≥ 1 the diagonal of Rₙ is the breadth of Rₙ₊₁. If the breadth of R₁ is 1 cm, what is the length of Rₙ (in cm)?",
 opts=[r"\(5^{(n-1)/2}\)", r"\(2 \times 5^{n-1}\)", r"\(10^{(n-1)/2}\)", r"\(10^{(n-1)/2} \times 2^{(3-n)/2}\)", "None of the above"])
X.q(69, "B", ["Geometry::Triangles"], "Easy", "Area = ½ · AB · AC · sin A.",
 steps(("II", p("The new area is 1.2 × 1.3 = 1.56 times: a 56% increase.")), ("I", p("Gives the old area only."))) + fin("B"),
 [("1", "No new lengths."), ("3", "II alone works."), ("4", "I fails."), ("5", "II suffices.")],
 q="In triangle ABC, AB is extended to AB′ and AC to AC′. What is the percentage increase in the area of the triangle?\n\nI. The area of ABC is 6 sq. units and ∠BAC = 60°.\n\nII. AB is increased by 20% and AC is increased to 130%.", opts=DS)
X.q(70, "D", ["Algebra::Sequences"], "Hard", "x_{n+1} = x_n⁴ + 7.",
 steps(("I", p("x₀ = 2 fixes every term, so the LCM is fixed.")), ("II", p("x₁ = 23 also fixes every later term."))) + fin("D"),
 [("1", "II also works."), ("2", "I also works."), ("3", "Each alone works."), ("5", "Each alone works.")],
 q=r"A sequence of natural numbers satisfies \(x_n^2 = \sqrt{x_{n+1} - 7}\), where n is a whole number. What is the LCM of x₃₇, x₁₅₆ and x₂₀₁?" + "\n\nI. x₀ = 2\n\nII. x₁ = 23", opts=DS)
X.q(71, "B", ["Arithmetic::Clocks"], "Easy", "From 12 min slow to 16 min fast: 28 minutes gained in 63 hours.",
 steps(("Correct", p("It gains 12 minutes after 63 × 12/28 = 27 hours: 9 am Friday."))) + fin("B"), SLIP("1", "3", "4", "5"))
X.q(72, "A", ["Arithmetic::Mixtures"], "Easy", "X = (20 + 2c)/3 for a milk share c strictly between 0 and 100.",
 steps(("Range", p("6.67 < X < 73.33."))) + fin("A"), SLIP("2", "3", "4", "5"))
X.q(73, "B", ["Geometry::Quadrilaterals"], "Medium", "Parallelogram law: d₁² + d₂² = 2(a² + b²).",
 steps(("Sides", p("a² + b² = 65 and ab = 28: sides 7 and 4.")), ("Angle", p("93 = 65 + 56 cos θ, cos θ = ½, sin θ = √3/2.")), ("Area", p("28 × √3/2 = 14√3."))) + fin("B", "14√3"),
 SLIP("1", "3", "4", "5"), q="ABCD is a parallelogram with diagonals √37 and √93 units, and the product of two adjacent sides is 28 square units. What is the area of the parallelogram?",
 opts=["15", "14√3", "16√2", "15√7", "None of the above"])
X.q(74, "A", ["Number_System::HCF_and_LCM"], "Medium", "Equal loads per train: a common divisor of 517, 799 and 1128.",
 steps(("HCF", p("517 = 11 × 47, 799 = 17 × 47, 1128 = 24 × 47: at most 47 per train, 52 trains.")), ("Revenue", p("517 × 14 + 799 × 12 + 1128 × 8 = 25,850; ÷ 52 ≈ 497.1."))) + fin("A", "Rs. 497.1"),
 SLIP("2", "3", "4", "5"))
X.q(75, "C", ["Modern_Maths::Permutations_and_Combinations"], "Medium", "An odd product needs four odd digits: 5⁴ = 625 strings.",
 steps(("Exclude", p("Product 1 (1111) has one factor; a prime product (three 1s and one 3, 5 or 7: 12 strings) has two.")), ("Count", p("625 − 13 = 612."))) + fin("C", "612"),
 SLIP("1", "2", "4", "5"))
X.q(76, "A", ["Geometry::Circles"], "Hard", "Shortest routes along circles and radii (radii 12, 6, 3).",
 steps(("II: A D E F", p("A→B→quarter of middle circle to D: 6 + 3π; D→E: 45° of middle, 1.5π; E→F: 6. Total 12 + 4.5π ≈ 26.1.")),
       ("I: A B C D E F", p("6 + (3 + 1.5π) + 3 + 1.5π + 6 = 18 + 3π ≈ 27.4.")),
       ("III: A B O H C G F", p("6 + (3 + 1.5π) + 1.5π + 1.5π + 9 + 3π = 18 + 7.5π ≈ 41.6.")), ("Order", p("II, I, III."))) + fin("A"),
 SLIP("2", "3", "4", "5"), q=F.PATHS + "\n\nThe figure shows three concentric circular paths with radii 12 cm, 6 cm and 3 cm. Which option correctly lists the lengths of three alternative paths in ascending order? (The distance between any two points is the shortest possible along the given paths.)\n\nI. ABCDEF\n\nII. ADEF\n\nIII. ABOHCGF")
X.q(77, "A", ["Arithmetic::Time_Speed_and_Distance"], "Medium", "Same time for 20 and 24 km: speeds 5x and 6x.",
 steps(("Swap", p("Raman needs 24/(5x) and Sohan 20/(6x); the gap is 8 minutes: (4.8 − 3.33)/x = 2/15, so x = 11.")), ("Sohan", p("6x = 66 km/h."))) + fin("A", "66 km/h"),
 SLIP("2", "3", "4", "5"))
X.q(78, "C", ["Geometry::Coordinate_Geometry"], "Medium", "Put P₁ at 0, P₂ at 10, P₃ at 24.",
 steps(("Lines", p("Top of P₁ to foot of P₃: y = 4 − x/6. Foot of P₁ to top of P₃: y = x/2.")), ("X", p("(6, 3).")), ("Distance", p("To (10, 0): √(16 + 9) = 5 m."))) + fin("C", "5"),
 SLIP("1", "2", "4", "5"), opts=["3", "24/11", "5", "4", "25/9"])
X.q(79, "B", ["Algebra::Linear_Programming"], "Medium", "Machine hours: X 230, Y 170.",
 steps(("Corners", p("5x + 4y ≤ 230, 3x + 4y ≤ 170. Corners: (46, 0) gives 322; (30, 20) gives 290; (0, 42) gives 168.")), ("Max", p("All A: Rs 322."))) + fin("B", "322"),
 SLIP("1", "3", "4", "5"))
X.q(80, "E", ["Arithmetic::Percentages"], "Medium", "Take 100 students: 60 men, 40 women, 60 engineers.",
 steps(("Bounds", p("At most 36 male engineers, so at least 24 female engineers and at most 16 female non-engineers; at least 24 male non-engineers.")), ("Max", p("16/24 = 66.67%."))) + fin("E", "66.67"),
 SLIP("1", "2", "3", "4"))
X.q(81, "A", ["Number_System::Factors"], "Hard", "The first factor is 1; check the first four factors of each N < 2000.",
 steps(("Count", p("Listing N with factors 1, 1 + d, 1 + 2d, 1 + 3d (and a prime factor under 10) gives 177 numbers below 2000."))) + fin("A", "177"), SLIP("2", "3", "4", "5"))
X.q(82, "E", ["Modern_Maths::Probability"], "Medium", "Let the normal-speed accident chance be p.",
 steps(("Bayes", p("P(normal | accident) = 0.8p / (0.8p + 0.2 × 1.2p) = 10/13 for every p.")), ("Verdict", p("The given 10/13 carries no information about p."))) + fin("E"),
 SLIP("1", "2", "3", "4"), opts=["1/3", "2/5", "1/2", "3/5", "Cannot be determined"])
X.q(83, "E", ["Algebra::Equations"], "Easy", "Complete the squares.",
 steps(("Rewrite", p("a² + 4ab + 5b² − 6b + 9 = (a + 2b)² + (b − 3)² = 0.")), ("Solve", p("b = 3, a = −6: a + b = −3."))) + fin("E", "−3"), SLIP("1", "2", "3", "4"),
 q="If a and b are real numbers such that a² + 5b² + 4ab − 6b + 3 = −6, then the value of a + b is")

SALES = (table(["Month", "Total sale", "Avg per bike"], [["Jan", "4,67,88,000", "38,990"], ["Feb", "5,54,40,000", "39,600"], ["Mar", "7,03,80,000", "39,100"], ["Apr", "6,37,12,000", "39,820"]])
         + table(["Month", "Avg Lupsar", "Avg Biscover"], [["Jan", "55,760", "43,470"], ["Feb", "56,550", "44,100"], ["Mar", "55,900", "43,800"], ["Apr", "57,200", "44,350"]]))
SHARE = table(["Month", "Lupsar", "Biscover", "Others"], [["Jan", "25%", "25%", "50%"], ["Feb", "20%", "30%", "50%"], ["Mar", "35%", "25%", "40%"], ["Apr", "25%", "35%", "40%"]])
X.group("84-86", "Motorcycle sales",
 context=("The table gives a company’s total sales (Rs), the average price per motorcycle, and the average prices of its Lupsar and Biscover models (Rs), January to April 2010.\n\n" + SALES +
          "\n\nThe four monthly pie charts give each type’s share of the number of motorcycles sold:\n\n" + SHARE),
 directions="Answer questions 84 to 86 based on the following data.",
 setsol=steps(("Units", p("Total sale ÷ average price: 1,200, 1,400, 1,800, 1,600.")),
              ("Revenue (Rs lakh)", table(["", "Lupsar", "Biscover", "Other avg"], [["Jan", "167.3", "130.4", "28,365"], ["Feb", "158.3", "185.2", "30,120"], ["Mar", "352.2", "197.1", "21,463"], ["Apr", "228.8", "248.4", "24,994"]]))),
 concept=p("Recover unit counts from sales ÷ average price before applying the pie shares."))
X.q(84, "D", ["DI::Data_Tables"], "Medium", "Lupsar revenue = 25% of units × Lupsar price.",
 steps(("Jan", p("300 × 55,760 = 1,67,28,000.")), ("Apr", p("400 × 57,200 = 2,28,80,000.")), ("Change", p("+36.78%."))) + fin("D"), SLIP("1", "2", "3", "5"))
X.q(85, "B", ["DI::Data_Tables"], "Medium", "Others’ revenue ÷ others’ units.", steps(("Highest", p("February: Rs 30,120."))) + fin("B", "February"), SLIP("1", "3", "4", "5"))
X.q(86, "B", ["DI::Data_Tables"], "Medium", "Biscover’s share of sales value.",
 steps(("Shares", p("Feb: 1,85,22,000 / 5,54,40,000 = 33.41%. Mar: 1,97,10,000 / 7,03,80,000 = 28.00%.")), ("Change", p("(33.41 − 28.00)/33.41 ≈ 16.2% decrease."))) + fin("B"),
 SLIP("1", "3", "4", "5"))

X.group("87-88", "Three kinds of connections",
 context="Caretel Telecom sells three types of connections: CDMA, GSM and Edge. CDMA contributes 50% of sales, and GSM’s profit percentage is 30%. GSM’s sales contribution is 40% less than CDMA’s, and CDMA’s profit percentage is 33⅓% more than GSM’s.",
 directions="Answer questions 87 and 88 based on the following information.",
 setsol=steps(("Derive", p("Sales: CDMA 50, GSM 30, Edge 20. Profit: CDMA 40%, GSM 30%. Costs: CDMA 50/1.4 ≈ 35.71, GSM 30/1.3 ≈ 23.08."))),
 concept=p("Cost = sales ÷ (1 + profit %)."))
X.q(87, "B", ["Arithmetic::Profit_and_Loss"], "Medium", "Edge is 26.5% of total cost.",
 steps(("Total cost", p("CDMA + GSM = 58.79 = 73.5% of cost, so cost ≈ 80.0.")), ("Profit", p("(100 − 80)/80 = 25%."))) + fin("B", "25%"), SLIP("1", "3", "4", "5"))
X.q(88, "B", ["Arithmetic::Profit_and_Loss"], "Easy", "50/1.4 : 30/1.3.", steps(("Ratio", p("50 × 1.3 : 30 × 1.4 = 65 : 42."))) + fin("B", "65 : 42"), SLIP("1", "3", "4", "5"))
X.q(89, "C", ["Arithmetic::Miscellaneous"], "Medium", "Room left: 3,00,000 − 2,40,000 = 60,000 cm³; each brick 600 cm³.",
 steps(("Cycles", p("Each 11-second cycle adds 6,000 then leaks 1,000: +5,000. After 10 cycles (110 s): 50,000.")),
       ("Finish", p("By 120 s: 56,000; leak at 121 s: 55,000; then 9 more bricks reach 60,400 at 130 s."))) + fin("C", "130 seconds"), SLIP("1", "2", "4", "5"))
X.q(90, "B", ["Modern_Maths::Permutations_and_Combinations"], "Hard", "360 six-digit numbers, 2,160 digits in all.",
 steps(("Position", p("1730th from the right = 431st from the left = 5th digit of the 72nd number.")), ("72nd number", p("Numbers starting 11 take places 1–24, 12 places 25–48; 13 starts at 49: 131… takes 49–54, 132… 55–60, 134… 61–66, 135… 67–72. The 72nd is the last of 135…: 135421.")),
       ("Digit", p("Its 5th digit is 2."))) + fin("B", "2"),
 SLIP("1", "3", "4", "5"))

FEES = table(["", "With Gyanidas", "Without"], [["A", "8000", "5000"], ["B", "6000", "4000"], ["C", "2000", "1000"]])
X.group("91-93", "Hiring a star instructor",
 context=X.G["91-93"]["text"].split("With Gyanidas Without Gyanidas")[0].strip() + "\n\n" + FEES,
 directions="Answer questions 91 to 93 based on the following information.",
 setsol=steps(("Per student", p("A student who stays pays 50,000 against a cost of 30,000: +20,000. A dropout pays 10,000 against 10,000: nothing.")),
              ("Stayers", p("With Gyanidas: 6,400 + 4,200 + 1,000 = 11,600 → Rs 23.2 Cr. Without: 4,000 + 2,800 + 500 = 7,300 → Rs 14.6 Cr."))),
 concept=p("Dropouts break even, so only students who stay drive profit."))
X.q(91, "C", ["Arithmetic::Profit_and_Loss"], "Easy", "23.2 Cr before his fee.", steps(("Fee", p("23.2 − 15 = Rs 8.2 Cr."))) + fin("C"), SLIP("1", "2", "4", "5"))
X.q(92, "A", ["Arithmetic::Profit_and_Loss"], "Medium", "Room for discounts: 23.2 − 5.2 − 6.4 = 11.6 Cr.",
 steps(("Per payer", p("Spread over the 11,600 full-fee payers: Rs 10,000 each."))) + fin("A", "Rs. 10,000"), SLIP("2", "3", "4", "5"))
X.q(93, "C", ["Arithmetic::Profit_and_Loss"], "Easy", "Compare 23.2 − 1.3 with 14.6.", steps(("Gain", p("21.9 − 14.6 = Rs 7.3 Cr."))) + fin("C"), SLIP("1", "2", "4", "5"))
X.q(94, "D", ["Modern_Maths::Probability"], "Medium", "P(exactly 2) = C(n, 2)(0.2)²(0.8)ⁿ⁻².",
 steps(("Try", p("n = 4: 0.154; n = 5: 10 × 0.04 × 0.512 = 0.205 ≥ 0.2."))) + fin("D", "5"), SLIP("1", "2", "3", "5"))

COST = lambda rows: table(["Year", "Total", "Var%", "VC/u", "SP"], rows)
X.group("95-97", "Costs of two products",
 context=("Cost and selling price data for products A and B of Saral Industries. Total = total cost (Rs); Var% = variable cost as a % of total cost; VC/u = variable cost per unit (Rs); SP = selling price per unit (Rs).\n\n<b>Product A</b>"
          + COST([["2006", "24000", "15", "4.5", "39"], ["2007", "22000", "17", "4.4", "41"], ["2008", "23000", "18", "4.6", "43"], ["2009", "25500", "15", "4.5", "42"]])
          + "<b>Product B</b>" + COST([["2006", "43800", "15", "7.3", "56"], ["2007", "45600", "15", "7.2", "57"], ["2008", "47500", "16", "7.6", "59"], ["2009", "37500", "18", "7.5", "58"]])
          + "\n\nTotal cost = fixed cost + variable cost. Profit = total sale − total cost. Profit rate = profit ÷ number of units."),
 directions="Answer questions 95 to 97 based on the following information.",
 setsol=steps(("Units", p("Variable cost ÷ variable cost per unit. A: 800, 850, 900, 850. B: 900, 950, 1,000, 900.")),
              ("Profit per unit", p("A 2006: 39 − 24,000/800 = 9. B: 7.33, 9, 11.5, 16.33."))),
 concept=p("Units sold = total variable cost ÷ variable cost per unit."))
X.q(95, "B", ["DI::Data_Tables"], "Medium", "Fixed = total × (1 − var %).",
 steps(("Sums", p("2006: 20,400 + 37,230 = 57,630; 2007: 57,020; 2008: 18,860 + 39,900 = 58,760; 2009: 52,425."))) + fin("B", "2008"), SLIP("1", "3", "4", "5"))
X.q(96, "E", ["DI::Data_Tables"], "Easy", "Units of A each year.", steps(("Average", p("(800 + 850 + 900 + 850)/4 = 850."))) + fin("E", "850"), SLIP("1", "2", "3", "4"))
X.q(97, "C", ["DI::Data_Tables"], "Medium", "A 2006 earns Rs 9 per unit.", steps(("Compare", p("B earns 7.33, 9, 11.5, 16.33: more than 9 only in 2008 and 2009."))) + fin("C"),
 [("1", "7.33 < 9."), ("2", "2007 equals 9."), ("4", "2008 also."), ("5", "2007 equals 9.")])

X.group("98-101", "Five bonds",
 context=("Guru Ji wants to buy one or more of the bonds A, B, C, D and E with his savings of Rs 2 lakh, paying the market price (M<sub>P</sub>). Each year he receives a fixed dividend, a percentage of M<sub>P</sub>: the rates on the five bonds are 20%, 15%, 20%, 10% and 5% in no particular order. "
          "Each bond must be sold at the end of its maturity period: 2, 3, 4, 4 and 5 years for A, B, C, D and E. Each bond also has a market quoted price M<sub>Q</sub> (Rs 50,000, 1,00,000, 1,50,000, 2,50,000 and 3,00,000 for A to E) and a tentative price"
          r" \[P_Q = M_P(1 + r)^n + \sum_{t=1}^{n} \frac{D}{(1 + r)^t},\] where n is the maturity period, D the yearly dividend in rupees and r = 0.2."
          "\n\nM<sub>P</sub> of D, E, C, B, A are in AP. M<sub>P</sub> of C is three times the difference between M<sub>P</sub> of B and A. M<sub>P</sub> of D exceeds that of A by Rs 1,00,000. The dividend rate is lowest on E, while the rupee dividend is highest on C. The yearly dividends from A and B add up to that from D."),
 directions="Answer questions 98 to 101 based on the following information.",
 setsol=steps(("Prices", p("With step k: D − A = 4k = 1,00,000 and C = A + 2k = 3k, so A 25,000, B 50,000, C 75,000, E 1,00,000, D 1,25,000.")),
              ("Rates", p("E 5%. A + B = D in rupees forces D 10%, A 20%, B 15%, leaving C 20% (Rs 15,000, the highest).")),
              ("Values", table(["Bond", "Div.", "P_Q", "P_Q/M_Q"], [["A", "5,000", "43,639", "87.3%"], ["B", "7,500", "1,02,199", "102.2%"], ["C", "15,000", "1,94,351", "129.6%"], ["D", "12,500", "2,91,559", "116.6%"], ["E", "5,000", "2,63,785", "87.9%"]]))),
 concept=p("Fix the prices from the AP clues first; the dividend clues then pin the rates."))
X.q(98, "C", ["DI::Data_Tables"], "Medium", "Compare P_Q/M_Q.", steps(("Max", p("C: 129.6%."))) + fin("C"), SLIP("1", "2", "4", "5"),
 q="P<sub>Q</sub> as a percentage of M<sub>Q</sub> is maximum for")
X.q(99, "A", ["DI::Data_Tables"], "Medium", "(P_Q − M_P)/M_P.", steps(("Returns", p("A 74.6%, B 104.4%, C 159.1%, D 133.2%, E 163.8%: A is lowest."))) + fin("A"), SLIP("2", "3", "4", "5"),
 q=r"The average return on a bond is defined as \(\dfrac{P_Q - M_P}{M_P} \times 100\). Which bond will give Guru Ji the lowest average return?")
X.q(100, "B", ["DI::Data_Tables"], "Easy", "B pays 15% of 50,000 a year.", steps(("Three years", p("3 × 7,500 = 22,500."))) + fin("B", "22500"), SLIP("1", "3", "4", "5"))
X.q(101, "E", ["DI::Data_Tables"], "Medium", "Buy as many of one bond as Rs 2 lakh allows and sell at M_Q.",
 steps(("Amounts", p("A: 8 × 50,000; B: 4 × 1,00,000; C: 2 × 1,50,000; D: 1 × 2,50,000; E: 2 × 3,00,000 = 6,00,000 (dividends don’t change the order).")), ("Best", p("E."))) + fin("E"),
 SLIP("1", "2", "3", "4"), q="Guru Ji buys only one type of bond and sells it at its M<sub>Q</sub>. Which bond would give him the maximum amount if he sells it at the end of its maturity period?")

import xcl3_dm, xcl3_valr  # noqa: E402,F401
