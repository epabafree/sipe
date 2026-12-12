# -*- coding: utf-8 -*-
# Cope Launcher XAT Mock 1: Data Interpretation & Quantitative Ability (Q59–101).
# Verbal (Q1–34) and Analytical Reasoning & Decision Making (Q35–58): xcl1_valr.py, xcl1_dm.py.
from fmt import steps, final, trap, table, p
from xatlib import Xat
import xcl1_figs as F

SCHEME = {"right": 1, "wrong": -0.25, "noNeg": [], "freeSkips": None, "name": "Marks as printed", "exam": "XAT pacing (2011 pattern)",
          "rule": "Each question carries the marks printed on it (1 to 3). A correct answer earns them; a wrong answer loses a quarter of them; an unanswered question scores 0",
          "mins": {"VALR": 40, "DM": 40, "XQA": 40}}
X = Xat(3101, "xcl1.json", key="XCL01", scheme=SCHEME)
SLIP = lambda *o: [(x, "Does not fit the conditions.") for x in o]
def fin(a, v=""): return final(f"Option {'ABCDE'.index(a) + 1}" + (f": {v}" if v else ""))
DS = ["Statement I alone is sufficient to answer the question.", "Statement II alone is sufficient to answer the question.",
      "Statements I and II together are sufficient, but neither alone is sufficient.", "Either statement I or statement II alone is sufficient.",
      "Neither statement I nor statement II is necessary to answer the question."]

X.q(59, "C", ["Modern_Maths::Probability"], "Medium", "Choose the 4 misplaced letters, then count their derangements.",
 steps(("Choose", p(r"Pick the 4 letters that go wrong: \(^{501}C_4\) ways; the other 497 are in their own envelopes.")),
       ("Derange", p(r"4 letters with none in its own envelope: \(D_4 = 4!\left(1 - 1 + \tfrac{1}{2} - \tfrac{1}{6} + \tfrac{1}{24}\right) = 9\).")),
       ("Probability", p(r"\[\frac{^{501}C_4 \times 9}{501!}\]"))) + fin("C"),
 [("1", "12 is not D₄."), ("2", "10 is not D₄."), ("4", "18 double-counts."), ("5", "C is correct.")],
 opts=[r"\(\dfrac{^{501}C_4 \times 12}{501!}\)", r"\(\dfrac{^{501}C_4 \times 10}{501!}\)", r"\(\dfrac{^{501}C_4 \times 9}{501!}\)", r"\(\dfrac{^{501}C_4 \times 18}{501!}\)", "None of these"])

BASES = table(["Base, mode", "Area", "Jets lost"],
              [["Jambala, attack", "8.33%", "33.33%"], ["Jambala, defence", "10.00%", "25.00%"], ["Dagra, attack", "4.00%", "25.00%"], ["Dagra, defence", "12.50%", "8.33%"]])
X.group("60-62", "Two air bases at war",
 context=("The Air Force of a country called Ladakabad maintains two air bases – one at Jambala and the other at Dagra. Each squadron at either air base consists of 12 fighter jets and it embarks on an operation only at full strength. "
          "During a war an air base can be used in any of the two modes – Attack Mode or Defence Mode. In Attack Mode a squadron can fly over enemy territory continuously for 8 hours while in Defence mode a squadron can fly over its own territory continuously for 12 hours. "
          "After flying continuously for 8/12 hours (called a flight) a squadron takes replenishment for fighter jets lost during the combat.\n\n"
          "The table shows observations made during a war between Ladakabad and its neighbour Jhagdalupur in 2010. “Covered Area” under Attack Mode is the percentage of Jhagdalupur’s territory attacked by one squadron during its flight; under Defence Mode it is the percentage of Ladakabad’s territory defended by one squadron during its flight. "
          "“Fighter jets lost” is the percentage of a squadron’s jets lost per flight.\n\n" + BASES + "\n\nArea = percentage territory covered per squadron per flight; jets lost = percentage of a squadron’s jets lost per flight."),
 directions="Answer questions 60 to 62 based on the following information.",
 setsol=steps(("Per flight", p("Jambala attack: 12 squadrons cover 100%, losing 4 jets each. Jambala defence: 10 squadrons, 3 jets each. Dagra attack: 25 squadrons, 3 jets each. Dagra defence: 8 squadrons, 1 jet each.")),
              ("Cost of full cover", table(["Mode", "Jets lost", "Flight"], [["Jambala attack", "48", "8 h"], ["Jambala defence", "30", "12 h"], ["Dagra attack", "75", "8 h"], ["Dagra defence", "8", "12 h"]]))),
 concept=p("Convert percentages to whole squadrons and whole jets first; a base works in one mode at a time."))
