# -*- coding: utf-8 -*-
# Larp Tracker XAT Mock 1: Quantitative Ability & DI (Q1–36), Analytical Reasoning & Decision Making (Q37–60), Verbal & Logical Ability (Q61–91). Four options.
import re
from fmt import steps, final, table, p
from xatlib import Xat
import xlt1_figs as F

SCHEME = {"right": 1, "wrong": -0.25, "noNeg": [], "freeSkips": None, "name": "XAT-style", "exam": "XAT pacing",
          "rule": "<b>+1</b> for a correct answer and <b>−0.25</b> for a wrong one; an unanswered question scores 0",
          "mins": {"XQA": 60, "DM": 45, "VALR": 45}}
X = Xat(3201, "xlt1.json", key="XLT01", scheme=SCHEME)
SLIP = lambda *o: [(x, "Does not fit the conditions.") for x in o]
def fin(a, v=""): return final(f"Option {'ABCDE'.index(a) + 1}" + (f": {v}" if v else ""))
RC = p("Answer from what the passage says; eliminate options that overstate, import outside ideas or reverse the logic.")
CR = p("Find the conclusion and its evidence; the answer bridges or breaks the gap between them.")
PEOPLE = p("Prefer actions that address the real cause, are fair and proportionate, and keep people on board.")
AR = p("Build a grid of the categories and fill it clue by clue; check every option against the finished grid.")
def lst(t):
    t = re.sub(r"\s*\n\n\s*", " ", t)
    return re.sub(r"\s(?=\d\.\s)", "\n\n", t)

# ---------------- Section A: QA & DI ----------------
X.q(1, "D", ["Modern_Maths::Probability"], "Medium", "Each even roll adds 2 to (red − blue); each odd roll subtracts 1.",
 steps(("Condition", p("With k even rolls out of 4: red − blue = 2k − (4 − k) = 3k − 4 > 0 needs k ≥ 2.")), ("P", p("1 − P(k ≤ 1) = 1 − 5/16 = 11/16."))) + fin("D", "11/16"),
 SLIP("1", "2", "3"), opts=["1/2", "5/8", "4/7", "11/16"])
X.q(2, "D", ["Geometry::Circles"], "Hard", "Shaded = middle circle minus its two overlaps with the outer circles.",
 steps(("One overlap", p(r"Circles of radius r with centres r apart overlap in a lens of area \[\left(\tfrac{2\pi}{3} - \tfrac{\sqrt3}{2}\right) r^2\]")),
       ("Shaded", p(r"\[\pi r^2 - 2\left(\tfrac{2\pi}{3} - \tfrac{\sqrt3}{2}\right) r^2\] \[= \left(\sqrt3 - \tfrac{\pi}{3}\right) r^2\]"))) + fin("D"),
 SLIP("1", "2", "3"), q=X.text(2) + "\n\n" + F.LENS,
 opts=[r"\(\left(3\sqrt2 - \tfrac{\pi}{2}\right)r^2\)", r"\(\left(2\sqrt3 - \tfrac{\pi}{2}\right)r^2\)", r"\(\left(2 - \tfrac{\pi}{3}\right)r^2\)", r"\(\left(\sqrt3 - \tfrac{\pi}{3}\right)r^2\)"])
X.q(4, "B", ["Arithmetic::Miscellaneous"], "Medium", "Moving the first k of 80 to the back is a rotation by k.",
 steps(("Total shift", p("10 + 20 + … + 80 = 360 places; 360 mod 80 = 40.")), ("Player 5", p("Moves from 5th to 5 − 40 + 80 = 45th."))) + fin("B", "45th"), SLIP("1", "3", "4"),
 q=X.text(4).replace("numbered I through", "numbered 1 through"))
X.q(5, "B", ["LR::Arrangements"], "Medium", "White/Blue shirts pair only with White/Blue trousers.",
 steps(("Shirts", p("A Black, D Green; White and Blue shirts go to two of B, C, E, who must wear White/Blue trousers (swapped).")),
       ("Trousers", p("B and E can’t wear Blue trousers, so C wears Blue trousers and a White shirt. A can’t wear Black; D can’t wear Black or Green; working through leaves A in Green trousers."))) + fin("B", "Green, C"),
 SLIP("1", "3", "4"))
X.q(6, "B", ["Geometry::Coordinate_Geometry"], "Easy", "sin²θ + cos²θ = 1.",
 steps(("Eliminate", p("((x − 5)/20)² + ((y + 4)/10)² = 1: unequal axes.")), ("Shape", p("An ellipse."))) + fin("B"), SLIP("1", "3", "4"),
 q="Consider the parametric equations x = 20 sin θ + 5 and y = −10 cos θ − 4. Which of the following best describes the graph of these equations in the x-y plane?")
X.q(7, "C", ["Modern_Maths::Probability"], "Medium", "Before the draw: RRE, REE or EEE with probabilities ¼, ½, ¼.",
 steps(("Emerald drawn", p("¼·⅓ + ½·⅔ + ¼·1 = 1/12 + 4/12 + 3/12 = 8/12.")), ("Ruby left", p("Only from RRE or REE: (1 + 4)/8 = 5/8."))) + fin("C", "5/8"),
 SLIP("1", "2", "4"), opts=["5/7", "7/8", "5/8", "3/4"])
