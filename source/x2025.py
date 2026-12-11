# -*- coding: utf-8 -*-
# XAT 2025: Quantitative Ability & DI (Q1–28). Decision Making, VALR and GK: x2025_dm.py, x2025_valr.py, x2025_gk.py.
from fmt import steps, final, trap, why, table, p
from xatlib import Xat
import x2025_figs as F

X = Xat(2025)
SLIP = lambda *o: [(x, "Arithmetic slip.") for x in o]

X.q(1, "C", ["Arithmetic::Maxima_and_Minima"], "Medium",
 "Compare the charge per guest: a single earns ₹2000 a head, a double ₹1500, a triple only about ₹1167.",
 steps(("Set up", p("With s singles, d doubles and t triples: s + 2d + 3t = 55 and s + d + t ≤ 25.")),
       ("Use every room", p("More rooms always help (splitting a triple into a single plus a double adds ₹1500), so fill all 25: s + d + t = 25, which gives d + 2t = 30.")),
       ("Revenue", p("Then d = 30 − 2t and s = t − 5, so t ≥ 5. R = 2000(t − 5) + 3000(30 − 2t) + 3500t = 80,000 − 500t, largest at t = 5: s = 0, d = 20.")),
       ("Check", p("20 × 3000 + 5 × 3500 = 60,000 + 17,500 = ₹77,500. A brute-force check over all (s, d, t) confirms this is the maximum."))) + final("Option 3: Rs. 77500"),
 [("1", "Below the maximum."), ("2", "Not reachable: it needs more than 25 rooms."), ("4", "Not reachable."), ("5", "Not reachable.")],
 concept=p("To maximise revenue with a fixed headcount, use every room and keep guests per room as even as the headcount allows."))

X.q(2, "B", ["Arithmetic::Profit_and_Loss"], "Easy",
 "Value ∝ length²; split 13 units into 4 and 9.",
 steps(("Before", p("Value ∝ 13² = 169.")),
       ("After", p("4² + 9² = 16 + 81 = 97.")),
       ("Change", p("Loss = 72/169 ≈ 42.60%."))) + final("Option 2: 42.60% loss"),
 [("1", "Compares the wrong way round."), ("3", "Slip."), ("4", "That is what is left (57.40%), not the loss."), ("5", "Squares don’t add like lengths.")])

X.q(3, "C", ["Geometry::Coordinate_Geometry"], "Easy",
 "CD lies on the x-axis and has length 4.",
 steps(("Side", p("C(−2, 0) and D(2, 0): CD = 4.")),
       ("Height", p("Area 24 ÷ 4 = 6, so AB is parallel to CD at a distance of 6.")),
       ("Line AB", p("y = 6 or y = −6. Option 3 is one of them."))) + final("Option 3: y = 6"),
 [("1", "Not parallel to the x-axis."), ("2", "Option 3 works."), ("4", "Vertical, not parallel to CD."), ("5", "Not parallel to CD.")],
 q="ABCD is a rectangle, where the coordinates of C and D are (−2, 0) and (2, 0), respectively. If the area of the rectangle is 24, which of the following is a possible equation representing the line AB?",
 opts=["4x + 6y = 24", "None of the other options is correct.", "y = 6", "x = 6", "x + y = 12"])

X.q(4, "D", ["Geometry::Mensuration"], "Easy",
 "Fix the common perimeter as P.",
 steps(("Square", p(r"Side \(P/4\), area \(P^2/16\).")),
       ("Circle", p(r"\(2\pi r = P\), so \(r = P/2\pi\) and area \(P^2/4\pi\).")),
       ("Ratio", p(r"\(\dfrac{P^2/16}{P^2/4\pi} = \dfrac{4\pi}{16} = \dfrac{\pi}{4}\)."))) + final("Option 4: π : 4"),
 [("1", "Equal perimeters don’t give equal areas."), ("2", "Squares π by mistake."), ("3", "Slip."), ("5", "Slip.")],
 opts=["1 : 1", r"\(\pi^2 : 4\)", r"\(1 : \pi\)", r"\(\pi : 4\)", r"\(\pi : 2\)"],
 concept=p("For a fixed perimeter the circle encloses the most area, so the square-to-circle ratio must be below 1: π/4 ≈ 0.785."))