X.q(60, "E", ["DI::Data_Tables"], "Hard", "One base attacks and the other defends; compare the two pairings over 24 hours.",
 steps(("Jambala attacks, Dagra defends", p("3 attack flights × 48 + 2 defence flights × 8 = 144 + 16 = 160.")),
       ("Dagra attacks, Jambala defends", p("3 × 75 + 2 × 30 = 285.")), ("Least", p("160."))) + fin("E", "160"),
 [("1", "Attack losses alone."), ("2", "Not reachable."), ("3", "Not reachable."), ("4", "Not reachable.")])
X.q(61, "B", ["DI::Data_Tables"], "Medium", "Five Jambala squadrons cover 50%; Dagra covers the other half.",
 steps(("Squadrons", p("5 × 10% = 50%; the other 50% needs 50 ÷ 12.5 = 4 Dagra squadrons.")), ("Per 12 h", p("5 × 3 + 4 × 1 = 19 jets.")), ("48 h", p("4 flights: 76."))) + fin("B", "76"),
 SLIP("1", "3", "4", "5"))
X.q(62, "A", ["DI::Data_Tables"], "Medium", "Each defence flight needs 10 full squadrons (120 jets) and loses 30 jets.",
 steps(("Jets", p("30 squadrons = 360 jets. After n flights 360 − 30n jets remain; a flight needs 120.")), ("Flights", p("360 − 30n ≥ 120 allows n up to 8 before the next one, so 9 flights.")),
       ("Hours", p("9 × 12 = 108."))) + fin("A", "108 hours"), SLIP("2", "3", "4", "5"))
X.q(63, "C", ["Number_System::Digits"], "Medium", "n minus its digit sum is always a multiple of 9.",
 steps(("Blocks", p("Within a block of ten (e.g. 290–299) n − S(n) is constant, since adding 1 to n adds 1 to the digit sum.")),
       ("Values", p("280s give 270, 290s give 279, 300s give 297, 310s give 306. So only 290–309 land between 275 and 300.")), ("Count", p("20 numbers."))) + fin("C", "20"),
 SLIP("1", "2", "4", "5"))
X.q(64, "D", ["Number_System::Bases"], "Medium", "The odometer counts with 11 symbols: 0 1 2 3 4 δ 5 6 7 8 9.",
 steps(("Base 11", p("δ stands for 5, and printed 5–9 for 6–10.")), ("Convert", p(r"\[9\delta5_{11} = 10 \times 121 + 5 \times 11 + 6\] \[= 1271\]"))) + fin("D", "1271 km"),
 SLIP("1", "2", "3", "5"))
X.q(65, "E", ["Modern_Maths::Permutations_and_Combinations"], "Medium", "Sequences of 1s and 2s with sum n: Fibonacci numbers.",
 steps(("Counts", p("c₁ = 1, c₂ = 2, cₙ = cₙ₋₁ + cₙ₋₂: 1, 2, 3, 5, 8, 13, 21, 34, 55.")), ("Worst case", p("Try every sequence at every level: 142."))) + fin("E", "142"),
 [("1", "Level 9 only."), ("2", "Not a total."), ("3", "2⁹ counts every digit string."), ("4", "2⁸.")])
X.q(66, "E", ["Modern_Maths::Probability"], "Easy", "He survives only if all three are among the four harmless beggars.",
 steps(("Alive", p(r"\(\dfrac{^4C_3}{^7C_3} = \dfrac{4}{35}\).")), ("Dead", p("1 − 4/35 = 31/35."))) + fin("E", "31/35"), SLIP("1", "2", "3", "4"),
 opts=["4/35", "7/35", "9/35", "18/35", "31/35"])

