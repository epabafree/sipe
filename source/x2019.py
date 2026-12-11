# -*- coding: utf-8 -*-
# XAT 2019: Quantitative Ability & DI (Q48–74). VALR, Decision Making and GK: x2019_valr.py, x2019_dm.py, x2019_gk.py.
from fmt import steps, final, trap, table, p
from xatlib import Xat
import x2019_figs as F

X = Xat(2019)
SLIP = lambda *o: [(x, "Does not satisfy the conditions.") for x in o]
DS = ["Each statement alone is sufficient to answer the question.",
      "Both statements taken together are sufficient to answer the question, but neither statement alone is sufficient.",
      "Statement 2 alone is sufficient, but statement 1 alone is not sufficient to answer the question.",
      "Statements 1 and 2 together are not sufficient, and additional data is needed to answer the question.",
      "Statement 1 alone is sufficient, but statement 2 alone is not sufficient to answer the question."]

X.q(48, "A", ["Arithmetic::Percentages"], "Medium", "Compare the two-year growth factors; let u = 100 + p.",
 steps(("Factors", p("A: u(u + 1). B: (u + 2)(u − 1) = u² + u − 2. C: u² + u − 6. D: u² + u − 12. E: (u + 5)(u − 4) = u² + u − 20.")),
       ("Least", p("E’s factor is smallest, so E got the least total hike (and started with the highest salary)."))) + final("Option 1: E"),
 [("2", "Second least."), ("3", "Middle."), ("4", "A got the most."), ("5", "Second most.")])
X.q(49, "A", ["Arithmetic::Averages"], "Easy", "Mean of 9 salaries vs the 5th salary.",
 steps(("Mean", p("(75,000 + 1,20,000 + 66,000)/9 = 29,000.")), ("Median", p("5th of 9 = 15,000.")), ("Difference", p("14,000."))) + final("Option 1: 14000"),
 SLIP("2", "3", "4", "5"))
X.q(50, "E", ["Arithmetic::Ratio_and_Proportion"], "Easy", "ab is constant.",
 steps(("Change", p("a doubles, so b halves: a 50% decrease."))) + final("Option 5: 50%"),
 [("1", "Impossible for a positive b."), ("2", "b would be 0."), ("3", "Impossible."), ("4", "Slip.")])
X.q(51, "E", ["Number_System::Indices"], "Medium", "Write everything in primes.",
 steps(("Primes", r"\[7^a \cdot 35^{b+1} \cdot 20^{c+2}\]\[= 7^{a+b+1} \cdot 5^{b+c+3} \cdot 2^{2c+4}\]"),
       ("Cube", p("Each exponent must be a multiple of 3: c ≡ 1, then b ≡ 2, then a ≡ 0 (mod 3).")),
       ("Check", p("a = 3, b = 2, c = 1 works."))) + final("Option 5"), SLIP("1", "2", "3", "4"),
 q=r"If \(\sqrt[3]{7^a \times 35^{b+1} \times 20^{c+2}}\) is a whole number, then which one of the statements below is consistent with it?")
X.q(52, "C", ["Geometry::Mensuration"], "Easy", "Compare volumes.",
 steps(("Cone", p(r"\(\tfrac13 \cdot \tfrac{A}{5} \cdot \tfrac{H}{2} = \tfrac{AH}{30}\).")), ("Count", p("30 cones."))) + final("Option 3: 30"), SLIP("1", "2", "4", "5"))
X.Q[53]["override"] = "B"
X.q(53, "B", ["Algebra::Quadratic_Equations"], "Hard", "Read the root as 5 + 2√7 and equate rational and irrational parts.",
 steps(("Substitute", p(r"\((5 + 2\sqrt7)^2 = 53 + 20\sqrt7\), so") + r"\[53 + 20\sqrt7 - a(5 + 2\sqrt7)\]\[+\, b + 2\sqrt7 = 0\]"),
       ("Compare", p(r"√7 terms: 22 − 2a = 0, so a = 11. Rational: 53 − 55 + b = 0, so b = 2.")),
       ("Note", p("As printed (with ‘5x’) the question is flawed, and it was scored for all candidates in the exam."))) + final("Option 2: 2"),
 [("1", "Doesn’t fit either reading."), ("3", "Slip."), ("4", "Slip."), ("5", "Slip.")],
 q=r"Given that a and b are integers and that \(5x + 2\sqrt7\) is a root of the polynomial \(x^2 - ax + b + 2\sqrt7\) in x, what is the value of b?")
X.q(54, "D", ["Arithmetic::Profit_and_Loss"], "Medium", "Markup x%, discount (2/3)x%.",
 steps(("Equation", p(r"With y = x/100: \((1 + y)(1 - \tfrac{2y}{3}) = 1.04\), i.e. \(2y^2 - y + 0.12 = 0\): y = 0.3 or 0.2.")),
       ("Range", p("25 < x < 50 gives x = 30, so 50% of x = 15."))) + final("Option 4: 15"), SLIP("1", "2", "3", "5"),
 q=X.text(54).replace("A discount of x%", "A discount of (2/3)x%"))