X.q(5, "A", ["Arithmetic::Simple_and_Compound_Interest"], "Easy",
 "He paid 1/6 + 1/3 = 1/2 up front.",
 steps(("Balance", p("1 − 1/6 − 1/3 = 1/2 of the price.")),
       ("Interest", p("10% of the balance = ₹6000, so the balance is ₹60,000.")),
       ("Price", p("2 × ₹60,000 = ₹1,20,000."))) + final("Option 1: Rs. 120000"),
 SLIP("2", "3", "4", "5"))

X.q(6, "A", ["Geometry::Coordinate_Geometry"], "Medium",
 r"\(L_1\) passes through (1, 0) for every k; make it pass through (5, 8) too.",
 steps(("L₁", p(r"\(8 = k(5 - 1)\) gives k = 2: \(y = 2x - 2\).")),
       ("L₂", p(r"Slope 1 through (5, 8): \(y = x + 3\).")),
       ("Intercepts", p("y-intercepts −2 and 3: 5 apart, not 6. x-intercepts 1 and −3: 4 apart.")),
       ("Distances from O", p(r"To L₁: \(\dfrac{2}{\sqrt5}\). To L₂: \(\dfrac{3}{\sqrt2}\). Both appear as true options."))) + final("Option 1"),
 [("2", r"True: L₂ is \(3/\sqrt2\) from O."), ("3", "True for every k."), ("4", "True: 1 − (−3) = 4."), ("5", r"True: L₁ is \(2/\sqrt5\) from O.")],
 q=r"A straight line \(L_1\) has the equation \(y = k(x - 1)\), where k is some real number. The straight line \(L_1\) intersects another straight line \(L_2\) at the point (5, 8)." "\n\n" r"If \(L_2\) has a slope of 1, which of the following is definitely FALSE?",
 opts=["The distance between the y-intercepts of the two lines is 6",
       r"The distance from the origin to one of the lines is \(\dfrac{3}{\sqrt2}\)",
       r"The line \(L_1\) passes through the point (1, 0)",
       "The distance between the x-intercepts of the two lines is 4",
       r"The distance from the origin to one of the lines is \(\dfrac{2}{\sqrt5}\)"])

X.q(7, "D", ["Modern_Maths::Permutations_and_Combinations"], "Medium",
 "How many cells can be marked without completing any row or column?",
 steps(("Avoid a full line", p("Every row needs at least one empty cell, so at least 4 cells stay empty.")),
       ("Achievable", p("Leave one diagonal empty: 12 marks, and no row or column is full.")),
       ("Worst case", p("So the game can run through 12 presses without ending; the 13th press must complete a line."))) + final("Option 4: 13"),
 [("1", "Some line is full long before 16."), ("2", "12 marks can still avoid a full line."), ("3", "Too few."), ("5", "That is the minimum, not the maximum.")],
 concept=p("Worst case = the largest configuration that avoids the goal, plus one."))

X.q(8, "E", ["Number_System::Indices"], "Medium",
 "Write everything as powers of 3 and 7.",
 steps(("Rewrite", p(r"With \(21 = 3 \cdot 7\) and \(49 = 7^2\):") + r"\[3^a \cdot 21^{3a-b} \cdot 49^{2b+c}\]\[= 3^{4a-b} \cdot 7^{3a+3b+2c}\]"),
       ("Cube root", p(r"It is an integer exactly when both exponents are multiples of 3 (4a > b keeps the power of 3 positive).")),
       ("Conditions", p(r"\(4a - b \equiv a - b \pmod 3\) and \(3a + 3b + 2c \equiv 2c \pmod 3\). So we need 3 | (a − b) and 3 | c.")),
       ("Check options", p("Option 5 says exactly this. Option 1 is necessary but not sufficient (e.g. a − b = 1, c = 1); option 3 is sufficient but not necessary (a = 4, b = 1, c = 3 works)."))) + final("Option 5"),
 [("1", "Necessary, not sufficient."), ("2", "Option 5 qualifies."), ("3", "Sufficient, not necessary."), ("4", "Neither: a − b = c = 1 fails.")],
 q=r"If a, b and c are all positive integers, with 4a > b, then which of the following conditions is BOTH NECESSARY AND SUFFICIENT for the expression below to be a positive integer?" "\n\n" r"\[\sqrt[3]{3^a\cdot 21^{3a-b}\cdot 49^{2b+c}}\]")