X.q(8, "A", ["Arithmetic::Miscellaneous"], "Easy", "Round up, multiply, round up again.",
 steps(("Steps", p("53 → 56 paise; × 12 = 672 paise; up to the next multiple of 25 = 675 paise = Rs 6.75."))) + fin("A", "6.75"), SLIP("2", "3", "4"))
X.q(9, "D", ["Algebra::Progressions"], "Medium", "1/(n² − 1) = ½[1/(n − 1) − 1/(n + 1)].",
 steps(("Telescope", p("Sum = ½(1 + ½ − 1/150 − 1/151) ≈ 0.743.")), ("Compare", p("149/300 ≈ 0.497, 151/300 ≈ 0.503, 226/300 ≈ 0.753: none."))) + fin("D"), SLIP("1", "2", "3"),
 q="If f(n) = 1/(n² − 1), find the sum f(2) + f(3) + f(4) + … + f(150).", opts=["149/300", "151/300", "226/300", "None of these"])
X.q(10, "A", ["LR::Puzzles"], "Medium", "Search pour sequences from (0, 0, 8).",
 steps(("Shortest", p("(0,0,8) → (0,5,3) → (3,2,3) → (0,2,6) → (2,0,6) → (2,5,1) → (3,4,1): 6 pours."))) + fin("A", "6"), SLIP("2", "3", "4"))
X.q(11, "B", ["Modern_Maths::Probability"], "Hard", "Chance of a quarrel at each place: pool 2/10, class 3/13, office 3/12, friends 3/8, uncle 0.",
 steps(("Bayes", p("Given a quarrel, P(pool) = 0.2 / (0.2 + 0.231 + 0.25 + 0.375) ≈ 0.19."))) + fin("B", "0.19"), SLIP("1", "3", "4"))
X.group("12-14", "Three cipher wheels",
 context="A cipher uses three concentric wheels, each with the 26 letters followed by the digits 0 to 9 around its rim, in the same order (… 7, 8, 9, A, B, C …). The plain letter is read on the middle wheel; the code letters are read alternately from the inner and outer wheels, starting with the inner wheel.",
 directions="Answer questions 12 to 14 based on the following information.", concept=p("Treat each rotation as a shift along the 36-symbol ring."))
X.q(12, "D", ["LR::Coding"], "Medium", "Inner wheel 2 right: each plain symbol is coded 2 places earlier; outer wheel 2 left: 2 places later.",
 steps(("APPLE", p("A (inner) → 8, P (outer) → R, P (inner) → N, L (outer) → N, E (inner) → C."))) + fin("D", "8RNNC"), SLIP("1", "2", "3"))
X.q(13, "B", ["LR::Coding"], "Easy", "Inner and outer wheels each take 36 positions.", steps(("Count", p("36 × 36 = 1,296 settings, minus the unshifted one: 1,295."))) + fin("B", "1295"), SLIP("1", "3", "4"))
X.q(14, "C", ["LR::Coding"], "Medium", "Try the shifts on H, C, 9 (inner) and O, J (outer).",
 steps(("Decode", p("Inner right: shift inner letters forward: H → I, C → D, 9 → A. Outer left: shift back: O → N, J → I.")), ("Word", p("INDIA."))) + fin("C"), SLIP("1", "2", "4"))
X.q(15, "D", ["Geometry::Quadrilaterals"], "Easy", "Remove four corner triangles.",
 steps(("Corners", p("Each corner triangle has legs ⅓ and ⅔ of the sides: area 1/9 of the rectangle.")), ("PQRS", p("1 − 4/9 = 5/9."))) + fin("D", "5/9"),
 SLIP("1", "2", "3"), q=X.text(15) + "\n\n" + F.RECT, opts=["2/5", "3/5", "4/9", "5/9"])
X.q(17, "D", ["Arithmetic::Miscellaneous"], "Easy", "Moments balance about the fulcrum.", steps(("Balance", p("X × 2.5 = 20 × 14.5, so X = 116."))) + fin("D", "116"),
 SLIP("1", "2", "3"), q=X.text(17) + "\n\n" + F.LEVER)
X.q(18, "C", ["Algebra::Equations"], "Medium", "x right, y wrong, z skipped.",
 steps(("Equations", p("x + y + z = 50 and 6x − 2y − z = 192 give 7x − y = 242.")), ("Least y", p("x = 35, y = 3, z = 12."))) + fin("C", "3"), SLIP("1", "2", "4"))
X.q(19, "D", ["Arithmetic::Miscellaneous"], "Medium", "Three bottles: 520 + 2 × 364 = 1,248 Baht; 416 each.",
 steps(("Paid", p("R 2 € = 92 Baht; M 4 € + 27 = 211; S the rest, 945.")), ("R owes S", p("416 − 92 = 324 Baht."))) + fin("D", "324"), SLIP("1", "2", "3"),
 q=X.text(19).replace("Bahts Euro", "Bahts and Euro"))