X.group("67-69", "Newspaper readers of Andher Nagri",
 context=("In Andher Nagri, only three different newspapers – HT, ET and Hindu – are in circulation. The bar chart shows the reading pattern of women and men in 2009 (as a percentage of each).\n\n"
          "A: read HT only. B: read ET only. C: read Hindu only. D: read HT and ET both. E: read HT and Hindu both. F: read ET and Hindu both. G: read all three.\n\n" + F.PAPERS +
          "\n\nIn 2009, all the people living in Andher Nagri read newspaper(s) and nobody bought two copies of the same newspaper."),
 directions="Answer questions 67 to 69 based on the following information.",
 setsol=steps(("Reading the bars", p("The bars only add to 100% if D, E and F include those who read all three. So ‘exactly these two’ = D, E or F minus G.")),
              ("Regions", table(["Region", "Women", "Men"], [["HT only", "40", "20"], ["ET only", "15", "25"], ["Hindu only", "12", "20"], ["HT & ET only", "5", "14"], ["HT & Hindu only", "13", "7"], ["ET & Hindu only", "5", "9"], ["All three", "10", "5"]]))),
 concept=p("When category percentages overshoot 100%, look for overlapping categories and subtract the shared part."))
X.q(67, "C", ["DI::Graphs_and_Charts"], "Medium", "Women reading at least two = 5 + 13 + 5 + 10 = 33%.",
 steps(("Women", p("33% of 1,000 = 330, so men reading all three = 660.")), ("Men", p("660 is 5% of men: 13,200 men.")), ("At most two", p("95% of 13,200 = 12,540."))) + fin("C", "12,540"),
 [("1", "Wrong base."), ("2", "Wrong base."), ("4", "Uses 63% for women."), ("5", "C fits.")])
X.q(68, "A", ["DI::Graphs_and_Charts"], "Medium", "After the ban everyone reads HT, ET or both.",
 steps(("Men", p("HT only becomes 20 + 7 + 8 = 35% (8 = 40% of the 20 Hindu-only), so ET readers = 100 − 35 = 65% of 20,000 = 13,000.")),
       ("Women", p("HT only becomes 40 + 13 + 6 = 59%, so ET readers = 41% of 15,000 = 6,150.")), ("Total", p("19,150."))) + fin("A", "19,150"),
 SLIP("2", "3", "4", "5"))
X.q(69, "A", ["DI::Graphs_and_Charts"], "Hard", "In 2009 men reading HT = 46%, ET = 53% of 10,000.",
 steps(("Growth", p("HT: 4,600 × 1.3 = 5,980 (+1,380). ET: 5,300 × 1.2 = 6,360 (+1,060).")), ("New men", p("2,500 new men; at most 1,380 + 1,060 = 2,440 of them read anything (one paper each).")),
       ("Non-readers", p("At least 60."))) + fin("A", "60"), SLIP("2", "3", "4", "5"))
X.q(70, "B", ["Algebra::Equations"], "Hard", "Use x + y + z = 2 to factor each denominator.",
 steps(("Factor", p(r"\[xy + 2z = xy + (x + y + z)z\] \[= (z + x)(z + y),\] and similarly for the others.")),
       ("Add", p(r"\[S = \frac{2(x + y + z)}{(x + y)(y + z)(z + x)}\] \[= \frac{4}{(2 - x)(2 - y)(2 - z)}\]")),
       ("Expand", p(r"\(xy + yz + zx = \tfrac{1}{2}(4 - 16) = -6\), so \[(2-x)(2-y)(2-z)\] \[= 8 - 8 - 12 - 1 = -13.\]")), ("Value", p("S = −4/13."))) + fin("B", "−4/13"),
 SLIP("1", "3", "4", "5"), q=r"x, y and z are real numbers. If xyz = 1, x + y + z = 2 and x² + y² + z² = 16, then what is the value of \[\frac{1}{xy + 2z} + \frac{1}{yz + 2x}\] \[+ \frac{1}{xz + 2y}\,?\]",
 opts=["10", "−4/13", "0", "−1", "2/7"])
X.q(71, "C", ["Geometry::Circles"], "Medium", "With BD a diameter, angles A and C are right angles.",
 steps(("I alone", p("BD = 90 gives AD = √(90² − 72²) = 54, but BC and CD are unknown.")), ("II alone", p("CD = 45√2 alone fixes nothing.")),
       ("Together", p("BC = √(90² − 4050) = 45√2 too; Ptolemy AC × BD = AB × CD + AD × BC gives AC."))) + fin("C"),
 [("1", "BC, CD unknown."), ("2", "No size of circle."), ("4", "Neither works alone."), ("5", "Both are needed.")],
 q="Let ABCD be a cyclic quadrilateral such that one of its diagonals is a diameter of the circle. If AB = 72 cm, find the diagonal which is not the diameter.\n\nI. The radius of the circle is 45 cm.\n\nII. The side opposite to AB is 45√2 cm long.", opts=DS)