X.q(55, "B", ["Arithmetic::Simple_and_Compound_Interest"], "Hard", "Finance ₹14,400 over five months.",
 steps(("Balance", p("19,200 − 4,800 = 14,400.")),
       ("Equate at month 5", p(r"At 1% a month: \(14400(1.01)^5 = I[(1.01)^4 + \dots + 1]\), giving I ≈ ₹2,967; the closest option is ₹2,965."))) + final("Option 2: Rs.2965"),
 [("1", "Ignores interest."), ("3", "Slip."), ("4", "Too high."), ("5", "Too high.")])
X.q(56, "D", ["Arithmetic::Progressions"], "Medium", "Triangular numbers up to 150.",
 steps(("Start", p("Only 136 (16 rows) can drop to 126 by removing whole top rows: 1 + 2 + 3 + 4 = 10.")), ("Rows", p("Rows 5 to 16 remain: 12."))) + final("Option 4: 12"),
 SLIP("1", "2", "3", "5"))
X.q(57, "C", ["Geometry::Coordinate_Geometry"], "Medium", "Find Q, then P in terms of a.",
 steps(("Q", p("3x + 4y = 2018 and 5x + 3y = 1 give Q = (−550, 917).")),
       ("P", p("3x + 4y = 2a and 7x + 2y = 2018 give P in terms of a; setting the slope of PQ to 2 gives a = 3026."))) + final("Option 3: 3026"), SLIP("1", "2", "4", "5"))
X.q(58, "B", ["Geometry::Circles"], "Medium", "The tangent point is where L1 meets L2.",
 steps(("Touch point", p("L1 ∩ L2 = (4, 7).")), ("Centre", p(r"On L1 at distance √20: b = 2a − 1, (a − 4)² + (2a − 8)² = 20, so a = 6 or 2.")),
       ("a + b", p("17 or 5. 17 is listed."))) + final("Option 2: 17"), SLIP("1", "3", "4", "5"),
 q=r"Let C be a circle of radius \(\sqrt{20}\) cm. Let L1, L2 be the lines 2x − y − 1 = 0 and x + 2y − 18 = 0. L1 passes through the centre of C, and L2 is tangent to C at the point of intersection of L1 and L2. If (a, b) is the centre of C, which of the following is a possible value of a + b?")
X.q(59, "C", ["Algebra::Logarithms"], "Medium", r"\(97 - 56\sqrt3 = (7 - 4\sqrt3)^2\).",
 steps(("Numerator", p(r"\(2\log(7 - 4\sqrt3)\).")), ("Denominator", p(r"\(\tfrac12\log(7 + 4\sqrt3) = -\tfrac12\log(7 - 4\sqrt3)\), since the two are reciprocals.")),
       ("Ratio", p("2 ÷ (−½) = −4."))) + final("Option 3: −4"), SLIP("1", "2", "4", "5"),
 q=r"\(\dfrac{\log(97 - 56\sqrt3)}{\log\sqrt{7 + 4\sqrt3}}\) equals which of the following?")
X.q(60, "D", ["Geometry::Quadrilaterals"], "Medium", "Drop the height h from C and D to AB.",
 steps(("Sines", p("sin∠BAC = h/AC and sin∠BAD = h/AD.")), ("Ratio", p("(h/AC)/(h/AD) = AD/AC."))) + final(r"Option 4: \(\tfrac{AD}{AC}\)"),
 SLIP("1", "2", "3", "5"),
 q=r"In the trapezium ABCD the sides AB and CD are parallel. The value of \(\dfrac{\sin\angle BAC}{\sin\angle BAD}\) is" "\n\n" + F.TRAP,
 opts=[r"\(\tfrac{AD}{BC}\)", r"\(\tfrac{AB}{CD}\)", r"\(\tfrac{AC}{CD}\)", r"\(\tfrac{AD}{AC}\)", r"\(\tfrac{AC}{AD}\)"])
X.q(61, "A", ["Geometry::Mensuration"], "Hard", "Use the diagonal HF of the big square.",
 steps(("Set up", p("Let ABCD have side s and centre O, which is also the centre of EFGH.")),
       ("Half-diagonal", p(r"The midpoint of AB is s/2 from O, and E lies beyond it on the same line at the triangle’s height \(\tfrac{\sqrt3}{2}s\). So \(OE = \tfrac{(1 + \sqrt3)s}{2}\).")),
       ("Area", p("Area of EFGH:") + r"\[2 \cdot OE^2 = \tfrac{(1 + \sqrt3)^2}{2}s^2 = (2 + \sqrt3)s^2\]")) + final(r"Option 1: \(\sqrt3 + 2\)"),
 SLIP("2", "3", "4", "5"),
 q=X.text(61).replace("[[IMG:p029_6]]", F.SQUARES),
 opts=[r"\(\sqrt3 + 2\)", r"\(\sqrt2 + \sqrt3\)", r"\(1 + \sqrt3\)", r"\(\sqrt2 + 2\)", r"\(3 + \sqrt2\)"])
