# -*- coding: utf-8 -*-
# XAT 2018: Quantitative Ability & DI section only (Q1–27).
from fmt import steps, final, trap, table, p
from xatlib import Xat

X = Xat(2018)
SLIP = lambda *o: [(x, "Does not satisfy the conditions.") for x in o]
DS = ["Statement I alone is sufficient to answer.", "Statement II alone is sufficient to answer.", "Either of the statement is sufficient to answer.",
      "Both statements are required to answer.", "Additional information is required."]

X.q(1, "D", ["Number_System::Basics"], "Easy", "Line up the place values.",
 steps(("Sum", p("10 + 1,000 + 1,000,000 + 1,000,000,000 = 1,001,001,010."))) + final("Option 4: 1001001010"), SLIP("1", "2", "3", "5"),
 q=r"Find the value of the expression: \(10 + 10^3 + 10^6 + 10^9\)")
X.q(2, "E", ["Arithmetic::Time_and_Work"], "Medium", "Work in units: LCM(10, 12, 15, 18) = 180.",
 steps(("Rates", p("Abdul 18, Bimal 15, Charlie 12, Dilbar 10 units a day; half the work = 90 units.")),
       ("Option 5", p("18 + 12 + 2 × 15 + 3 × 10 = 90."))) + final("Option 5"),
 [("1", "2 × 55 = 110."), ("2", "15 + 10 + 24 + 54 = 103."), ("3", "36 + 24 + 10 + 45 = 115."), ("4", "36 + 20 + 12 + 45 = 113.")])
X.q(3, "E", ["Geometry::Quadrilaterals"], "Easy", "Half-diagonals and the side form a right triangle.",
 steps(("Diagonals", p("Halves 1.5k and 2k with side 2.5k = 15: k = 6, diagonals 18 and 24.")), ("Area", p("½ × 18 × 24 = 216 cm², not listed."))) + final("Option 5"),
 SLIP("1", "2", "3", "4"))
X.q(4, "D", ["Arithmetic::Percentages"], "Medium", "Y = X − Y, so X = 2Y.",
 steps(("Price", p("(1 + 2y)(1 − y) = 1 gives y − 2y² = 0, y = ½.")), ("X", p("Y = 50%, X = 100%."))) + final("Option 4: 100"), SLIP("1", "2", "3", "5"))
X.q(5, "E", ["Arithmetic::Mixtures_and_Alligations"], "Medium", "Let the mixture be V.",
 steps(("Parts", p("Water V/3, A 5V/12, B V/4. The medium takes all the water and a ml of A.")),
       ("Ratio", p("(5V/12 − a) : V/4 = 7 : 9 gives a = 2V/9.")),
       ("200 ml", p("V/3 + 2V/9 = 5V/9 = 200, so V = 360 and water = 120 ml."))) + final("Option 5: 120 ml"), SLIP("1", "2", "3", "4"))
X.q(6, "E", ["Modern_Maths::Probability"], "Easy", "The centre must land at least 3 cm from every edge.",
 steps(("Region", p("A 4 × 4 square inside each 10 × 10 tile: 16/100 = 0.16."))) + final("Option 5: 0.16"), SLIP("1", "2", "3", "4"))
X.q(7, "D", ["Geometry::Mensuration"], "Medium", "Two perpendicular cuts through the centre.",
 steps(("New faces", p("Each quarter has two semicircular faces: 8 semicircles = 4 great circles = 4πr², the same as the sphere’s surface.")), ("Paint", p("2 + 2 = 4 litres."))) + final("Option 4: 4.0 liters"),
 SLIP("1", "2", "3", "5"))
X.q(8, "A", ["Arithmetic::Time_Speed_and_Distance"], "Medium", "The usual distance is 30V₁.",
 steps(("V₂", p("10V₁ walked; the other 20V₁ in 30 min: V₂ = (2/3)V₁.")), ("Average", p("30V₁ over 45 min = (2/3)V₁.")), ("Ratio", p("1 : 1."))) + final("Option 1: 1:1"),
 SLIP("2", "3", "4", "5"),
 q="Every day a person walks at a constant speed V₁ for 30 minutes. On a particular day, after walking for 10 minutes at V₁, he rested for 5 minutes. He finished the remaining distance of his regular walk at a constant speed V₂ in another 30 minutes. On that day, find the ratio of V₂ and his average speed (total distance covered / total time taken including resting time).")
X.q(9, "D", ["Geometry::Trigonometry"], "Easy", "The boats are at right angles from the lighthouse’s foot.",
 steps(("Distances", p(r"North boat: 300/tan 30° = \(300\sqrt3\). East boat: 300/tan 45° = 300.")), ("Between", p(r"\(\sqrt{270000 + 90000} = 600\) ft."))) + final("Option 4: 600 feet"),
 SLIP("1", "2", "3", "5"), opts=["300 feet", r"\(\tfrac{600}{\sqrt3}\) feet", r"\(\tfrac{300}{\sqrt3}\) feet", "600 feet", "None of the above"])