X.q(9, "C", ["Geometry::Mensuration"], "Medium",
 "Plate the outside only: the frustum’s base, its slant side, and the dome.",
 steps(("Slant height", p(r"\(l = \sqrt{40^2 + 10^2} = \sqrt{1700} \approx 41.23\) cm.")),
       ("Areas", p(r"Frustum side: \(\pi(30 + 20)l \approx 6476\). Base: \(\pi \cdot 30^2 \approx 2827\). Hemisphere’s curved surface: \(2\pi \cdot 20^2 \approx 2513\). The joint between them is hidden.")),
       ("Cost", p("Total ≈ 11,817 cm² × ₹40 ≈ ₹4,72,700."))) + trap("Do not add the frustum’s top circle: it is covered by the hemisphere.") + final("Option 3: Rs. 4,73,000"),
 [("1", "Far too small."), ("2", "Leaves out the base and part of the dome."), ("4", "Also plates the hidden joint."), ("5", "Leaves out the base.")])

X.q(10, "C", ["Geometry::Trigonometry"], "Easy",
 "The arm is 1 ft away horizontally and can rise at most 60°.",
 steps(("Rise", p(r"Over a horizontal distance of 1 ft at 60°, the arm rises \(\tan 60^\circ = \sqrt3\) ft.")),
       ("Shoulder", p(r"To reach 7 ft: \(h + \sqrt3 \ge 7\), so \(h \ge 7 - \sqrt3\) ft."))) + final(r"Option 3: \(7 - \sqrt3\) feet"),
 [("1", "That is only the rise."), ("2", "Ignores the arm."), ("4", "Option 3 is right."), ("5", "Adds the rise.")],
 opts=[r"\(\sqrt3\) feet", "7 feet", r"\(7 - \sqrt3\) feet", "None of the other options is correct", r"\(6 + \sqrt3\) feet"])

X.q(11, "D", ["Geometry::Circles"], "Hard",
 "Three consecutive gaps and the two gaps left over make the whole circle.",
 steps(("Complements", p("With five bins, the walk to the third bin ahead covers three gaps; the other two gaps are a ‘second bin’ walk. Their sum is the circumference C.")),
       ("Link", p("So the largest three-gap walk is C minus the smallest two-gap walk: 1260 = C − 800, so C = 2060 steps.")),
       ("Radius", p(r"2060 × 0.77 = 1586.2 m. \(r = 1586.2 / 2\pi \approx 252.4\) m, closest to 250 m."))) + final("Option 4: 250 metres"),
 [("1", "Too small."), ("2", "Not the closest."), ("3", "Not the closest."), ("5", "Too small.")],
 q=X.text(11).replace("which the following", "which of the following").replace("\n\nx a", ""))

X.q(12, "E", ["Algebra::Logarithms"], "Medium",
 r"Every log is a multiple of \(\log_a 2\), provided it exists.",
 steps(("Simplify", p(r"For a > 0, a ≠ 1: \(\log_a 16 = 4\log_a 2\), \(\log_a 64 = 6\log_a 2\), \(\log_a 32 = 5\log_a 2\). The equation becomes \(\tfrac45 x^2 - \tfrac65 - x = 0\), i.e. \(4x^2 - 5x - 6 = 0\).")),
       ("Roots", p("(x − 2)(4x + 3) = 0: x = 2 or x = −3/4. Two solutions.")),
       ("But", p(r"For a = 1, \(\log_1\) is undefined and the equation has no solution. So the count depends on a."))) + trap("The base a = 1 is allowed by ‘a > 0’ but makes every logarithm undefined.") + final("Option 5: Depends on the value of a"),
 [("1", "Both roots are valid."), ("2", "A quadratic has at most two roots."), ("3", "True only when a ≠ 1."), ("4", "True only when a = 1.")],
 q=r"For how many distinct real values of x does the equation below hold true? (Consider a > 0.)" "\n\n" r"\[\frac{x^2\log_a(16)}{\log_a(32)} - \frac{\log_a(64)}{\log_a(32)} - x = 0\]",
 opts=["1", "Infinitely many", "2", "0", "Depends on the value of a"])

