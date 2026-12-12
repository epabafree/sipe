# -*- coding: utf-8 -*-
# Cope Launcher PC 2 (2023): QA (22 of 22).
import charts
from charts import _t
from fmt import steps, final, trap, why, table, p
from clpc02 import P

Q = P.Q["QA"]
SLIP = lambda *o: [(x, "Arithmetic slip.") for x in o]
def T(n): return Q[n]["q"].replace("\n", " ")
INK, MUT = "#111827", "#6b7280"


def _rect():
    W, H, ox, oy = 200, 116, 40, 62          # AB = 200, BC ≈ 200/√3
    A, B, C, D = (ox, oy), (ox + W, oy), (ox + W, oy + H), (ox, oy + H)
    O = (ox + W / 2, oy + H / 2); E = (ox + H / 3 ** 0.5, oy); F = (O[0], oy + H)
    r = ((W / 2) ** 2 + (H / 2) ** 2) ** 0.5
    b = f'<circle cx="{O[0]:.1f}" cy="{O[1]:.1f}" r="{r:.1f}" fill="none" stroke="{INK}" stroke-width="1.5"/>'
    b += f'<rect x="{ox}" y="{oy}" width="{W}" height="{H}" fill="none" stroke="{INK}" stroke-width="1.8"/>'
    for (x1, y1), (x2, y2) in ((D, E), (D, O), (O, F)):
        b += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="1.5"/>'
    b += f'<path d="M {F[0] + 8:.1f} {F[1]:.1f} v -8 h -8" fill="none" stroke="{MUT}"/>'
    for n, (x, y), (dx, dy) in (("A", A, (-10, -4)), ("B", B, (10, -4)), ("C", C, (10, 12)), ("D", D, (-10, 12)), ("E", E, (0, -8)), ("O", O, (8, -6)), ("F", F, (0, 16))):
        b += _t(x + dx, y + dy, n, 13, bold=True)
    return charts.raw("sipe_CLPC02_QA_07", 280, 240, b,
                      "Rectangle ABCD inscribed in a circle with centre O, AB longer than BC. Segment DE runs from D to point E on AB; segment DO joins D to the centre, and OF is perpendicular to DC at F.")
FIG = _rect()

P.qa(1, "When 5 is added to three times a number and the result is squared, the answer is four times the square of the sum of the number and its next multiple. The number could be", [r"\(\tfrac59\)", r"\(-\tfrac53\)", r"\(\tfrac35\)", r"\(\tfrac53\)"], "MCQ", "4", ["Algebra::Quadratic_Equations"], "Easy",
 "The next multiple of x is 2x.",
 steps(("Equation", p(r"\((3x + 5)^2 = 4(3x)^2 = 36x^2\), so \(3x + 5 = \pm 6x\).")),
       ("Roots", p(r"\(x = \tfrac53\) or \(x = -\tfrac59\); only \(\tfrac53\) is offered."))) + final("Option 4"),
 why_rows=[("1", "Sign of −5/9 dropped."), ("2", "Sign slip."), ("3", "Inverted.")])

P.qa(2, T(2), [], "TITA", "36", ["Geometry::Triangles", "Arithmetic::Time_Speed_and_Distance"], "Easy",
 "Shortest path to a line is the perpendicular.",
 steps(("Altitude", p("QR = 30 km; altitude from P = 18 × 24 ÷ 30 = 14.4 km.")),
       ("Time", p("14.4 ÷ 24 h = 36 minutes."))) + final("36"))

P.qa(3, r"An arithmetic progression has 23 terms. The sum of its 21st, 22nd and 23rd terms is 264, and the sum of its three middle terms is 144. How many terms can be written as \(2^n\), where n is a natural number?", Q[3]["opts"], "MCQ", "2", ["Algebra::Progressions_and_Series"], "Easy",
 "Each triple’s middle term is its average.",
 steps(("Terms", p("a₂₂ = 88, a₁₂ = 48, so d = 4 and a₁ = 4: the terms are 4, 8, …, 92.")),
       ("Powers of 2", p("4, 8, 16, 32, 64: five."))) + final("Option 2"),
 why_rows=[("1", "Counts 2, which isn’t a term."), ("3", "Misses one."), ("4", "Misses two.")])