X.group("72-74", "Mr Moneywaala’s shares",
 context=X.G["72-74"]["text"].replace("was 15 4 times", "was 15/4 times"),
 directions="Answer questions 72 to 74 based on the following information.",
 setsol=steps(("Totals", p("Let y = the both-companies son’s shares. Only-A pair = 4y/15, only-B pair = 4y, total = 79y/15.")),
              ("Bounds", p("Each son ≥ 144, so 4y/15 ≥ 288 and y ≥ 1,080, total ≥ 5,688. Each son ≥ 2.5% of the total, so 144 ≥ total/40 and total ≤ 5,760.")),
              ("Fix", p("The total is a multiple of 79 in 5,688–5,760: only 5,688, so y = 1,080, only-A sons 144 + 144, only-B 184 + 4,136."))),
 concept=p("Turn ‘no one below the minimum’ into an inequality on each block; integrality often leaves one value."))
X.q(72, "A", ["Arithmetic::Ratio_and_Proportion"], "Medium", "The only-A pair holds exactly 288 shares.",
 steps(("Pawan", p("The only-A sons hold 144 each; Sagar (184) can’t be one of them, and the both-son holds 1,080. So Pawan got Company A shares."))) + fin("A", "Company A"),
 SLIP("2", "3", "4", "5"))
X.q(73, "D", ["Arithmetic::Ratio_and_Proportion"], "Medium", "Total = 79y/15 with y = 1,080.", steps(("Total", p("5,688."))) + fin("D", "5,688"), SLIP("1", "2", "3", "5"))
X.q(74, "C", ["Arithmetic::Ratio_and_Proportion"], "Easy", "y from the bounds.", steps(("Both", p("1,080."))) + fin("C", "1,080"), SLIP("1", "2", "4", "5"))

PROV = ["Wodafone", "Cheeers", "Slice", "Airkel", "Ideas"]
_T = {"rent": [250, 300, 275, 350, 325], "lfs": [1200, 1800, 1600, 2400, 1800], "lps": [0.8, 1, 0.8, 1.25, 1], "sf": [45, 30, 50, 45, 30], "sc": [1.5, 1.75, 2, 1.5, 1.2],
      "if": [15, 20, 20, 30, 15], "ic": [6.25, 8, 6.75, 7.5, 6], "sl": [1, 0.8, 0.5, 0.5, 1], "sn": [1.5, 2, 1.5, 1.75, 1], "si": [5, 5, 4, 5, 5.75], "ro": [2.5, 2.25, 2.75, 2.5, 2.25], "ad": [30, 45, 30, 45, 40]}
g = lambda *ks: [[PROV[i]] + [f"{_T[k][i]:g}" for k in ks] for i in range(5)]
TAR1 = table(["Plan", "Rent", "Free s", "p/s"], g("rent", "lfs", "lps"))
TAR2 = table(["Plan", "STD free", "STD"], g("sf", "sc")) + table(["Plan", "ISD free", "ISD"], g("if", "ic"))
TAR3 = table(["Plan", "Local", "Natl.", "Intl."], g("sl", "sn", "si"))
TAR4 = table(["Plan", "Roaming", "Add-on"], g("ro", "ad"))
X.group("75-78", "Five post-paid mobile plans",
 context=("The tables show the post-paid tariff plans of five telecom service providers – Wodafone, Cheeers, Slice, Airkel and Ideas. Charges are in rupees unless marked p (paise); free usage comes first and the charges apply beyond it.\n\n"
          + "<b>Rental and local calls</b> (rental in rupees; free local seconds; then paise per second)" + TAR1 + "<b>STD and ISD calls</b> (free minutes, then rupees per minute)" + TAR2
          + "<b>SMS</b> (rupees per SMS)" + TAR3 + "<b>Roaming and add-ons</b> (rupees per outgoing roaming minute; rupees per add-on service)" + TAR4 + "\n\n"
          "Service tax of 13.5% applies on the sum of all the other charges for every provider. Roaming rates apply only to outgoing calls; incoming calls on roaming are free. Free seconds/minutes cannot be used while roaming. "
          "A plan can be activated only on the first day of a month and terminated only on the last day of a month."),
 directions="Answer questions 75 to 78 based on the following information.",
 concept=p("Bill = rental + (usage beyond the free allowance × rate) + SMS + roaming + add-ons, then add tax on the whole."))