X.q(20, "A", ["Arithmetic::Percentages"], "Medium", "Tip between 10% and 15% of a bill below Rs 21.",
 steps(("Best", p("A bill of 14 with 16 paid: tip 2/14 ≈ 14.28%, the largest possible under 15%."))) + fin("A", "14.28%"), SLIP("2", "3", "4"))
X.q(21, "D", ["Number_System::Greatest_Integer"], "Easy", "[½ + k/100] is 1 once k ≥ 50, else 0.",
 steps(("Count", p("k = 50, …, 61: 12 terms."))) + fin("D", "12"), SLIP("1", "2", "3"),
 q=r"If [x] denotes the greatest integer less than or equal to x, then \[\left[\tfrac12 + \tfrac{1}{100}\right] + \left[\tfrac12 + \tfrac{2}{100}\right] + \cdots + \left[\tfrac12 + \tfrac{61}{100}\right] = \]")

HORSE = table(["Horse", "Points", "Horse", "Points"], [["A", "5", "F", "6"], ["B", "5", "G", "4"], ["C", "8", "H", "10"], ["D", "2", "I", "0"], ["E", "5", "", ""]])
X.group("22-24", "Five races, nine horses",
 context=X.G["22-24"]["text"].split("Horse A B")[0].replace("Direction for questions 22 to 24: - ", "") + "\n\n" + HORSE +
         "\n\nEach race has five horses. Race 1 has A to E; for each later race the leftmost horse drops out and the next one joins (Race 2: B–F, … Race 5: E–I). H is the only horse that scored in two consecutive races.",
 directions="Answer questions 22 to 24 based on the following information.",
 setsol=steps(("Results", table(["Race", "1st", "2nd", "3rd"], [["1", "A", "C", "E"], ["2", "B", "F", "D"], ["3", "C", "E or G", "G or E"], ["4", "H", "F", "D"], ["5", "H", "G or E", "E or G"]]))),
 concept=AR)
X.q(22, "D", ["LR::Arrangements"], "Hard", "Recompute with C = 6, E = 7.", steps(("Cases", p("Three outcomes fit; E comes second in 0 or 2 races."))) + fin("D", "At most 2 races"),
 [("1", "Never exactly one."), ("2", "Could be none."), ("3", "Could be two.")])
X.q(23, "D", ["LR::Arrangements"], "Medium", "Race 5: H wins; G and E take 2nd and 3rd in either order.", steps(("Ratio", p("3 : 1 or 1 : 3."))) + fin("D"), SLIP("1", "2", "3"))
X.q(24, "C", ["LR::Arrangements"], "Medium", "D’s 2 points come from two third places.", steps(("Races", p("Races 2 and 4: of the options, Race 4."))) + fin("C", "Race 4"), SLIP("1", "2", "4"))
X.q(25, "C", ["Number_System::Digits"], "Medium", "Check 100 to 200.", steps(("Count", p("Comparing each n with the sum of its digits’ cubes: 71 numbers."))) + fin("C", "71"), SLIP("1", "2", "4"))
X.q(26, "C", ["Number_System::Digits"], "Medium", "abcd: (a + c)/2 = b − 5 and (b + d)/2 = c + 2, a odd, d even, digits distinct.",
 steps(("Solve", p("Only 1856 works.")), ("Sum", p("1 + 8 + 5 + 6 = 20."))) + fin("C", "20"), SLIP("1", "2", "4"))
X.q(27, "B", ["Algebra::Equations"], "Medium", "The 10 pair sums add to 4 × (total).",
 steps(("Total", p("Sum of weighings 408 = 4T, T = 102.")), ("Lightest two", p("a + b = 35, a + c = 36; heaviest two d + e = 47, so c = 102 − 35 − 47 = 20.")), ("Lightest", p("a = 16."))) + fin("B", "16 Kg"),
 SLIP("1", "3", "4"))
X.q(28, "A", ["Arithmetic::Profit_and_Loss"], "Easy", "Take the old cost as 100.",
 steps(("Prices", p("Old SP 110; new SP 132 at 15% profit: cost 132/1.15 = 114.78.")), ("Increase", p("14.78%."))) + fin("A", "14.78%"), SLIP("2", "3", "4"),
 q=X.text(28).replace("ITC increased the selling price of their cigarette brand “Gold Leaf”", "A company increased the selling price of its cigarette brand").replace("the cigarette brand “Gold Leaf” ?", "the brand?"))
X.q(29, "B", ["Arithmetic::Mixtures"], "Easy", "Alcohol 4x, water x.",
 steps(("Replace", p("Removing 15 L takes 12 alcohol and 3 water; then (4x − 12) : (x + 12) = 1 : 4, so x = 4.")), ("Alcohol", p("16 litres."))) + fin("B", "16 liters"), SLIP("1", "3", "4"))
X.group("30-31", "Seventeen thieves", context=X.G["30-31"]["text"].replace("Directions for questions 30 and 31: Answer the questions based on the following information. ", ""),
 directions="Answer questions 30 and 31 based on the following information.",
 setsol=steps(("Conditions", p("N ≡ 3 (mod 17), N ≡ 10 (mod 16), N divisible by 15.")), ("Smallest", p("122 + 272k fits the first two; the first multiple of 15 is 3,930."))),
 concept=p("Combine remainders one modulus at a time (Chinese remainder idea)."))