P.qa(4, T(4), [], "TITA", "4", ["Arithmetic::Time_and_Work"], "Medium",
 "Rates: a = (b + c)/3, b = (a + c)/2.",
 steps(("A", p("a + b + c = 4a = 1/10, so A alone takes 40 h.")),
       ("B", p("a + b + c = 3b = 1/10, so B takes 30 h.")),
       ("C", p(r"\(\tfrac1{10} - \tfrac1{40} - \tfrac1{30} = \tfrac1{24}\): 24 h, i.e. 4 days of 6 hours."))) + final("4"))

P.qa(5, r"Let \[f(x) = |x| + |x - 4| + |x - 8|\]\[+ \dots + |x - 4a|,\] where x is an integer and a is a positive integer. For a = 12, find the minimum value of f(x).", [], "TITA", "168", ["Algebra::Inequalities_and_Absolute_Value"], "Medium",
 "A sum of distances is least at the median point.",
 steps(("Median", p("Points 0, 4, …, 48 (13 of them): median 24.")),
       ("Value", p("f(24) = 4 × 2 × (1 + 2 + … + 6) = 168."))) + final("168"))

P.qa(6, r"A car and a bus start from the same point in the same direction. After T hours the car is 45 km ahead of the bus; after 9 hours the gap equals the distance the car covers in one hour. Their relative speed when moving towards each other is 255 km/h. How far (in km) does the car travel in \(T - \tfrac12\) hours?", Q[6]["opts"], "MCQ", "1", ["Arithmetic::Time_Speed_and_Distance"], "Medium",
 "Two equations in the speeds.",
 steps(("Speeds", p(r"\(c + b = 255\) and \(9(c - b) = c \Rightarrow 8c = 9b\): b = 120, c = 135.")),
       ("T", p("15T = 45, T = 3.")), ("Distance", p("135 × 2.5 = 337.5 km."))) + final("Option 1"),
 why_rows=SLIP("2", "3", "4"))

P.qa(7, "Rectangle ABCD is inscribed in a circle with centre O, with AB > BC. Segment DE meets AB at E such that ∠ODC = ∠ADE. The ratio of the area of the circle to that of the rectangle is π : √3. Find AE : AD." + FIG,
 [r"\(\sqrt3 : 1\)", r"\(2 : \sqrt3\)", r"\(1 : 2\)", r"\(1 : \sqrt3\)"], "MCQ", "4", ["Geometry::Circles", "Geometry::Polygons_and_Quadrilaterals"], "Medium",
 "Write the sides in terms of the radius.",
 steps(("Sides", p(r"Diagonal 2r at angle θ to AB: area \(4r^2\sin\theta\cos\theta = \sqrt3 r^2\), so \(\sin2\theta = \tfrac{\sqrt3}{2}\); AB > BC gives θ = 30°: BC = r, AB = √3 r.")),
       ("Angle", p("∠ODC is the angle between diagonal DB and DC: 30°. So ∠ADE = 30°.")),
       ("Ratio", p(r"AE = AD tan 30° = \(\tfrac{AD}{\sqrt3}\): \(1 : \sqrt3\)."))) + final("Option 4"),
 why_rows=[("1", "Inverted."), ("2", "Uses cos 30°."), ("3", "Uses sin 30°.")])

P.qa(8, T(8), Q[8]["opts"], "MCQ", "2", ["Arithmetic::Average"], "Medium",
 "Push the middle three as high as the top three allow.",
 steps(("Top three", p("Distinct with sum 96: the smallest is at most 31 (31, 32, 33).")),
       ("Middle three", p("Below 31: 30 + 29 + 28 = 87.")),
       ("Average", p("(51 + 87 + 96) ÷ 9 = 26."))) + final("Option 2"),
 why_rows=[("1", "Lets the middle reach the top block."), ("3", "Not the maximum."), ("4", "Not the maximum.")])