X.q(75, "D", ["DI::Data_Tables"], "Easy", "Airkel: 2,400 free seconds and 45 free STD minutes.",
 steps(("Charges", p("Local: 7,200 − 2,400 = 4,800 s × 1.25p = 60. STD: 48 × 1.5 = 72. Roaming: 40 × 2.5 = 100. SMS: 100 × 0.5 = 50. Rental 350.")),
       ("Bill", p("632 × 1.135 = Rs 717.32."))) + fin("D", "Rs. 717.32"), SLIP("1", "2", "3", "5"))
X.q(76, "D", ["DI::Data_Tables"], "Medium", "Work out each bill.",
 steps(("Slice", p("275 + 50 × 2 + 80 × 6.75 + 2,000 s × 0.8p + 120 × 0.5 = 991; with tax 1,124.79, within the range.")),
       ("Others", p("Cheeers 1,211.61; Wodafone 1,339.75; Ideas 1,203.10; Airkel 964.75: all outside."))) + fin("D"),
 [("1", "Rs 1,211.61."), ("2", "Rs 1,339.75."), ("3", "Rs 1,203.10."), ("5", "Rs 964.75.")])
X.q(77, "B", ["DI::Data_Tables"], "Hard", "Recompute every bill with 10% tax.",
 steps(("Bills", table(["Plan", "Bill", "Saving"], [["Cheeers", "1,904.65", "–"], ["Wodafone", "1,636.80", "267.85"], ["Slice", "1,582.41", "322.25"], ["Airkel", "1,699.50", "205.15"], ["Ideas", "1,718.20", "186.45"]])),
       ("False", p("Ideas saves 186.45, not 129.50."))) + fin("B"),
 [("1", "True."), ("3", "True."), ("4", "True."), ("5", "True: Cheeers is the dearest.")])
X.q(78, "C", ["DI::Data_Tables"], "Hard", "Local calls are cheapest on Slice; STD second-cheapest on Airkel; SMS cheapest on Slice and Airkel.",
 steps(("Roles", p("Keep local calls on Slice. Put STD on Airkel (1.5/min, 45 free) rather than Ideas, whose SMS cost Re 1 each.")),
       ("Third line", p("For the remaining SMSs, Slice is as cheap as Airkel per SMS with a lower rental.")), ("Check", p("Optimising every option, Slice + Airkel is cheapest (about Rs 8,750 before tax at typical usage)."))) + fin("C"),
 [("1", "STD on Slice costs Rs 2/min."), ("2", "Rs 1 SMSs."), ("4", "Two high rentals."), ("5", "Ideas’ SMSs are costly.")])
X.q(79, "D", ["Number_System::Digits"], "Easy", "EEE = 111E = 3 × 37 × E, and 74 = 2 × 37.",
 steps(("Reduce", p("2 × AB = 3E. AB ≥ 10 needs 3E ≥ 20, and E must be even: E = 8, AB = 12.")), ("Check", p("12 × 74 = 888; digits 1, 2, 8 are distinct."))) + fin("D", "8"),
 SLIP("1", "2", "3", "5"))
X.q(80, "E", ["Geometry::Circles"], "Medium", "Tangent lengths from B are equal: BC = BA = BD.",
 steps(("CD", p(r"Direct common tangent: \(CD = 2\sqrt{12 \times 3} = 12\).")), ("AB", p("B is the midpoint of CD, so AB = 6 cm."))) + fin("E", "6 cm"), SLIP("1", "2", "3", "4"),
 q=X.text(80).replace("B C D A C 1 C 2", "").strip() + "\n\n" + F.CIRCLES)
X.q(81, "C", ["LR::Venn_Diagrams"], "Medium", "291 students took part; work from Debate.",
 steps(("Debate", p("Let Dance–Debate only = Debate–Drama only = d, Debate only = d − 1: 3d + 9 = 201, d = 64.")),
       ("Rest", p("Let Dance–Drama only = x, Drama only = 3x, Dance only = u: u + 4x = 291 − 201 = 90.")), ("Gap", p("Dance − Drama = (u + x) − 4x = 27, so u = 27 + 3x; then x = 9, u = 54.")),
       ("Dance", p("54 + 64 + 9 + 10 = 137."))) + fin("C", "137"), SLIP("1", "2", "4", "5"))