X.q(30, "D", ["Number_System::Remainders"], "Medium", "See the set solution.", steps(("N", p("3,930."))) + fin("D", "3,930"), SLIP("1", "2", "3"))
X.q(31, "A", ["Number_System::Remainders"], "Easy", "16 thieves, 10 left over.", steps(("Share", p("(3,930 − 10)/16 = 245."))) + fin("A", "245"), SLIP("2", "3", "4"))

HOCKEY = table(["Team", "Total", "Avg"], [["A1", "28", "2.33"], ["A2", "0", "0"], ["A3", "10", "1"], ["A4", "0", "0"], ["A5", "16", "1.6"], ["A6", "6", "1.2"],
                                        ["B1", "−6", "−1.2"], ["B2", "26", "2.16"], ["B3", "6", "1.2"], ["B4", "12", "1.2"], ["B5", "4", "0.8"], ["B6", "14", "1.16"]])
X.group("32-35", "A hockey tournament", context=X.G["32-35"]["text"].split("The following table shows")[0].replace("Direction for questions 32 to 35: - ", "") +
         "The table shows each team’s points and average.\n\n" + HOCKEY + "\n\nAlso: the winner of the tournament won both its matches in the finals, and the six second-round teams together had 100 points after the second round.",
 directions="Answer the questions based on the following information.",
 setsol=steps(("Matches", p("Average = points ÷ matches: 5 matches for teams out in round 1, 10 for A3, A5, B4 (out in round 2) and 12 for the finalists A1, B2, B6.")),
              ("Finals", p("After round 2 the six had 106 − (final points) = 100, so the finals produced 6 points: winner 8, the others 2 and −4."))),
 concept=p("Use averages to recover how many matches each team played."))
X.q(32, "C", ["LR::Arrangements"], "Medium", "A2 and A4: 0 points in 5 matches.", steps(("Each", p("4w − 2l + 2t = 0 with w + l + t = 5 forces w = 1, t = 1, l = 3.")), ("Together", p("2 wins."))) + fin("C", "2"), SLIP("1", "2", "4"))
X.q(33, "A", ["LR::Arrangements"], "Medium", "Final points: 8, 2, −4.", steps(("Second runner-up", p("−4."))) + fin("A", "−4"), SLIP("2", "3", "4"))
X.q(36, "B", ["Geometry::Heights_and_Distances"], "Medium", "Climbing up a 15° slope, the angle between the tower and the slope is 75°.",
 steps(("Triangle", p("Angles: 75° at the foot, 30° at the man, so 75° at the top: isosceles.")), ("Height", p(r"AB = 80 sin 30° / sin 75° = 40(√6 − √2) ≈ 41.4 ft."))) + fin("B"),
 SLIP("1", "3", "4"), opts=["20(√6 − √2)", "40(√6 − √2)", "40(√6 + √2)", "None of these"])

# ---------------- Section B: AR & DM ----------------
X.group("37-40", "Four trucks", context=X.G["37-40"]["text"].replace("Direction for questions 37 to 40: - ", ""), directions="Answer questions 37 to 40.",
 setsol=steps(("Grid", table(["Company", "Driver · load · destination"], [["Chindio", "Sunil · shoes · Mumbai"], ["Spicy Jet", "Chandan · cosmetics · Delhi"], ["Go Fare", "Rohit · peanuts · Trivandrum"], ["Fare India", "Mohit · gadgets · Bangalore"]]))),
 concept=AR)
X.q(37, "A", ["LR::Arrangements"], "Easy", "From the grid.", steps(("Driver", p("Chandan."))) + fin("A"), SLIP("2", "3", "4"))
X.q(38, "B", ["LR::Arrangements"], "Easy", "From the grid.", steps(("Peanuts", p("Go Fare."))) + fin("B"), SLIP("1", "3", "4"))
X.q(39, "C", ["LR::Arrangements"], "Easy", "Sunil drives for Chindio.", steps(("Destination", p("Mumbai."))) + fin("C"), SLIP("1", "2", "4"))
X.q(40, "D", ["LR::Arrangements"], "Easy", "Chandan hauls cosmetics.", steps(("Destination", p("Delhi."))) + fin("D"), SLIP("1", "2", "3"))
X.group("41-44", "Four farmers", context=X.G["41-44"]["text"].replace("Direction for questions 41 to 44: - ", ""), directions="Answer questions 41 to 44.",
 setsol=steps(("Grid", table(["Farmer", "Day", "Field", "Crop"], [["Vinita", "Mon", "South", "Wheat"], ["Vasant", "Tue", "West", "Rye"], ["Vinay", "Wed", "North", "Corn"], ["Vimal", "Thu", "East", "Oats"]]))),
 concept=AR)