X.q(62, "C", ["Geometry::Circles"], "Medium", "Six on the rim, one at the centre.",
 steps(("Rim", p("Points 60° apart on the boundary are exactly 1 m apart: 6 points.")), ("Centre", p("The centre is 1 m from each: 7 in all. No more fit."))) + final("Option 3: 7"),
 SLIP("1", "2", "4", "5"))
X.q(63, "B", ["Geometry::Triangles"], "Medium", "Put O at the origin.",
 steps(("Points", p("A = (3, 0), B = (3, 1); P = (0, 2), Q = (1, 2).")),
       ("Sides", p("OB = √10, OQ = √5, QB = √(4 + 1) = √5.")),
       ("Angle", p("OQ² + QB² = OB², with OQ = QB: a right isosceles triangle, so ∠QOB = 45°."))) + final("Option 2: 45°"), SLIP("1", "3", "4", "5"),
 q=X.text(63).replace("[[IMG:p030_4]]", F.TRI), opts=[r"\(\tan^{-1}(2/3)\)", "45°", "30°", r"\(\tan^{-1}(3/2)\)", "60°"])
X.q(64, "C", ["Algebra::Inequalities"], "Medium", "48 factors; f < 0 needs an odd number of negative factors.",
 steps(("Pattern", p("x = −5 (one negative factor), −9 (three), …: every fourth integer from −5 to −97.")), ("Count", p("(97 − 5)/4 + 1 = 24."))) + final("Option 3: 24"),
 SLIP("1", "2", "4"))
X.q(65, "E", ["Geometry::Trigonometry"], "Medium", "Area = ½x² sin A with A = 180° − 2b.",
 steps(("sin A", p("sin 2b = 2 × 3/5 × 4/5 = 24/25.")), ("Area", p("M = 12x²/25 = 0.48x², between x²/4 and x²/2."))) + final("Option 5"), SLIP("1", "2", "3", "4"),
 opts=[r"\(M < \tfrac{x^2}{4}\)", r"\(\tfrac{3x^2}{4} \le M < x^2\)", r"\(M \ge x^2\)", r"\(\tfrac{x^2}{2} \le M < \tfrac{3x^2}{4}\)", r"\(\tfrac{x^2}{4} \le M < \tfrac{x^2}{2}\)"])
X.q(66, "C", ["Algebra::Algebraic_Identities"], "Medium", r"\(x^3 = 1\) for roots of \(x^2 + x + 1 = 0\).",
 steps(("Powers", p(r"\(x^{2018} = x^2\), \(x^{2019} = 1\).")), ("Sum", p(r"\(x^2 + 1 = -x\)."))) + final(r"Option 3: −x"), SLIP("1", "2", "4", "5"),
 q=r"If \(x^2 + x + 1 = 0\), then \(x^{2018} + x^{2019}\) equals which of the following:",
 opts=[r"\(x + 1\)", r"\(x\)", r"\(-x\)", "None of the others", r"\(x - 1\)"])
X.q(67, "B", ["Number_System::Factors"], "Medium", "mn < 100 and divisible by six consecutive integers.",
 steps(("1", p("Only 1–6 has an LCM under 100 (60), so mn = 60, but the pair is open.")), ("2 alone", p("Many pairs add to a square.")),
       ("Together", p("Pairs of 60: sums 61, 32, 23, 19, 17, 16; only 6 + 10 = 16 is a square."))) + final("Option 2"), [("1", "Neither alone works."), ("3", "2 alone fails."), ("4", "Together they work."), ("5", "1 alone fails.")],
 q="We have two unknown positive integers m and n, whose product is less than 100. Two additional statements are available:\n\n1. mn is divisible by six consecutive integers {j, j + 1, …, j + 5}.\n\n2. m + n is a perfect square.\n\nWhich of the two statements, alone or in combination, is sufficient to determine the numbers m and n?", opts=DS)