P.qa(9, r"a, b and c are positive integers with a + b + c = 2008, and \(a!\,b!\,c! = m \times 10^n\), where m and n are integers and m is not divisible by 10. What is the smallest possible n?", Q[9]["opts"], "MCQ", "3", ["Number_System::Factorials"], "Hard",
 "Trailing zeros come from factors of 5; put the numbers just below multiples of 625 and 125.",
 steps(("Idea", p("Zeros of n! jump at multiples of 5, 25, 125, 625. Splitting 2008 so each part sits just below a big multiple keeps the total low.")),
       ("Best split", p("For example 624 + 624 + 760, or 135 + 624 + 1249: checking every split by computer, the minimum is 493.")),
       ("Check one", p("624! has 124 + 24 + 4 = 152 zeros; 624 + 624 + 760 gives 152 + 152 + 189 = 493."))) + final("Option 3"),
 concept=p("<b>Zeros of n!:</b> ⌊n/5⌋ + ⌊n/25⌋ + ⌊n/125⌋ + ⌊n/625⌋."),
 why_rows=[("1", "Too low: not reachable."), ("2", "Not minimal."), ("4", "Not minimal; an even split 669 + 669 + 670 gives 496.")])

P.qa(10, T(10).replace("Ice creams", "Ice-creams"), Q[10]["opts"], "MCQ", "1", ["Arithmetic::Percentages", "Algebra::Linear_Equations"], "Medium",
 "Compare Rohit’s bill with twice Kamal’s.",
 steps(("Equations", p("Kamal: 5B + 7S + 4I = x. Twice that: 10B + 14S + 8I = 2x. Rohit: 6B + 14S + 8I = 1.5x.")),
       ("Subtract", p("4B = 0.5x, so 5B = 0.625x."))) + final("Option 1"),
 why_rows=SLIP("2", "3", "4"))

P.qa(11, T(11), [], "TITA", "2", ["Geometry::Polygons_and_Quadrilaterals"], "Easy",
 "Interior angle = 180(n − 2)/n.",
 steps(("Sides 2k and 3k", p(r"\(\dfrac{(2k - 2)/2k}{(3k - 2)/3k} = \tfrac34 \Rightarrow k = 2\): 4 and 6 sides (90° and 120°).")),
       ("Difference", p("2."))) + final("2"))

P.qa(12, T(12), [], "TITA", "750", ["Arithmetic::Profit_and_Loss"], "Easy",
 "Two equations in the costs.",
 steps(("Equations", p("0.1x + 0.12y = 84 and 0.2x + 0.1y = 0.14(x + y), so 0.06x = 0.04y.")),
       ("Solve", p("x = 300, y = 450: total 750."))) + final("750"))

P.qa(13, r"The number of integer values of c for which one root of \(3x^2 - 12x + c = 0\) lies in (1, 2) and the other in (2, 3) is", Q[13]["opts"], "MCQ", "3", ["Algebra::Quadratic_Equations"], "Medium",
 "Sign changes: f(1) > 0, f(2) < 0, f(3) > 0.",
 steps(("Signs", p("f(1) = c − 9 > 0, f(2) = c − 12 < 0, f(3) = c − 9 > 0.")), ("Values", p("c = 10 or 11."))) + final("Option 3"),
 why_rows=[("1", "There are two."), ("2", "Misses one."), ("4", "Includes 9 or 12.")])

P.qa(14, T(14), [], "TITA", "72", ["Arithmetic::Time_Speed_and_Distance"], "Medium",
 "Steps seen = own steps + escalator steps in that time.",
 steps(("Times", p("Sonu 48 ÷ 4 = 12 s; Monu 54 ÷ 6 = 9 s.")),
       ("Escalator", p("48 + 12x = 54 + 9x, x = 2 steps a second.")), ("Total", p("48 + 24 = 72."))) + final("72"))

P.qa(15, r"If \[3^{2x + 2} - 76 \times 3^{x + 1} = 405,\] which statement about the real value of x is true?", Q[15]["opts"], "MCQ", "3", ["Algebra::Logarithms_and_Exponents"], "Easy",
 r"Put \(y = 3^{x+1}\).",
 steps(("Quadratic", p(r"\[y^2 - 76y - 405 = 0\]\[(y - 81)(y + 5) = 0,\] so y = 81.")), ("x", p("x + 1 = 4, x = 3."))) + final("Option 3"),
 why_rows=[("1", "x = 3."), ("2", "Positive."), ("4", "Odd.")])