X.q(10, "C", ["Algebra::Quadratic_Equations"], "Medium", "Product 35: roots {5, 7} or {1, 35}.",
 steps(("{5, 7}", p("The third root is 29; the common root is 5 or 7.")), ("{1, 35}", p("The third root is 5.")), ("Always", p("5 is a root in every case."))) + final("Option 3"),
 [("1", "Only in some cases."), ("2", "Only in some cases."), ("4", "Only in some cases."), ("5", "C is always true.")])
X.q(11, "B", ["Number_System::Sequences"], "Medium", "Look at the gaps in minutes.",
 steps(("Gaps", p("8, 8, 13, 21, 34, 55 after 2:03: Fibonacci. Before 2:03 the gap should be 5, and before that 3.")), ("Missing", p("2:03 − 5 min = 1:58, and 1:58 − 3 min = 1:55."))) + final("Option 2: 1:58 pm"), SLIP("1", "3", "4", "5"))
X.q(12, "C", ["Arithmetic::Ratio_and_Proportion"], "Medium", "g girls, g + 30 boys; x girls join.",
 steps(("Ratio", p("5(g + 30) = 3(g + x), so x = (2g + 150)/3.")), ("Smallest", p("g must be a multiple of 3; g = 3 gives x = 52."))) + final("Option 3: 52"),
 [("1", "Not an integer case."), ("2", "Needs g = 1.5."), ("4", "Not the minimum."), ("5", "A solution exists.")])
X.q(13, "C", ["Geometry::Trigonometry"], "Hard", "Angles: B = 105°, C = 30°, A = 45°.",
 steps(("Sine rule", p(r"BC/sin 45° = CA/sin 105°, with BC = V₂T.")), ("Time", p(r"CA/V₂ = T · sin 105°/sin 45° ≈ 1.366T = \(0.5(\sqrt3 + 1)T\)."))) + final("Option 3"),
 SLIP("1", "2", "4", "5"),
 q="A girl travels along a straight line from A to B at a constant speed V₁ m/s for T seconds. Next, she travels from B to C along a straight line at a constant speed V₂ m/s for another T seconds. BC makes an angle of 105° with AB. If CA makes an angle of 30° with BC, how much time will she take to travel back from C to A at a constant speed V₂ m/s, along a straight line?",
 opts=[r"\(0.53(\sqrt3 - 1)T\)", "T", r"\(0.5(\sqrt3 + 1)T\)", r"\(\sqrt3\)", "None of the above"])
X.q(14, "E", ["LR::Venn_Diagrams"], "Medium", "Electives add up to twice the number of students.",
 steps(("Mandatory given", p("If 70 is the mandatory course, the electives total 140: 45 + 55 + 40, lowest 40.")),
       ("Mandatory not given", p("If 45, 55, 70 are electives, students = 85 and the lowest elective is 45.")), ("So", p("40 or 45."))) + final("Option 5"),
 [("1", "Not a case."), ("2", "One case only."), ("3", "Not a case."), ("4", "One case only.")])
X.q(15, "B", ["Number_System::Cyclicity"], "Medium", "Last digits repeat every 4 powers.",
 steps(("Reduce", p("63 ≡ 3 and 85 ≡ 1 (mod 4): we need X³ and Y to end in the same digit.")), ("Pairs", p("(2, 8), (3, 7), (7, 3), (8, 2): X + Y = 10 every time."))) + final("Option 2: 10"),
 SLIP("1", "3", "4", "5"),
 q=r"X and Y are the units digits of the numbers (408X) and (789Y), where X ≠ Y. The units digits of \((408X)^{63}\) and \((789Y)^{85}\) are the same. What can X + Y be?")
X.q(16, "E", ["Algebra::Modulus"], "Medium", "|x − 1| = 1 − x ≥ 2 for negative x.",
 steps(("Count", p("|y + 3| = 1 (y = −2, −4): |x − 1| from 2 to 5, i.e. x = −1 to −4: 8 pairs. |y + 3| = 2 (y = −1, −5): |x − 1| = 2, x = −1: 2 pairs. Total 10."))) + final("Option 5: 10"),
 SLIP("1", "2", "3", "4"), q=r"If \(2 \le |x - 1| \times |y + 3| \le 5\) and both x and y are negative integers, find the number of possible combinations of x and y.")
X.q(17, "B", ["Number_System::Sequences"], "Hard", "Four consecutive days in a month sum to 4k + 6, never a power of 2.",
 steps(("Month ends", p("Across a month boundary: 30 + 31 + 1 + 2 = 64 = 2⁶.")), ("Others", p("No other window gives a power of 2."))) + final("Option 2: 6"),
 SLIP("1", "3", "4", "5"), q=X.text(17).replace("can be expressed as where N", "can be expressed as 2ᴺ where N").replace("value(s) of N? 2N", "value(s) of N?"))