X.q(13, "C", ["Geometry::Quadrilaterals"], "Hard",
 "Two opposite right angles: the diagonal joining the other two corners is the hypotenuse of two right triangles.",
 steps(("Set up", p(r"Right angles at B and D. Then \(a^2 + b^2 = c^2 + d^2 = AC^2\), with a, b the sides at B and c, d those at D. Area = (ab + cd)/2.")),
       ("II alone", p(r"AC = 255. Then \(ab = \tfrac12[(a + b)^2 - 255^2]\) and similarly for cd, but how the 700 ft splits between a + b and c + d is open, so the area varies.")),
       ("I alone", p("One side of 110 ft says nothing about the others.")),
       ("Together", p(r"With a = 110, \(b = \sqrt{255^2 - 110^2} \approx 230.05\); then c + d = 700 − a − b and c² + d² = 255² fix cd. The area, and so the cost, is fixed."))) + final("Option 3: I and II together only"),
 [("1", "The perimeter split is open."), ("2", "One side is not enough."), ("4", "Neither works alone."), ("5", "Together they suffice.")],
)

X.q(14, "D", ["Algebra::Quadratic_Equations"], "Medium",
 r"Irrational roots: \(b^2 - 4a^2 > 0\) and not a perfect square.",
 steps(("Real roots", p("b > 2a with a, b ≤ 9: a = 1 (b = 3–9), a = 2 (b = 5–9), a = 3 (b = 7–9), a = 4 (b = 9). That is 7 + 5 + 3 + 1 = 16 pairs.")),
       ("Rational roots", p("b² − 4a² is a perfect square only for (2, 5): 25 − 16 = 9. Remove it: 15 pairs.")),
       ("a + b > 9", p("(1, 9), (2, 8), (2, 9), (3, 7), (3, 8), (3, 9), (4, 9): 7 pairs.")),
       ("Probability", p("7/15."))) + final("Option 4: 7/15"),
 [("1", "Keeps the rational pair (2, 5)."), ("2", "Slip."), ("3", "Option 4 is right."), ("5", "Slip.")],
 q=r"Consider the quadratic function \(f(x) = ax^2 + bx + a\) having two irrational roots, with a and b being two positive integers, such that \(a, b \le 9\)." "\n\n" "If all such permissible pairs (a, b) are equally likely, what is the probability that a + b is greater than 9?",
 opts=[r"\(\tfrac{7}{16}\)", r"\(\tfrac{5}{8}\)", "None of the other answers is correct.", r"\(\tfrac{7}{15}\)", r"\(\tfrac{2}{3}\)"])

X.q(15, "D", ["Arithmetic::Averages"], "Hard",
 "The top five and the bottom five overlap in the 4th and 5th ratings.",
 steps(("Overlap", p("Sort r₁ ≤ … ≤ r₈. Total 240; top five 190; bottom five 125. 190 + 125 − 240 = 75 = r₄ + r₅.")),
       ("Top three", p("r₆ + r₇ + r₈ = 190 − 75 = 115, each ≥ r₅ ≥ 37.5, so r₅ ≥ 38. Then 3 × 38 ≤ 115 forces r₅ = 38, r₄ = 37 and the top three are 38, 38, 39.")),
       ("Check", p("The highest rating is 39, so ‘40’ is impossible. The bottom three sum to 50 and can be, for example, 1, 12, 37."))) + final("Option 4"),
 [("1", "True: r₇ = 38."), ("2", "True: (37 + 38)/2."), ("3", "Possible: 1, 12, 37."), ("5", "Possible: e.g. 1, 12, 37.")],
)

X.q(16, "A", ["Number_System::HCF_and_LCM"], "Easy",
 "x must share no factor with any other number from 2 to 40.",
 steps(("Composites fail", p("A composite x shares its prime factor with that prime.")),
       ("Primes", p("A prime p fails if 2p ≤ 40, since 2p is in the range. So p > 20.")),
       ("Count", p("23, 29, 31, 37: four choices."))) + final("Option 1: 4"),
 [("2", "Counts primes above 10 or so."), ("3", "Slip."), ("4", "Counts all primes above 2."), ("5", "Primes above 20 work.")],
 q="Arun selected an integer x between 2 and 40, both inclusive. He noticed that the greatest common divisor of the selected integer and any other integer between 2 and 40, both inclusive, is 1.\n\nHow many different choices for such an x are possible?")