X.q(41, "A", ["LR::Arrangements"], "Easy", "Vasant planted rye.", steps(("Day", p("Tuesday."))) + fin("A"), SLIP("2", "3", "4"))
X.q(42, "B", ["LR::Arrangements"], "Easy", "Clue 5.", steps(("Crop", p("Oats."))) + fin("B"), SLIP("1", "3", "4"))
X.q(43, "C", ["LR::Arrangements"], "Easy", "From the grid.", steps(("South", p("Vinita."))) + fin("C"), SLIP("1", "2", "4"))
X.q(44, "D", ["LR::Arrangements"], "Easy", "Clue 3.", steps(("Crop", p("Wheat."))) + fin("D"), SLIP("1", "2", "3"))
X.group("45-46", "Exclusive soft-drink contracts in schools", context=X.G["45-46"]["text"].replace("Direction for questions 45 to 46: - Read the following case and choose the best alternative ", ""),
 directions="Read the case and answer questions 45 and 46.", concept=PEOPLE)
X.q(45, "B", ["DM::Policy"], "Medium", "Parents object to commercialisation and its messages to children.",
 steps(("Order", p("1 (cancel: removes the cause) > 3 (shows the money serves pupils) > 2 (limits logos) > 4 (more brands: more commercialisation)."))) + fin("B"),
 [("1", "4 would anger parents more."), ("3", "4 isn’t second."), ("4", "Cancelling has more impact than limiting.")], q=lst(X.text(45)))
X.q(46, "D", ["DM::Policy"], "Medium", "Which concern isn’t supported by the case?", steps(("Not concluded", p("Nothing links parents’ concern to fee reductions."))) + fin("D"),
 [("1", "Plausible."), ("2", "Plausible: brand loyalty."), ("3", "Stated.")])
X.group("47-49", "Offshoring to Bangalore", directions="Read the case and answer questions 47 to 49.", concept=p("Map each decision to the framework’s points before judging options."))
X.q(47, "C", ["DM::Strategy"], "Medium", "He weighed what to offshore (alternatives) using what he’d heard about India (information).",
 steps(("Points", p("Information and alternatives."))) + fin("C"), [("1", "People came later."), ("2", "No process was set."), ("4", "People weren’t central.")])
X.q(48, "C", ["DM::Strategy"], "Medium", "Closing means reframing the goal, using new information and his values.",
 steps(("Points", p("Framing, information and values."))) + fin("C"), [("1", "Misses information."), ("2", "Misses framing."), ("4", "Not about process.")])
X.q(49, "B", ["DM::Strategy"], "Hard", "His aim was cutting costs without losing control.",
 steps(("Order", p("2 (moving development: hardest, least aligned) < 4 (bonds are hard to enforce) < 3 (manageable) < 1 (easiest, aligned with cost saving)."))) + fin("B"),
 [("1", "Reverse order."), ("3", "2 is harder than 4."), ("4", "1 is easiest.")], q=lst(X.text(49)))
X.group("50-55", "A punch in the president’s office", directions="Read the case and answer questions 50 to 55.", concept=PEOPLE)
X.q(50, "A", ["DM::People_Management"], "Easy", "‘He could portray the management’s concern for the employees.’", steps(("Premise", p("Personal involvement builds goodwill."))) + fin("A"),
 [("2", "Reverses it."), ("3", "No history of collective action."), ("4", "Not suggested.")])
X.q(51, "B", ["DM::People_Management"], "Medium", "Night-shift supervisors got contracts without any meeting.", steps(("Cause", p("The night shift kept him from the discussion others had."))) + fin("B"),
 [("1", "Others accepted the process."), ("3", "Not the chairman."), ("4", "Family time isn’t the grievance.")])
X.q(52, "D", ["DM::People_Management"], "Medium", "Day-shift supervisors negotiated; night-shift ones didn’t.", steps(("Root", p("Inconsistent dealings."))) + fin("D"),
 [("1", "No evidence."), ("2", "Not the trigger."), ("3", "Not legalistic.")])
X.q(53, "D", ["DM::People_Management"], "Hard", "Fix the gap in process first.",
 steps(("Order", p("2 (a process for night-shift supervisors) > 3 (open door) > 1 (delegate) > 4 (postponing; rotation isn’t mentioned)."))) + fin("D"),
 [("1", "4 isn’t the best."), ("2", "4 isn’t the best."), ("3", "4 isn’t the best.")], q=lst(X.text(53)))
X.q(54, "D", ["DM::People_Management"], "Medium", "Who had a real stake in wage contracts?",
 steps(("Departments", p("Production (supervisor performance), Finance (cost) and Personnel (wage policy is their job)."))) + fin("D"),
 [("1", "Marketing is remote."), ("2", "Quality control is remote."), ("3", "Remote departments.")], q=lst(X.text(54)))
X.q(55, "D", ["DM::People_Management"], "Easy", "He punched an employee.", steps(("Lacking", p("Emotional stability under pressure."))) + fin("D"),
 [("1", "That is what he showed, not lacked."), ("2", "He was proactive."), ("3", "Not the main gap.")])