X.q(82, "D", ["Modern_Maths::Probability"], "Hard", "India must win 4, 5, 6 or 7 of 7.",
 steps(("Sum", p(r"\[P = \sum_{k=4}^{7} \binom{7}{k} \frac{5^k\, 4^{7-k}}{9^7}\]")),
       ("Factor", p(r"Take out \(5^4\): \[35 \cdot 64 + 21 \cdot 80 + 7 \cdot 100 + 125\] \[= 4745\]")), ("Answer", p(r"\(4745 \times \dfrac{5^4}{9^7}\)."))) + fin("D"),
 SLIP("1", "2", "3", "5"), q=X.text(82).replace("is 5 9 .", "is 5/9."),
 opts=[r"\(4745 \times \dfrac{5^6}{9^7}\)", r"\(949 \times \dfrac{5^4}{9^7}\)", r"\(949 \times \dfrac{5^6}{9^7}\)", r"\(4745 \times \dfrac{5^4}{9^7}\)", "None of these"])
X.q(83, "D", ["Geometry::Triangles"], "Medium", "AA′ is the axis of symmetry, so D is the midpoint of BC.",
 steps(("Angles", p("∠DA′C = 30° (half of 60°) and ∠DAC = half the apex angle, strictly between 0° and 90°.")), ("Range", p("The sum lies strictly between 30° and 120°: 120° is impossible."))) + fin("D", "120°"),
 [("1", "Apex 90°."), ("2", "Apex 60°."), ("3", "Apex 120°."), ("5", "Only D fails.")],
 q="In an isosceles triangle ABC, AB = AC. An equilateral triangle A′BC is drawn such that the line joining A and A′ cuts side BC at point D. Which of the following cannot be the sum of the measures of ∠DAC and ∠DA′C?")
X.q(84, "E", ["Number_System::Equations"], "Easy", "Find integers a + b + c = 10 with 1/a + 1/b + 1/c = 1.",
 steps(("Solutions", p("(2, 4, 4) in some order only.")), ("Difference", p("Moti − Sumit is 0 or 2."))) + fin("E"), [("1", "Possible, but so is 0."), ("2", "Not possible."), ("3", "Possible, but so is 2."), ("4", "Not possible.")])

X.group("85-88", "Revenue, profit and raw material",
 context=("The line graphs show the revenue generated (Rs crore), profit (as a percentage of net expenditure) and expenditure on raw material (as a percentage of net expenditure) for a company, January to June 2011.\n\n"
          + F.REV + "\n\n" + F.PCT + "\n\nNote: Revenue generated = Net expenditure + Profit."),
 directions="Answer questions 85 to 88 based on the following information.",
 setsol=steps(("Net expenditure", p("Revenue ÷ (1 + profit %).")),
              ("Table", table(["", "Net exp.", "Profit", "Raw", "Other"], [["Jan", "320", "32", "83.2", "236.8"], ["Feb", "400", "72", "128", "272"], ["Mar", "540", "27", "97.2", "442.8"],
                                                                                 ["Apr", "475", "38", "76", "399"], ["May", "325", "78", "78", "247"], ["Jun", "550", "77", "209", "341"]]))),
 concept=p("Undo a percentage-of-cost figure by dividing revenue by (1 + profit %); everything else follows from net expenditure."))
X.q(85, "E", ["DI::Graphs_and_Charts"], "Medium", "Changes in net expenditure month on month.",
 steps(("Changes", p("Feb 25%, Mar 35%, Apr −12%, May −31.6%, Jun +69.2%."))) + fin("E", "June"), SLIP("1", "2", "3", "4"))
X.q(86, "C", ["DI::Graphs_and_Charts"], "Easy", "Other = net expenditure × (1 − raw %).", steps(("Max", p("March: 540 × 0.82 = 442.8."))) + fin("C", "442.8"), SLIP("1", "2", "4", "5"))
X.q(87, "A", ["DI::Graphs_and_Charts"], "Easy", "Raw material = net expenditure × raw %.", steps(("Average", p("(83.2 + 128 + 97.2 + 76 + 78 + 209) ÷ 6 = 671.4 ÷ 6 = 111.9."))) + fin("A", "111.9"), SLIP("2", "3", "4", "5"))
X.q(88, "C", ["DI::Graphs_and_Charts"], "Medium", "Profit = revenue − net expenditure.",
 steps(("Profits", p("32, 72, 27, 38, 78, 77.")), ("More than doubled", p("February (+125%) and May (+105%)."))) + fin("C", "2"), SLIP("1", "2", "4", "5"))
X.q(89, "C", ["Number_System::Divisibility"], "Medium", "A = n(n + 1)(2n + 1)/6; 7 must divide n, n + 1 or 2n + 1.",
 steps(("Residues", p("n ≡ 0, 6 or 3 (mod 7): three of every seven values.")), ("Count", p("n < 100: 14 + 14 + 14 = 42."))) + fin("C", "42"), SLIP("1", "2", "4", "5"))