# ---- 17–19: two students' weekly tests ----
X.group("17-19", "Ravi and Sumana’s weekly tests",
 setsol=steps(("Notation", p("Both score x in test 1. Ravi scores k (1–4) in tests 2–8; Sumana scores k in tests 5–8.")),
              ("Test 2", p("Ravi’s first three = x + 2k = Sumana’s first two = x + s₂, so s₂ = 2k ≤ 4 and k is 1 or 2.")),
              ("GP", p("(x + 2k)² = x × T, where Sumana’s total T = x + 2k + s₃ + s₄ + 4k.")),
              ("All cases", table(["x", "k", "s₃ + s₄", "Total"], [["1", "1", "2", "9"], ["2", "1", "0", "8"], ["2", "2", "4", "18"], ["4", "2", "0", "16"]]))),
 concept=p("Turn each sentence into an equation, then list the few cases the small score range allows."))
X.q(17, "B", ["LR::Arrangements"], "Medium", "Check each option against the four cases.",
 steps(("Option 2", p("x = 2 appears (with k = 1 or 2)."))) + final("Option 2"),
 [("1", "k is at most 2."), ("3", "Ravi’s marks from test 2 are non-zero."), ("4", "s₂ = 2k is even."), ("5", "s₈ = k ≤ 2.")])
X.q(18, "B", ["LR::Arrangements"], "Medium", "x = 4 leaves one case.",
 steps(("Case", p("x = 4, k = 2: (4 + 4)² = 64 = 4T gives T = 16, so s₃ + s₄ = 0.")),
       ("Answer", p("Sumana scored 0 in test 3."))) + final("Option 2: 0"),
 SLIP("1", "3", "4", "5"))
X.q(19, "C", ["LR::Arrangements"], "Medium", "k = 1 leaves x = 1 or x = 2.",
 steps(("Cases", p("x = 1: T = 9. x = 2: T = 8.")),
       ("Maximum", p("9."))) + final("Option 3: 9"),
 [("1", "Not reachable."), ("2", "Needs k = 2."), ("4", "The maximum is fixed."), ("5", "That is the smaller case.")])

# ---- 20–22: incomes by gender ----
X.group("20-22", "Incomes of men and women in ten cities",
 context=X.G["20-22"]["text"].replace("[[IMG:p013_5]]", F.DUMBBELL),
 setsol=steps(("Read the plots (Rs ’000, female / male, gap in brackets)", table(["City", "2005", "2015"], [
     ["A", "27.5 / 40 (12.5)", "25 / 32.5 (7.5)"], ["B", "22.5 / 40 (17.5)", "22.5 / 32.5 (10)"], ["C", "25 / 35 (10)", "22.5 / 30 (7.5)"], ["D", "22.5 / 32.5 (10)", "20 / 27.5 (7.5)"], ["E", "20 / 32.5 (12.5)", "25 / 32.5 (7.5)"], ["F", "17.5 / 32.5 (15)", "22.5 / 32.5 (10)"], ["G", "30 / 32.5 (2.5)", "27.5 / 32.5 (5)"], ["H", "20 / 35 (15)", "25 / 32.5 (7.5)"], ["I", "20 / 30 (10)", "22.5 / 32.5 (10)"], ["J", "22.5 / 30 (7.5)", "22.5 / 27.5 (5)"]]))),
 concept=p("Population sizes differ and are not given, so any ‘10 cities combined’ figure is a weighted average: it can lie anywhere between the smallest and largest city values, and nowhere outside them."))
X.q(20, "B", ["DI::Graphs_and_Charts"], "Easy", "Compare each city’s two gaps.",
 steps(("Gaps", p("City I: 10 in 2005 and 10 in 2015, a 0% change. Every other city changes.")),) + final("Option 2: I"),
 [("1", "7.5 → 5: −33%."), ("3", "10 → 7.5: −25%."), ("4", "12.5 → 7.5: −40%."), ("5", "10 → 7.5: −25%.")])