X.q(56, "C", ["LR::Critical_Reasoning"], "Medium", "Conclusion: birthplace raises life expectancy.",
 steps(("Weaken", p("If Hawaii’s longevity is genetic, children of Louisianans won’t inherit it by being born there."))) + fin("C"),
 [("1", "About moving adults, not children born there."), ("2", "A false allegation changes nothing."), ("4", "Consistent with the averages.")])
X.group("57-60", "A charity auction", context=X.G["57-60"]["text"].replace("Direction for questions 57 to 60: - ", "").replace(" 1. Sunita", "\n\n1. Sunita").replace(" 2. Mr.", "\n\n2. Mr. ").replace(" 3. Anita", "\n\n3. Anita").replace(" 4. The", "\n\n4. The").replace(" 5. Trinad", "\n\n5. Trinad").replace(" 6. Anita", "\n\n6. Anita"),
 directions="Answer questions 57 to 60.",
 setsol=steps(("Titles", p("‘Mr. Pandey’ is a man (Trinad or Mahesh) and ‘Ms. Shadu’ a woman (Sunita or Anita).")),
              ("Grid", table(["Name", "Item", "Rs"], [["Mahesh Pandey", "Music box", "1000"], ["Sunita Nagraj", "Victorian lamp", "750"], ["Anita Shadu", "Gold necklace", "500"], ["Trinad Shina", "Antique clock", "250"]]))),
 concept=AR)
X.q(57, "D", ["LR::Arrangements"], "Medium", "The most expensive item.", steps(("Winner", p("Pandey."))) + fin("D"), SLIP("1", "2", "3"))
X.q(58, "C", ["LR::Arrangements"], "Medium", "From the grid.", steps(("Nagraj", p("Sunita."))) + fin("C"), SLIP("1", "2", "4"))
X.q(59, "B", ["LR::Arrangements"], "Medium", "Anita’s necklace.", steps(("Price", p("Rs 500."))) + fin("B", "500"), SLIP("1", "3", "4"))
X.q(60, "A", ["LR::Arrangements"], "Medium", "From the grid.", steps(("Lamp", p("Sunita."))) + fin("A"), SLIP("2", "3", "4"))

# ---------------- Section C: Verbal ----------------
X.group("61-63", "Knowledge in every civilisation", context=X.G["61-63"]["text"].replace("Direction for questions 61 to 63: Fill up the blanks, numbered [61], [62] ..up to [63], in the passage below with the most appropriate word from the options given for each blank.\n\n", ""),
 directions="Fill each numbered blank with the most appropriate word.", concept=p("Read the whole sentence; the word must fit both meaning and collocation."))
X.q(61, "C", ["VA::Fill_in_the_Blanks"], "Medium", "Knowledge specific to each culture, held by ‘adepts’.", steps(("Word", p("esoteric."))) + fin("C"),
 [("1", "Digressive."), ("2", "Doesn’t imply specialised."), ("4", "Church-related.")], q="Blank [61]:", opts=["excursive", "elevated", "esoteric", "ecclesiastic"])
X.q(62, "D", ["VA::Fill_in_the_Blanks"], "Medium", "‘The ___ of truth and reality relied on’.", steps(("Word", p("canons (accepted standards)."))) + fin("D"),
 [("1", "‘Axioms of truth’ is awkward here."), ("2", "Lying."), ("3", "Plan.")], q="Blank [62]:", opts=["axioms", "mendacity", "schema", "canons"])
X.q(63, "B", ["VA::Fill_in_the_Blanks"], "Easy", "‘A matter of more ___ than material achievements.’", steps(("Word", p("consequence (importance)."))) + fin("B"),
 [("1", "Doesn’t fit."), ("3", "Doesn’t fit."), ("4", "Skill.")], q="Blank [63]:", opts=["conflict", "consequence", "dilemma", "adroitness"])
X.group("64-67", "The rhetoric of economics", context=X.G["64-67"]["text"].replace("DIRECTIONS for Questions 64 to 67: The passage given below is followed by a set of questions. Choose the most appropriate answer to each question.\n\n", ""),
 directions="Read the passage and answer questions 64 to 67.", concept=RC)
X.q(64, "D", ["VA::Reading_Comprehension"], "Medium", "Rhetoric = attention to the audience, to persuade.", steps(("Least", p("Army commands order rather than persuade."))) + fin("D"),
 [("1", "Persuasion."), ("2", "Persuasion."), ("3", "Persuading readers that characters breathe.")])
X.q(65, "C", ["VA::Reading_Comprehension"], "Easy", "Unfamiliar words, familiar habits underneath.", steps(("Meaning", p("C."))) + fin("C"),
 [("1", "They aren’t ‘Martians’."), ("2", "Not said."), ("4", "Too narrow.")])
X.q(66, "A", ["VA::Vocabulary"], "Easy", "Arcane: known only to a few.", steps(("Closest", p("Mysterious."))) + fin("A"), [("2", "Too strong."), ("3", "Treacherous."), ("4", "Old.")])
X.q(67, "C", ["VA::Reading_Comprehension"], "Medium", "Scientists too use the cunning of language to persuade.", steps(("Agree", p("Both views use rhetoric to persuade."))) + fin("C"),
 [("1", "No such claim."), ("2", "Rhetoric isn’t said to decide truth."), ("4", "The author says they do and needn’t stop.")])