P.qa(16, T(16), Q[16]["opts"], "MCQ", "3", ["Arithmetic::Time_and_Work"], "Medium",
 "Try the two extremes of the women’s rate.",
 steps(("w = m", p("13m = 1/28, so 7m takes 13 × 28 ÷ 7 = 52 days.")),
       ("w = m/2", p("9m = 1/28, so 5m takes 9 × 28 ÷ 5 = 50.4 days.")),
       ("Range", p("50.4 to 52 days: inside 49 to 53."))) + final("Option 3"),
 why_rows=[("1", "Too fast."), ("2", "Too fast."), ("4", "Too slow.")])

P.qa(17, r"The number of real solutions of \(|x^2 + x - 6| - 3x + 7 = 0\) is", [], "TITA", "0", ["Algebra::Inequalities_and_Absolute_Value"], "Medium",
 "Split on the sign of x² + x − 6 = (x + 3)(x − 2).",
 steps(("x ≤ −3 or x ≥ 2", p(r"\(x^2 - 2x + 1 = 0\): x = 1, outside the range.")),
       ("−3 < x < 2", p(r"\(x^2 + 4x - 13 = 0\): \(x = -2 \pm \sqrt{17}\), about 2.12 and −6.12, both outside.")),
       ("Count", p("No solutions."))) + final("0"))

P.qa(18, T(18), Q[18]["opts"], "MCQ", "1", ["Modern_Maths::Permutations_and_Combinations"], "Medium",
 "For each pair with sum s, Sam has 10 − s choices.",
 steps(("Pairs", p("Sums of the 10 pairs: 3, 4, 5, 5, 6, 6, 7, 7, 8, 9.")),
       ("Count", p("7 + 6 + 5 + 5 + 4 + 4 + 3 + 3 + 2 + 1 = 40."))) + final("Option 1"),
 why_rows=[("2", "Miscount."), ("3", "Miscount."), ("4", "Miscount.")])

P.qa(19, T(19), [r"\(84.64\pi\)", r"\(96.04\pi\)", r"\(92.16\pi\)", r"\(368.64\pi\)"], "MCQ", "3", ["Geometry::Circles"], "Medium",
 "12, 16, 20: the radii meet at a right angle.",
 steps(("Half chord", p("It is the altitude of the 12-16-20 right triangle: 12 × 16 ÷ 20 = 9.6.")),
       ("Area", p(r"\(9.6^2\pi = 92.16\pi\)."))) + final("Option 3"),
 why_rows=[("1", "Slip."), ("2", "Slip."), ("4", "Uses the full chord as radius.")])

P.qa(20, T(20).replace("that saved", "saved"), Q[20]["opts"], "MCQ", "4", ["Arithmetic::Simple_and_Compound_Interest"], "Medium",
 "Compare total payments.",
 steps(("One payment", p("1,50,000 × 1.12² = 1,88,160.")),
       ("Instalments", p("After year 1: 1,68,000 − 1,00,000 = 68,000; × 1.12 = 76,160. Paid 1,76,160.")),
       ("Saving", p("12,000 (the interest on 1 lakh for the second year)."))) + final("Option 4"),
 why_rows=[("1", "Interest on 1.5 lakh for one year."), ("2", "Slip."), ("3", "Slip.")])

P.qa(21, r"If \(x^2 - 4x + 3 \le 0\) and \(y^2 - 9y + 8 \le 0\), the minimum value of \(\dfrac{y + 9x}{y + 5x}\) is", [r"\(\tfrac{17}{13}\)", r"\(\tfrac{13}{9}\)", r"\(\tfrac74\)", r"\(\tfrac{35}{23}\)"], "MCQ", "1", ["Algebra::Inequalities_and_Absolute_Value"], "Medium",
 r"Write it as \(1 + \dfrac{4}{y/x + 5}\).",
 steps(("Ranges", p("1 ≤ x ≤ 3, 1 ≤ y ≤ 8.")), ("Minimise", p("Make y/x largest: 8/1. Value 1 + 4/13 = 17/13."))) + final("Option 1"),
 why_rows=[("2", "Slip."), ("3", "Uses the smallest y/x: the maximum."), ("4", "Slip.")])

P.qa(22, T(22), [], "TITA", "137", ["Arithmetic::Ratio_and_Proportion"], "Easy",
 "Calories per batch, then scale.",
 steps(("Batch", p("600 g has 25 + 386 = 411 calories.")), ("200 g", p("411 ÷ 3 = 137."))) + final("137"))