X.q(21, "C", ["DI::Graphs_and_Charts"], "Medium", "A weighted average can’t fall below the smallest value.",
 steps(("Option 3", p("In 2005 every city’s male average is at least 30. Whatever the populations, the combined average is at least 30, so ‘less than Rs 30,000’ is definitely false.")),
       ("Others", p("Each of the rest is true or possible: men earned more in 2005 in six cities (A, B, C, D, H, J); with heavy weight on low-income cities, the 2015 women’s average could dip below 22 (D is at 20)."))) + final("Option 3"),
 [("1", "Possible, depending on weights."), ("2", "True: male values sit above female ones."), ("4", "True: six cities."), ("5", "Possible if City D dominates.")])
X.q(22, "E", ["DI::Graphs_and_Charts"], "Hard", "Unscaled = scaled × 0.25 (2005) or × 0.60 (2015).",
 steps(("City G", p("Gap 2.5 × 0.25 = 0.625 in 2005; 5 × 0.6 = 3 in 2015. The unscaled gap rose, so ‘reduced in all 10 cities’ cannot be correct.")),
       ("Others hold", p("H women 2015: 25 × 0.6 = 15. E men: 8.125 → 19.5 (+140%). G women: 7.5 → 16.5 (+120%). Every 2015 value × 0.6 exceeds every 2005 value × 0.25, so incomes rose everywhere."))) + final("Option 5"),
 [("1", "True."), ("2", "True: 15."), ("3", "True: +140%."), ("4", "True: +120%.")])

# ---- 23–25: road network ----
TOWNS = [("Meereen", "Marigold"), ("Meeren", "Marigold"), ("Lannisport", "Lotus"), ("Winterfell", "Willow"), ("Oldtown", "Orchid"),
         ("Gulltown", "Gulmohar"), ("King’s Landing", "Kesarpur"), ("Tyrion Lannister", "Tarun"), ("Missandei", "Meera"), ("Varys", "Varun")]
def town(s):
    for a, b in TOWNS: s = s.replace(a, b)
    return s
X.group("23-25", "A road network of five towns",
 context=town(X.G["23-25"]["text"]).replace("[[IMG:p016_4]]", F.ROADS),
 setsol=steps(("Distances", p("Marigold–Orchid 1 h at 100 = 100 km; Orchid–Gulmohar 2 h at 25 = 50 km; Gulmohar–Willow 45 min at 120 = 90 km.")),
              ("Triangle", p("Marigold–Gulmohar = 150 km is the hypotenuse with Gulmohar–Willow 90, so Marigold–Willow = 120 km (a 3 : 4 : 5 triangle).")),
              ("Inner road", p("Orchid is 100/150 of the way up: Orchid–Lotus = 60 km, Marigold–Lotus = 80 km, Lotus–Willow = 40 km."))),
 concept=p("Speed × time gives three lengths; similar right triangles give the rest."))
X.q(23, "C", ["Arithmetic::Time_Speed_and_Distance"], "Medium", "Each stretch at 10 km/h under its limit.",
 steps(("Marigold → Orchid", p("100 km at 90 km/h = 1 h 6.7 min.")),
       ("Orchid → Lotus", p("60 km at 10 km/h = 6 h.")),
       ("Lotus → Willow", p("40 km at 110 km/h = 21.8 min.")),
       ("Total", p("≈ 7.475 h ≈ 7 h 28 min."))) + final("Option 3: 7 hrs 28 mins"),
 [("1", "Uses the speed limits without the 10 km/h cut on Orchid–Lotus."), ("2", "Slip."), ("4", "Slip."), ("5", "Slip.")],
 q=town(X.text(23)).replace("speed\n\n10 km/hr", "speed 10 km/hr"))