X.q(68, "B", ["VA::Para_Jumble"], "Medium", "Big shift → first colonisation → later Asian contacts → isolated societies → Europe → ‘But’.",
 steps(("Order", p("D, B, E, F, C, A."))) + fin("B", "DBEFCA"), SLIP("1", "3", "4"),
 q="Arrange the sentences into a coherent paragraph.\n\nA. But those Norse visits had no discernible impact on Native American societies.\n\nB. The New World was initially colonized around or before 11000 BC by way of Alaska, the Bering Strait, and Siberia.\n\nC. As for contacts of New World people with Europe, the sole early ones involved the Norse who occupied Greenland in very small numbers between AD 986 and about 1500.\n\nD. The biggest population shift of modern times has been the colonization of the New World by Europeans, and the resulting conquest, numerical reduction, or complete disappearance of most groups of Native Americans (American Indians).\n\nE. Complex agricultural societies gradually arose in the Americas far to the south of that entry route, developing in complete isolation from the emerging complex societies of the Old World.\n\nF. After that initial colonization from Asia, the sole well-attested further contacts between the New World and Asia involved only hunter-gatherers living on opposite sides of the Bering Strait, plus an inferred transpacific voyage that introduced the sweet potato from South America to Polynesia.",
 opts=["BCAEFD", "DBEFCA", "DEBFCA", "BEFCAD"])
X.q(69, "A", ["VA::Para_Jumble"], "Medium", "Broad theme → ecological limits → examples → the puzzle.",
 steps(("Order", p("B, D, A, C, E."))) + fin("A", "BDACE"), SLIP("2", "3", "4"),
 q="Arrange the sentences into a coherent paragraph.\n\nA. For instance, neither farming nor herding developed in pre-historic times in North America’s Arctic, while the sole element of food production to arise in Eurasia’s Arctic was reindeer herding.\n\nB. Much of human history has consisted of unequal conflicts between the haves and the have-nots: between peoples with farmer power and those without it, or between those who acquired it at different times.\n\nC. Nor could food production spring up spontaneously in deserts — remote from sources of water for irrigation, such as central Australia and parts of the western United States.\n\nD. It should come as no surprise that food production never arose in large areas of the globe, for ecological reasons that still make it difficult or impossible there today.\n\nE. Instead, what cries out for explanation is the failure of food production to appear, until modern times, in some ecologically very suitable areas that are among the world’s richest centres of agriculture and herding today.",
 opts=["BDACE", "DABCE", "DEBAC", "BACDE"])
X.group("71-74", "Assumptions", directions="Read each argument and answer the question.", context="Each question gives a short argument.", concept=CR)
X.q(71, "A", ["LR::Critical_Reasoning"], "Medium", "Criticism ‘turned it into’ a failure.", steps(("Assumption", p("People stayed away because of critics who hadn’t seen it."))) + fin("A"),
 [("2", "Too general."), ("3", "A duty isn’t assumed."), ("4", "Contradicts ‘better than credited’.")])
X.q(72, "C", ["LR::Critical_Reasoning"], "Medium", "‘A fairy tale has come true.’", steps(("Assumption", p("Being in the movie will be a pleasant experience for the dog."))) + fin("C"),
 [("1", "Not needed."), ("2", "He already took the dog."), ("4", "Too strong.")])
X.q(73, "D", ["LR::Critical_Reasoning"], "Hard", "Web-based design isn’t a lone effort.", steps(("Assumption", p("Many people put the shared resources and data on the web."))) + fin("D"),
 [("1", "Restates the conclusion."), ("2", "Irrelevant."), ("3", "Irrelevant.")])
X.q(74, "D", ["LR::Critical_Reasoning"], "Medium", "Why make the shift?", steps(("Assumption", p("Facilitating learning will be more productive."))) + fin("D"),
 [("1", "Fear isn’t implied."), ("2", "Difference alone doesn’t justify the change."), ("3", "Too general.")])
X.group("75-77", "Realism in 20th-century philosophy", context=X.G["75-77"]["text"].replace("DIRECTIONS for Questions 75 to 77: The passage given below is followed by a set of questions. Choose the most appropriate answer to each question.\n\n", ""),
 directions="Read the passage and answer questions 75 to 77.", concept=RC)
X.q(75, "B", ["VA::Reading_Comprehension"], "Hard", "‘Two great movements: the phenomenological and the analytical.’", steps(("Answer", p("The phenomenological and the questioning (analytical)."))) + fin("B"),
 [("1", "An outcome."), ("3", "An outcome."), ("4", "An outcome.")])
X.q(76, "D", ["VA::Reading_Comprehension"], "Hard", "‘Efforts to cross this uncrossable boundary…’", steps(("Cause", p("Belief in the boundary that consciousness creates."))) + fin("D"),
 [("1", "A result."), ("2", "Not the cause."), ("3", "Not discussed.")])