X.q(90, "B", ["Number_System::Equations"], "Medium", "Factor: (a − 1)(b − 2) = 600.",
 steps(("Parity", p("a − 1 even, b − 2 even: write a − 1 = 2m, b − 2 = 2k, mk = 150.")), ("Divisors", p("150 has 12 divisors, each giving a solution."))) + fin("B", "12"),
 SLIP("1", "3", "4", "5"))
X.q(91, "A", ["Algebra::Functions"], "Medium", "Guess g(a, b) = a(a − 1) − b(b − 1) + c.",
 steps(("Check", p("The differences in a and in b match the rules; g(2, 2) = 2 gives c = 2.")), ("Value", p("1007 × 1006 − 1006 × 1005 + 2 = 2 × 1006 + 2 = 2014."))) + fin("A", "2014"),
 SLIP("2", "3", "4", "5"), q="Let g(a, b) be defined on positive integers with g(2, 2) = 2, g(a + 1, b) = g(a, b) + 2a and g(a, b + 1) = g(a, b) − 2b for all positive integers a and b. Find g(1007, 1006).")
X.q(92, "B", ["Geometry::Triangles"], "Medium", "a² + a + 1 is the longest side.",
 steps(("Cosine", p("(a² − 1)² + (2a + 1)² − (a² + a + 1)² = −(a² − 1)(2a + 1), so cos θ = −½.")), ("Angle", p("120° for every valid a."))) + fin("B", "120°"),
 SLIP("1", "3", "4", "5"), q="The sides of a triangle are a² + a + 1, 2a + 1 and a² − 1, where a is an integer. What is the largest possible angle of such a triangle?")
X.q(93, "C", ["Number_System::Sequences"], "Hard", "Long sequences need A close to 150/φ ≈ 92.7.",
 steps(("Test", p("A = 93: 150, 93, 57, 36, 21, 15, 6, 9: eight terms. A = 92 or 90 give seven; 94 and 96 give six."))) + fin("C", "93"), SLIP("1", "2", "4", "5"),
 q="In a sequence a₁, a₂, a₃, …, aₙ, each term is an integer ≥ 0, and each term from the third on is the difference of the two before it (aₙ₊₂ = aₙ − aₙ₊₁). The sequence ends at aₙ if aₙ₋₁ − aₙ < 0. For example, 120, 71, 49, 22, 27 is a sequence of five terms. Find the positive integer A for which the sequence 150, A, … has the most terms.")
X.q(94, "C", ["Arithmetic::Time_Speed_and_Distance"], "Easy", "Let L be the track length.",
 steps(("Rates", p("v₁ + v₂ = L/35 and v₁ − v₂ = L/210.")), ("Faster", p("v₁ = L(6 + 1)/420 = L/60: one round in 60 s."))) + fin("C", "60 s"), SLIP("1", "2", "4", "5"))

X.group("95-96", "A tower in a triangular park",
 context="There is a park in the shape of a right-angled triangle. A tower stands at the midpoint of the longest edge. The two perpendicular edges subtend angles of 60° and 90° at the top of the tower. The area of the park is 2592√2 m².",
 directions="Answer questions 95 and 96 based on the following information.",
 setsol=steps(("Setup", p("The foot M of the tower is equidistant (R) from all three vertices; the top T is √(R² + h²) from each.")),
              ("Edges", p("60° makes one leg √(R² + h²), 90° makes the other √2 · √(R² + h²). Pythagoras: 3(R² + h²) = 4R², so R = h√3; legs 2h and 2√2h."))),
 concept=p("The midpoint of the hypotenuse is equidistant from all three vertices."))
X.q(95, "C", ["Geometry::Heights_and_Distances"], "Medium", "Area = ½ × 2h × 2√2h.",
 steps(("Solve", p("2√2 h² = 2592√2: h² = 1296, h = 36 m."))) + fin("C", "36 m"), SLIP("1", "2", "4", "5"),
 opts=["72√2 m", "36√2 m", "36 m", "72 m", "None of these"])