X.q(18, "D", ["Geometry::Mensuration"], "Medium", "Similar cones: CSA scales with the square of the slant.",
 steps(("Ratio", p(r"Small : whole = 1 : 3, so the small slant = 12/√3 = \(4\sqrt3\).")), ("Frustum", p(r"\(12 - 4\sqrt3\) cm."))) + final(r"Option 4"),
 SLIP("1", "2", "3", "5"), opts=[r"\(12 - \sqrt3\)", r"\(12 - 2\sqrt3\)", r"\(12 - 3\sqrt3\)", r"\(12 - 4\sqrt3\)", "None of the above"])
X.q(19, "C", ["Geometry::Circles"], "Hard", "Radii 2R and R√2; ∠AOB = 60° makes AB = 2R.",
 steps(("Small circle", p("A 2R chord in a circle of radius R√2 subtends 90° at its centre.")),
       ("Pieces", p(r"Overlap = big circle’s segment beyond AB \((\tfrac{2\pi}{3} - \sqrt3)R^2\) + the small circle on O’s side of AB \((2\pi - (\tfrac{\pi}{2} - 1))R^2\).")),
       ("Total", p(r"\((\tfrac{13\pi}{6} + 1 - \sqrt3)R^2\), confirmed numerically."))) + final("Option 3"),
 SLIP("1", "2", "4", "5"),
 q="Two circles with radius 2R and R√2 intersect each other at points A and B. The centres of both circles are on the same side of AB. O is the centre of the bigger circle and ∠AOB is 60°. Find the area of the common region between the two circles.",
 opts=[r"\((\sqrt3 - \pi - 1)R^2\)", r"\((\sqrt3 - \pi)R^2\)", r"\((\tfrac{13\pi}{6} + 1 - \sqrt3)R^2\)", r"\((\tfrac{13\pi}{6} - \sqrt3)R^2\)", "None of the above"])
X.q(20, "A", ["Number_System::Primes"], "Medium", "Six ages from 50 to 85 sum to 300–510.",
 steps(("I", p("The only prime square in 300–510 is 19² = 361: average 361/6.")), ("II", p("A spread says nothing about the total."))) + final("Option 1"),
 [("2", "II gives no total."), ("3", "II fails."), ("4", "I alone works."), ("5", "I suffices.")],
 q="A group of six friends noticed that the sum of their ages is the square of a prime number. What is the average age of the group?\n\nStatement I: All members are between 50 and 85 years of age.\n\nStatement II: The standard deviation of their ages is 4.6.", opts=DS)
X.q(21, "D", ["LR::Arrangements"], "Hard", "Total 55, so Harry 30 and Sunny 25 under I.",
 steps(("Alone", p("Each statement allows hands with card 2 on either side.")), ("Together", p("Checking all splits, only hands where Sunny holds card 2 satisfy both."))) + final("Option 4"),
 [("1", "I alone is ambiguous."), ("2", "II alone is ambiguous."), ("3", "Neither alone works."), ("5", "Together they suffice.")],
 q="Harry and Sunny have randomly picked 5 cards each from a pack of 10 cards numbered 1 to 10. Who has picked the card numbered 2?\n\nStatement I: The sum of Harry’s cards is 5 more than the sum of Sunny’s.\n\nStatement II: One has exactly four even-numbered cards, while the other has exactly four odd-numbered cards.", opts=DS)

HOCKEY = table(["Team", "P", "W", "L", "D", "GF", "GA"], [["A", "2", "2", "0", "0", "5", "1"], ["B", "2", "1", "0", "1", "5", "1"], ["C", "2", "1", "0", "1", "2", "0"],
                                                         ["D", "2", "0", "0", "2", "1", "1"], ["E", "2", "0", "2", "0", "1", "4"], ["F", "2", "0", "2", "0", "0", "7"]])
X.group("22-24", "A hockey table",
 context=X.G["22-24"]["text"].replace("[[IMG:p013_4]]", HOCKEY + "\n\nP = played, W = won, L = lost, D = drawn, GF = goals scored, GA = goals conceded.").replace("Ina match", "In a match").replace("none. then", "none, then"),
 directions="Answer the three questions that follow.",
 setsol=steps(("Results", p("A won twice; D drew twice; E and F lost twice. So A beat E and F, D drew with B and C, and B and C each beat one of E, F.")),
              ("Goals", p("C conceded none, so C–D was 0–0 and B–D 1–1. Six matches have been played: A–E, A–F, B–D, C–D and either B–E & C–F or B–F & C–E."))),
 concept=p("Fix the results from wins, losses and draws, then let the goal totals decide the scores."))