X.q(77, "B", ["VA::Reading_Comprehension"], "Hard", "Magical elements are inserted without regard to integration.", steps(("Implies", p("Such devices flout logical integration."))) + fin("B"),
 [("1", "Too literal."), ("3", "Close but less precise."), ("4", "A principle, not the implication.")])
X.q(78, "A", ["VA::Grammar"], "Easy", "Backshift: have not been → had not been.", steps(("Correct", p("Option 1."))) + fin("A"),
 [("2", "‘hadn’t informed’ changes the meaning."), ("3", "‘has to be’ is wrong."), ("4", "‘she have’ is wrong.")])
X.q(79, "C", ["VA::Grammar"], "Medium", "Find the set that forms a correct sentence.",
 steps(("Correct", p("Analysts and columnists agree that such a war of retaliation would be a disaster which would wipe out the entire human race.")), ("Others", p("(a) needs ‘most readers’; (b) needs ‘between’; (d) has a stray phrase."))) + fin("C"),
 SLIP("1", "2", "4"), q="Only one of the four groups of jumbled phrases forms a grammatically correct sentence. Identify it.",
 opts=["almost readers / which produces novels / still prefer a conventional plot and simple style / regardless of the new modernization in literature / that often read like diaries of madmen",
       "with the power of his brush / he blurs / the distinctions among / and the skillfulness of his mind / high art and commercialization",
       "of retaliation would be a disaster / analysts and columnists / which would wipe out the entire human race / agree that such a war",
       "a group of little boys / but a well behaved and civilized group / Golding’s most famous novel concerns / that resorts to murder and savagery / without adult supervision"])
X.group("81-84", "Prophetic dreams", context=X.G["81-84"]["text"].replace("DIRECTIONS for Questions 81 to 84: The passage given below is followed by a set of questions. Choose the most appropriate answer to each question.\n\n", ""),
 directions="Read the passage and answer questions 81 to 84.", concept=RC)
X.q(81, "C", ["VA::Reading_Comprehension"], "Easy", "‘The ego-sense “I” is absent.’", steps(("Absent", p("Ego."))) + fin("C"), SLIP("1", "2", "4"))
X.q(82, "C", ["VA::Reading_Comprehension"], "Easy", "Most people dream about the day: the bulk of the bell curve.", steps(("Where", p("The centre."))) + fin("C"), SLIP("1", "2", "4"))
X.q(83, "D", ["VA::Reading_Comprehension"], "Easy", "All three are mentioned.", steps(("Answer", p("None of these."))) + fin("D"), SLIP("1", "2", "3"))
X.q(84, "B", ["VA::Reading_Comprehension"], "Easy", "Clairvoyance and a higher-dimensional continuum.", steps(("Tone", p("Awe."))) + fin("B"), SLIP("1", "3", "4"))
X.group("85-91", "Short arguments", directions="Read each passage and answer its question.", context="Each question gives a short passage.", concept=CR)
X.q(85, "A", ["LR::Critical_Reasoning"], "Hard", "George applies a group statistic (among cars brought for work) to one car.",
 steps(("Parallel", p("Applying the mayor’s vote share to one voter makes the same leap."))) + fin("A"),
 [("2", "Nash’s book is known to be history, so the error differs."), ("3", "Gambler’s fallacy."), ("4", "A different error.")])
X.q(86, "B", ["LR::Critical_Reasoning"], "Easy", "Wolves roam after prey.", steps(("Explain", p("A large, stable prey supply nearby removes the need to roam."))) + fin("B"),
 [("1", "Doesn’t explain staying put."), ("3", "History."), ("4", "Doesn’t explain the range.")])
X.q(87, "D", ["LR::Critical_Reasoning"], "Medium", "Each singer expressive → the choir expressive.", steps(("Flaw", p("Part-to-whole: a group needn’t share each member’s trait."))) + fin("D"),
 [("1", "He addresses the claim."), ("2", "Possible but less serious."), ("3", "Not the main flaw.")])
X.q(88, "D", ["LR::Critical_Reasoning"], "Medium", "If it is a retail outlet, it needs no licence.", steps(("Assumption", p("Retail shops need no special licence or variance."))) + fin("D"),
 [("1", "Not assumed."), ("2", "The definition counts games present, not running."), ("3", "Irrelevant.")])
X.q(89, "D", ["LR::Critical_Reasoning"], "Medium", "High earners’ loopholes cut their real rates below the poor’s.", steps(("Completion", p("The progressivity is more illusory than real."))) + fin("D"),
 [("1", "Not implied."), ("2", "Not implied."), ("3", "Not implied.")])
X.q(90, "C", ["LR::Critical_Reasoning"], "Easy", "‘Especially, the obsession with opinion polls.’", steps(("First step", p("Cut TV coverage of opinion polls."))) + fin("C"),
 [("1", "Not the stated cause."), ("2", "Spending isn’t discussed."), ("4", "Not television’s role.")])
X.q(91, "D", ["LR::Critical_Reasoning"], "Easy", "The paradox: limited government vs. regulating private morality.", steps(("Completion", p("A bigger government role in private sexual behaviour."))) + fin("D"),
 [("1", "Not government action."), ("2", "Family, not government."), ("3", "Weaker than D.")])