X.q(96, "A", ["Geometry::Heights_and_Distances"], "Medium", "Along the shorter leg (72 m), then half the hypotenuse (36√3 m).",
 steps(("Distance", p("72 + 36√3 = 36(2 + √3) m.")), ("Time", p("At 0.2 m/s: 180(2 + √3) s = 3(2 + √3) minutes."))) + fin("A"), SLIP("2", "3", "4", "5"),
 q="An insect at the vertex where the perpendicular edges meet wants to crawl to the foot of the tower, only along the edges, at 20 × 10⁻² m/s. Find the minimum time (in minutes) it needs.",
 opts=["3(2 + √3)", "3(1 + √2)", "12", "3(3 + 2√2)", "18"])
X.q(97, "A", ["Modern_Maths::Probability"], "Hard", "She profits only if paid Rs 300, i.e. if |(x − 3)(y − 1)(z − 1)| ≤ 2.",
 steps(("Count", p("x = 3 makes p = 0: 36 cases. Otherwise |x − 3| ∈ {1, 2} and the product must stay ≤ 2: 63 more cases. Total 99 of 216.")),
       ("Probability", p("99/216 = 45.83%."))) + fin("A", "45.83%"), SLIP("2", "3", "4", "5"),
 q="Rashmi plays a game of rolling three unbiased dice at once. The participation charge is Rs 200. With x, y and z the numbers turned up, the price factor is p = |(x − 3)(y − 1)(z − 1)|. If p ≤ 2, Rs 300 is paid; otherwise nothing is paid. What is the probability that Rashmi makes a profit?")

X.group("98-99", "CPI increases in five sectors",
 context=("The line graph shows the percentage increase in CPI of five products, one from each of five sectors – FMCG, Medical, Education, Real Estate and Recreation – at the end of each quarter of 2010–11 (a financial year runs from 1 April to 31 March).\n\n" + F.CPI +
          "\n\nIncrease in cost of a product at the end of a quarter = (x/100) × its cost at the end of the previous quarter, where x is the percentage increase in CPI at the end of the current quarter."),
 directions="Answer questions 98 and 99 based on the following information.", concept=p("Chain percentage changes quarter by quarter on the updated cost."))
X.q(98, "B", ["DI::Graphs_and_Charts"], "Medium", "Education: 4.1%, 2.4%, 2.6%, 3.6%.",
 steps(("Increases", p("10,00,000 × 4.1% = 41,000; then 10,41,000 × 2.4% ≈ 24,980; 10,65,980 × 2.6% ≈ 27,720; 10,93,700 × 3.6% ≈ 39,370.")), ("Average", p("≈ 1,33,070 ÷ 4 ≈ 33,000."))) + fin("B", "33,000"),
 SLIP("1", "3", "4", "5"))
X.q(99, "D", ["DI::Graphs_and_Charts"], "Medium", "Work back from the next quarter.",
 steps(("March 2011 cost", p("20,000 = 3.2% of it: Rs 6,25,000.")), ("December 2010 cost", p("6,25,000 ÷ 1.016 ≈ 6,15,160.")), ("Increase", p("≈ 9,840 ≈ 9,800."))) + fin("D", "9,800"),
 SLIP("1", "2", "3", "5"))
X.q(100, "C", ["Geometry::Heights_and_Distances"], "Medium", "The foot of the pole is h√3 from P₁ and h/√3 from P₂.",
 steps(("Triangle", p("The three points are not collinear, so |h√3 − h/√3| < 20 < h√3 + h/√3.")), ("Solve", p("2h/√3 < 20 gives h < 10√3; 4h/√3 > 20 gives h > 5√3."))) + fin("C"), SLIP("1", "2", "4", "5"),
 opts=["5√3 ≤ h ≤ 10√3", "10 < h < 20", "5√3 < h < 10√3", "10 ≤ h ≤ 20", "None of these"])
X.q(101, "E", ["Number_System::Remainders"], "Medium", "Primes between 126 and 148: 127, 131, 137, 139.",
 steps(("Alone", p("I says nothing of p; II: p = 1 gives 3 × 1 = 3, p = 2 gives 5 × 2 = 10: different remainders.")),
       ("Together", p("a = 127 (p = 63) gives remainder 1; a = 131 (p = 65) gives 3. Still undecided."))) + fin("E"),
 [("1", "p unknown."), ("2", "Remainder varies."), ("3", "Still varies."), ("4", "Neither works.")],
 q="Find the remainder when ap is divided by 4 (a and p are positive integers).\n\nI. a is a prime number greater than 126 but less than 148.\n\nII. a = 2p + 1.",
 opts=DS[:4] + ["Both the statements together are not sufficient to answer the question."])

import xcl1_valr, xcl1_dm  # noqa: E402,F401