X.q(24, "D", ["Arithmetic::Time_Speed_and_Distance"], "Medium", "Where is Varun when Meera reaches Orchid?",
 steps(("Meera", p("Gulmohar → Orchid: 50 km at 25 = 2 h.")),
       ("Varun", p("Lotus → Orchid at 20 km/h: after 2 h he is 40 km north of Lotus, 20 km short of Orchid.")),
       ("Meeting", p("They close 20 km at 10 + 20 = 30 km/h: 40 min. Meera has gone 10 × 2/3 = 6.67 km south of Orchid."))) + final("Option 4: 6.67 km south of Orchid"),
 [("1", "Uses Varun’s share."), ("2", "Slip."), ("3", "Slip."), ("5", "Fixed by the data.")],
 q=town(X.text(24)), opts=[town(o) for o in X.opts(24)])
X.q(25, "D", ["Arithmetic::Time_Speed_and_Distance"], "Hard", "Find Kesarpur’s position and today’s fastest time.",
 steps(("Kesarpur", p("40 km south of Gulmohar on Gulmohar–Willow: 50 km north of Willow.")),
       ("Today", p("Marigold → Willow 120 km at 120 = 60 min, then 50 km at 120 = 25 min: 85 min. (Via Orchid and Gulmohar takes over 3 h.)")),
       ("Expressway", p(r"Straight line: \(\sqrt{120^2 + 50^2} = 130\) km, to be driven in 85 − 20 = 65 min.")),
       ("Speed", p("130 ÷ (65/60) = 120 km/h."))) + final("Option 4: 120 km/hr"),
 [("1", "Too slow."), ("2", "That is the length in km."), ("3", "Slip."), ("5", "Slip.")],
 q=town(X.text(25)))

# ---- 26–28: missing ratings ----
RATE = table(["", "A", "B", "C", "D", "Avg"], [
    ["R1", "", "4", "", "3", "4"], ["R2", "3", "", "4", "", "4"], ["R3", "", "", "", "5", "4"], ["R4", "", "4", "5", "", "4.25"],
    ["Avg", "4", "4", "4", "4.25", ""]])
X.group("26-28", "Reviewers’ missing ratings",
 context=X.G["26-28"]["text"].replace("[[IMG:p018_5]]", RATE),
 setsol=steps(("Row sums", p("R1: A + C = 9. R2: B + D = 9. R3: A + B + C = 11. R4: A + D = 8.")),
              ("Column sums", p("A: R1 + R3 + R4 = 13. B: R2 + R3 = 8. C: R1 + R3 = 7. D: R2 + R4 = 9.")),
              ("Solutions (1–5 only)", table(["Cell", "Case 1", "Case 2", "Case 3"], [["R1 – A", "4", "5", "5"], ["R1 – C", "5", "4", "4"], ["R2 – B", "4", "4", "5"], ["R2 – D", "5", "5", "4"], ["R3 – A", "5", "4", "5"], ["R3 – B", "4", "4", "3"], ["R3 – C", "2", "3", "3"], ["R4 – A", "4", "4", "3"], ["R4 – D", "4", "4", "5"]]))),
 concept=p("Write one equation per row and column, then let the 1–5 range cut the solutions down; checking every case confirms exactly three."))
X.q(26, "B", ["DI::Data_Tables"], "Medium", "Which value of R1’s rating for A occurs in only one case?",
 steps(("Cases", p("R1–A is 4 in case 1 and 5 in cases 2 and 3.")),
       ("Unique", p("Knowing it is 4 fixes every other rating."))) + final("Option 2: 4"),
 [("1", "Impossible."), ("3", "Impossible."), ("4", "Leaves two cases."), ("5", "Impossible.")])
X.q(27, "C", ["DI::Data_Tables"], "Medium", "List R2’s rating for B across the cases.",
 steps(("Values", p("4 (cases 1 and 2) or 5 (case 3)."))) + final("Option 3: 2"),
 [("1", "Case 3 gives a second value."), ("2", "Only 4 and 5 fit."), ("4", "Only 4 and 5 fit."), ("5", "Only 4 and 5 fit.")])
X.q(28, "E", ["DI::Data_Tables"], "Medium", "Count the cases.",
 steps(("Count", p("Every equation and the 1–5 range together allow exactly three complete solutions."))) + final("Option 5: 3"),
 [("1", "Only three exist."), ("2", "Not unique: R1–A alone splits them."), ("3", "Only three exist."), ("4", "Misses one case.")])

import x2025_dm, x2025_valr, x2025_gk  # noqa: E402,F401