X.q(68, "B", ["Modern_Maths::Probability"], "Medium", "Worst case: draw every marble except the colour you need.",
 steps(("1", p("17 draws guarantee 3 green: red + blue + 2 = 16, so red + blue = 14, red = 6. Green unknown.")),
       ("2", p("19 draws guarantee 2 red: blue + green + 1 = 18, so green = 17 − 8 = 9. Sufficient."))) + final("Option 2"),
 [("1", "1 doesn’t give green."), ("3", "2 works alone."), ("4", "2 works alone."), ("5", "2 alone is enough.")],
 q="A bag contains red, blue and green marbles; 8 are blue. Two additional statements are available:\n\n1. To guarantee at least 3 green marbles when drawing at random, we need to draw 17 marbles.\n\n2. To guarantee at least 2 red marbles, we need to draw 19 marbles.\n\nWhich statement(s), alone or together, are sufficient to answer: how many green marbles are in the bag?",
 opts=["Statement 1 alone is sufficient, but statement 2 alone is not sufficient to answer the question.", "Statement 2 alone is sufficient, but statement 1 alone is not sufficient to answer the question.",
       "Statements 1 and 2 together are not sufficient, and additional data is needed to answer the question.", "Each statement alone is sufficient to answer the question.",
       "Both statements taken together are sufficient to answer the question, but neither statement alone is sufficient."])

X.group("69-71", "Students by major",
 context=X.G["69-71"]["text"].replace("polar pie-chart", "pie chart").replace("[[IMG:p034_4]]", F.PIE).replace("[[IMG:p034_5]]", F.BARS),
 directions="Answer the three questions that follow.",
 setsol=steps(("Total", p("Physics = 18 + 36 + 80 + 40 + 23 + 28 = 225 = 18%, so 1250 students."))),
 concept=p("Use the one category with absolute numbers to scale the whole pie."))
X.q(69, "B", ["DI::Graphs_and_Charts"], "Easy", "14% of 1250.", steps(("Chemistry", p("175."))) + final("Option 2: 175"), SLIP("1", "3", "4", "5"))
X.q(70, "D", ["DI::Graphs_and_Charts"], "Easy", "Delhi’s share of physics = 18/225 = 8%.",
 steps(("Engineering", p("8% of 250 = 20."))) + final("Option 4: 20"), SLIP("1", "2", "3", "5"))
X.q(71, "A", ["DI::Graphs_and_Charts"], "Medium", "Chennai has 150 students; 40 are physics majors.",
 steps(("Max", p("At most 110 economics majors (of 150) from Chennai: 110/150 ≈ 73%."))) + final("Option 1: 73%"), SLIP("2", "3", "4", "5"))

TT = (table(["City", "Arrive", "Depart"], [["Zut", "—", "6:00 AM"], ["Yag", "7:45 AM", "7:50 AM"], ["Vaq", "2:45 PM", "2:50 PM"], ["Sab", "7:40 PM", "7:45 PM"], ["Raz", "10:40 PM", "—"]]) +
      "\n\n<b>Up journey (Raz to Zut)</b>\n\n" +
      table(["City", "Arrive", "Depart"], [["Raz", "—", "8:00 AM"], ["Sab", "12:55 PM", "1:00 PM"], ["Vaq", "11:50 PM", "11:55 PM"], ["Yag", "10:50 AM", "10:55 AM"], ["Zut", "12:40 PM", "—"]]))
X.group("72-74", "A train across time zones",
 context="Given below is the time table for a trans-continental train that cuts across several time zones. All timings are in local time in the respective cities. The average speed of the train between any two cities is the same in both directions.\n\n<b>Down journey (Zut to Raz)</b>\n\n" + TT,
 directions="Answer the three questions that follow.",
 setsol=steps(("Idea", p("For each leg, the clock difference going one way is travel time + offset, the other way travel time − offset. So travel = average, offset = half the difference.")),
              ("Legs", table(["Leg", "Travel", "Offset"], [["Zut–Yag", "1:45", "same zone"], ["Yag–Vaq", "8:55", "Vaq 2 h behind"], ["Vaq–Sab", "7:50", "Sab 3 h behind"], ["Sab–Raz", "3:55", "Raz 1 h behind"]]))),
 concept=p("With both directions given, average to remove the time-zone shift."))
X.q(72, "C", ["DI::Data_Tables"], "Medium", "Equal times both ways mean no offset.",
 steps(("Zut–Yag", p("1:45 each way."))) + final("Option 3: Zut and Yag"), SLIP("1", "2", "4", "5"))
X.q(73, "A", ["DI::Data_Tables"], "Medium", "Add travel and stops.",
 steps(("Total", p("1:45 + 8:55 + 7:50 + 3:55 of travel plus three 5-minute stops = 22 h 40 min."))) + final("Option 1"), SLIP("2", "3", "4", "5"))
X.q(74, "A", ["DI::Data_Tables"], "Medium", "Yag is 2 + 3 = 5 hours ahead of Sab.", steps(("Time", p("5:00 pm."))) + final("Option 1: 5:00 pm"), SLIP("2", "3", "4", "5"))

import x2019_valr, x2019_dm, x2019_gk  # noqa: E402,F401