X.q(22, "E", ["LR::Arrangements"], "Medium", "List the played matches.",
 steps(("Unplayed", p("A–B and E–F are unplayed in every case."))) + final("Option 5"),
 [("1", "C–D was played."), ("2", "C–D was played."), ("3", "B–D was played."), ("4", "Both were played.")])
X.q(23, "B", ["LR::Arrangements"], "Hard", "Check against goal totals for the matches already played.",
 steps(("A–E 2–1", p("Then A–F 3–0 and the rest fits.")), ("Others", p("A–D and B–D 1–0 contradict the results so far; C–F 2–0 forces A–E 0–0."))) + final("Option 2"),
 [("1", "A hasn’t played D yet."), ("3", "B–D was 1–1."), ("4", "Breaks A’s totals."), ("5", "B works.")])
X.q(24, "A", ["LR::Arrangements"], "Hard", "A scored 5 in two wins.",
 steps(("A–F 4–0", p("Leaves A–E 1–? with A conceding 1: A–E 1–1, a draw, not a win. Impossible."))) + final("Option 1"),
 [("2", "Possible."), ("3", "It was 0–0."), ("4", "Possible."), ("5", "A is impossible.")])

def prof(name, t, f, pubs):
    return f"<b>{name}</b>\n\n" + table(["Year", "T %", "R %", "Fb", "Pubs"], [[str(2010 + i), str(t[i]), str(100 - t[i]), f"{f[i]:g}", str(pubs[i])] for i in range(8)])
PROFS = "\n\n".join([
    prof("Prof. Arithmetic", [90, 65, 35, 50, 70, 30, 50, 40], [8, 6.5, 5, 4, 6.5, 5, 8, 9], [3, 3, 0, 2, 5, 2, 3, 3]),
    prof("Prof. Algebra", [50, 55, 70, 50, 60, 70, 75, 60], [9.5, 8, 9, 6, 4.5, 5, 8, 7.5], [3, 3, 2, 2, 3, 3, 2, 3]),
    prof("Prof. Geometry", [50, 75, 65, 20, 65, 25, 75, 80], [7.5, 8, 8.5, 5.5, 7, 7.5, 5, 4.5], [2, 2, 3, 3, 2, 3, 1, 4]),
    prof("Prof. Calculus", [50, 55, 70, 40, 40, 45, 45, 60], [4.5, 6.5, 4, 7, 5.5, 9, 8.5, 8], [2, 4, 3, 3, 2, 3, 3, 2])])
X.group("25-27", "Four professors over eight years",
 context=("The data below show the performance of four professors across years, on four variables: the percentage of time spent on teaching and on research, "
          "feedback (on a scale of 10), and the number of publications. Assume that the cumulative time spent per year on research and teaching is the same for all four professors, "
          "and that each taught only one course of 90 classroom hours. (Values are read from the original charts.)\n\nT % = teaching time, R % = research time, Fb = feedback, Pubs = publications.\n\n" + PROFS),
 directions="Answer the three questions that follow.",
 concept=p("Turn each condition into a check on consecutive years, and count carefully across all four professors."))
X.q(25, "C", ["DI::Graphs_and_Charts"], "Medium", "Largest relative jump in feedback.",
 steps(("Candidates", p("Calculus 2012→13: 4 → 7, +75%. Arithmetic 2013→14: 4 → 6.5, +62.5%. Calculus 2014→15: 5.5 → 9, +64%. Algebra 2015→16: +60%."))) + final("Option 3"),
 [("1", "+62.5%."), ("2", "+60%."), ("4", "+64%."), ("5", "C is the largest.")])
X.q(26, "C", ["DI::Graphs_and_Charts"], "Medium", "Research falls (teaching rises) and feedback rises in the same year.",
 steps(("Count", p("Arithmetic 2013→14, 2015→16; Algebra 2011→12, 2014→15, 2015→16; Geometry 2010→11, 2013→14; Calculus 2010→11, 2014→15: 9."))) + final("Option 3: 9"),
 SLIP("1", "2", "4", "5"))
X.q(27, "A", ["DI::Graphs_and_Charts"], "Medium", "Total time per year is the same for all, so compare publications per research %.",
 steps(("2015–17", p("Arithmetic 8/180 ≈ 0.044; Algebra 8/95 ≈ 0.084; Geometry 8/120 ≈ 0.067; Calculus 8/150 ≈ 0.053."))) + final("Option 1: Professor Arithmetic"),
 [("2", "Most efficient."), ("3", "Middle."), ("4", "Second least."), ("5", "Equal totals make % comparable.")],
 opts=["Professor Arithmetic", "Professor Algebra", "Professor Geometry", "Professor Calculus", "Cannot be determined as research is expressed in percentage"])
