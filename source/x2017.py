# -*- coding: utf-8 -*-
# XAT 2017: Quantitative Ability & DI (Q46–72). VALR, Decision Making and GK: x2017_valr.py, x2017_dm.py, x2017_gk.py.
from fmt import steps, final, trap, table, p
from xatlib import Xat
import x2017_figs as F

X = Xat(2017)
SLIP = lambda *o: [(x, "Does not satisfy the conditions.") for x in o]

X.q(46, "D", ["Arithmetic::Progressions"], "Easy", "Terms −100 to 120 in steps of 5.",
 steps(("Pair off", p("−100 … 100 cancel to 0.")), ("Rest", p("105 + 110 + 115 + 120 = 450."))) + final("Option 4: 450"), SLIP("1", "2", "3", "5"))
X.q(47, "A", ["Arithmetic::Pipes_and_Cisterns"], "Medium", "Half full in 30 minutes means a net rate of 1/60 per minute.",
 steps(("Option 1", p("1/4 − 1/10 − 1/12 − 1/20 = (15 − 6 − 5 − 3)/60 = 1/60."))) + final("Option 1"), SLIP("2", "3", "4", "5"))
X.q(48, "B", ["Arithmetic::Percentages"], "Easy", "20 shirts = 5 offers of 3 + 1.",
 steps(("Pay", p("15 full-price shirts + 5 × ₹100 = ₹20,000, so 15M = 19,500 and M = ₹1,300."))) + final("Option 2: ₹ 1300"), SLIP("1", "3", "4", "5"))
X.q(49, "B", ["Geometry::Circles"], "Easy", "MN is a chord through P perpendicular to AB.",
 steps(("Chords", p("PM × PN = PA × PB = 12 × 12 = 144, so PN = 18 cm."))) + final("Option 2: 18 cm"), SLIP("1", "3", "4", "5"))
X.q(50, "B", ["Algebra::Maxima_and_Minima"], "Medium", "Separate x and y.",
 steps(("x part", p(r"\[4(x - 2)^2 - 2(x - 3)^2\] \[= 2x^2 - 4x - 2 = 2(x - 1)^2 - 4,\] least −4 at x = 1.")), ("y part", p(r"\(4(y - 3)^2 \ge 0\), least 0.")), ("Total", p("−4."))) + final("Option 2: −4"),
 SLIP("1", "3", "4", "5"), q=r"If x and y are real numbers, the least possible value of the expression \[4(x - 2)^2 + 4(y - 3)^2\] \[- 2(x - 3)^2\] is:")
X.q(51, "C", ["Algebra::Functions"], "Easy", "f(f(x)) = a²x + ab + b.",
 steps(("Match", p("a² = 9 → a = 3; 3b + b = 8 → b = 2.")), ("Sum", p("5."))) + final("Option 3: 5"), SLIP("1", "2", "4", "5"))
X.q(52, "D", ["Arithmetic::Time_Speed_and_Distance"], "Medium", "Swarup reaches the car first; Arup is faster by car.",
 steps(("Cars", p("Arup reaches the car at 9:00 (30 + 30 min); Swarup at 8:54 (24 + 30 min).")), ("Gap", p("At 9:00 Swarup is 4 km ahead; Arup gains 10 km/h: 24 minutes.")),
       ("Meet", p("9:24, exactly at B (6 + 20 = 26 km)."))) + final("Option 4: At 9.24 AM"), SLIP("1", "2", "3", "5"))
X.q(53, "E", ["Arithmetic::Ages"], "Medium", "Let Hari be k when Chari is born; the parents’ sum at Hari’s birth be S.",
 steps(("Chari’s birth", p("k + S + 2k = 70.")), ("Gouri’s birth", p("Four members: (k + 4) + 4 + S + 2(k + 4) = 2S, so S = 3k + 16.")), ("Solve", p("6k + 16 = 70: k = 9."))) + final("Option 5: 9 years"),
 SLIP("1", "2", "3", "4"))
X.q(54, "A", ["LR::Arrangements"], "Medium", "35 = 9 right, 1 wrong.",
 steps(("Key", p("Amit and Benn agree everywhere except Q3 and Q5, and each has exactly one wrong. So the key matches them elsewhere, and at Q3/Q5 it is either T, T or F, F.")),
       ("Chitra", p("Against either key (TTTFTTFTTF or TTFFFTFTTF) she has 4 right and 6 wrong: 16 − 6 = 10."))) + final("Option 1: 10"),
 SLIP("2", "3", "4", "5"),
 q="In a True/False quiz, 4 marks are awarded for each correct answer and 1 mark is deducted for each wrong answer. Amit, Benn and Chitra answered the same 10 questions; their answers, in order, are:\n\n"
   + table(["", "Amit", "Benn", "Chitra"], [[str(i + 1), a, b, c] for i, (a, b, c) in enumerate(zip("TTFFTTFTTF", "TTTFFTFTTF", "TTTTFFTFTT"))])
   + "\n\nIf Amit and Benn both score 35 marks each, then Chitra’s score will be:")
X.q(55, "D", ["LR::Venn_Diagrams"], "Medium", "Weighted averages fix the Maths : Biology ratio.",
 steps(("Ratio", p("45M + 60B = 50(M + B) gives M = 2B, where M and B count all Maths and all Biology majors.")),
       ("Counts", p("M = m + 6 and B = b + 15, so m = 2b + 24. Physics-only p = 60 − 21 − m − b = 15 − 3b.")), ("Max", p("b = 0: 15."))) + final("Option 4: 15"),
 SLIP("1", "2", "3", "5"))
X.q(56, "E", ["Geometry::Trigonometry"], "Medium", "Evaluate the ends.",
 steps(("Range", p("At 5°: 0.5 + 0.996 − 0.087 ≈ 1.41. At 15°: 0.5 + 0.966 − 0.259 ≈ 1.21. Always above 1."))) + final("Option 5"), SLIP("1", "2", "3", "4"),
 q="If 5° ≤ x° ≤ 15°, then the value of sin 30° + cos x° − sin x° will be:")
X.q(57, "C", ["Geometry::Mensuration"], "Medium", "Base area from the volume.",
 steps(("Base", p("⅓ × a² × 13 = 200, so a² ≈ 46.15 and half the diagonal ≈ 4.80.")), ("Edge", p(r"\(\sqrt{13^2 + 4.80^2} \approx 13.86\), i.e. 14 cm."))) + final("Option 3: 14 cm"), SLIP("1", "2", "4", "5"))
X.q(58, "C", ["Modern_Maths::Probability"], "Easy", "Of 36 outcomes, 6 are ties.",
 steps(("Split", p("The other 30 split evenly: 15 with the second higher."))) + final("Option 3: 15/36"), SLIP("1", "2", "4", "5"))
X.q(59, "C", ["Modern_Maths::Permutations_and_Combinations"], "Easy", "Pigeonhole.",
 steps(("Worst case", p("4 from each department = 20 with none at 5; the 21st forces one."))) + final("Option 3: 21"), SLIP("1", "2", "4", "5"))
X.q(60, "E", ["Number_System::Indices"], "Medium", "Each exponent must be a multiple of 3.",
 steps(("Smallest", p("p + 7 → p = 2; q − 2 → q = 2 (exponent 0); r + 1 → r = 2; s → 3.")), ("Sum", p("9."))) + final("Option 5: 9"), SLIP("1", "2", "3", "4"),
 q=r"If \(N = (11^{p+7})(7^{q-2})(5^{r+1})(3^s)\) is a perfect cube, where p, q, r and s are positive integers, then the smallest value of p + q + r + s is:")
X.q(61, "E", ["Geometry::Quadrilaterals"], "Hard", "Area = ½ × QS × (d₁ + d₂).",
 steps(("Area", p("½ × QS × 3d₂ = 30, so QS × d₂ = 20.")), ("Least SR", p("SR is at least d₂; the smallest integer d₂ = 1, with R directly below S. Then QS = 20.")),
       ("QR", p(r"\(\sqrt{20^2 + 1^2} \approx 20.02\): slightly more than 20."))) + final("Option 5"), SLIP("1", "2", "3", "4"))
X.q(62, "A", ["Geometry::Coordinate_Geometry"], "Medium", "Use coordinates on a unit rectangle.",
 steps(("Points", p("A(0, 0), P(1, ½), Q(½, 1), R(0, ½); S = R + ¼(Q − R) = (⅛, ⅝).")), ("Area", p("½ |1 × ⅝ − ⅛ × ½| = 9/32 = 36/128."))) + final("Option 1: 36/128"), SLIP("2", "3", "4", "5"))

X.group("63-64", "Six bowlers in a T20 innings",
 setsol=steps(("Overs", p("Specialists bowl 4 each (12); the three others share 8, each under 4 and at least 1: only 2, 3, 3.")),
              ("Rates", p("Known rates 6, 6, 7, 9; the best is below 6 and the worst above 9."))),
 directions="Answer the two questions that follow.", concept=p("Pin down the over split first, then test the extra statements as equations in whole numbers."))
X.q(63, "E", ["LR::Arrangements"], "Medium", "Non-specialists share 8 overs, each 1–3.",
 steps(("Split", p("Only 2 + 3 + 3 works, so the minimum is 2 without either statement."))) + final("Option 5"),
 [("1", "Not needed."), ("2", "Not needed."), ("3", "Not needed."), ("4", "Not needed.")])
X.q(64, "D", ["LR::Arrangements"], "Hard", "S1 places the bowlers; S2 gives an equation.",
 steps(("S1", p("Specialists: best b, 6, 6 (4 overs each). Non-specialists: 7, 9 and the worst w, with overs 2, 3, 3.")),
       ("S2", p("7x + 9y + wz = 4(b + 12) + 1. The only whole-number solution is b = 5, w = 10 (7 × 3 + 9 × 2 + 10 × 3 = 69 = 68 + 1).")), ("Alone", p("Neither statement alone fixes w."))) + final("Option 4"),
 [("1", "S1 alone leaves w open."), ("2", "S2 alone can’t place bowlers."), ("3", "Neither works alone."), ("5", "Both are needed.")])

_F = [["1", "2500", "4800", "775", "60", "450"], ["2", "1500", "5300", "800", "45", "400"], ["3", "800", "5800", "900", "60", "550"], ["4", "1000", "5500", "800", "68", "450"],
      ["5", "1500", "5400", "600", "75", "600"], ["6", "1100", "6000", "875", "65", "400"], ["7", "2500", "4900", "500", "85", "350"], ["8", "2000", "5300", "600", "70", "420"]]
FACT = table(["Factory", "Capacity", "Price", "Profit"], [r[:4] for r in _F]) + "\n\n" + table(["Factory", "Selling cost", "Labour per hour"], [[r[0], r[4], r[5]] for r in _F])
X.group("65-68", "Abdul’s kurta factories",
 context=X.G["65-68"]["text"].replace("[[IMG:p031_5]]", FACT + "\n\nF = factory; capacity in kurtas; price, profit and selling cost per kurta and labour cost per hour, all in ₹."),
 directions="Answer the four questions that follow.",
 setsol=steps(("Raw material", p("Raw material = price − profit − selling cost − 2 × labour per hour.")),
              ("Values", table(["F", "Raw mat.", "Margin"], [["1", "3065", "16.1%"], ["2", "3655", "15.1%"], ["3", "3740", "15.5%"], ["4", "3732", "14.5%"],
                                                         ["5", "3525", "11.1%"], ["6", "4260", "14.6%"], ["7", "3615", "10.2%"], ["8", "3790", "11.3%"]]))),
 concept=p("Recover hidden costs from the profit identity before comparing factories."))
X.q(65, "A", ["DI::Data_Tables"], "Medium", "Compute raw material per kurta.",
 steps(("Order", p("3 (3740) > 4 (3732) > 7 (3615) > 5 (3525)."))) + final("Option 1"), SLIP("2", "3", "4", "5"))
X.q(66, "E", ["DI::Data_Tables"], "Easy", "Profit ÷ price.", steps(("Lowest", p("Factory 7: 500/4900 ≈ 10.2%."))) + final("Option 5: Factory 7"),
 [("1", "15.1%."), ("2", "14.5%."), ("3", "11.1%."), ("4", "14.6%.")])
X.q(67, "D", ["DI::Data_Tables"], "Hard", "Without selling cost, profit per kurta = profit + selling cost.",
 steps(("Best", p("Factory 3 earns 960, 6 earns 940, 4 earns 868 per kurta. Use 3 (800) and 6 (1,100) fully and 4 for the last 100."))) + final("Option 4"),
 [("1", "835 per kurta."), ("2", "Only 2,300 capacity, lower profit."), ("3", "Misses factory 3."), ("5", "Lower profit.")])
X.q(68, "B", ["DI::Data_Tables"], "Medium", "Saving half an hour adds half the hourly wage to profit.",
 steps(("New profit", p("Factory 3: 900 + 275 = 1175; 6: 1075; 4: 1025; 2: 1000; 5: 900."))) + final("Option 2: Factory 3"), SLIP("1", "3", "4", "5"))

X.group("69-72", "A matrix of scatterplots",
 context=X.G["69-72"]["text"].replace("[[IMG:p032_5]]", F.PAIRS + "\n\n(Redrawn schematically: correlations are as printed; the point clouds illustrate each panel’s shape.)"),
 directions="Answer the four questions that follow.",
 concept=p("A correlation measures only straight-line relationships: a perfect inverted-U can have a modest r yet predict exactly."))
X.q(69, "A", ["DI::Graphs_and_Charts"], "Medium", "Read the histograms on the diagonal.",
 steps(("Extraversion", p("Its histogram has two peaks: two modes.")), ("Others", p("Skewed histograms only suggest how median and mean compare; none of B–E is ‘definitely’ true."))) + final("Option 1"),
 [("2", "Not definite."), ("3", "Right skew suggests the opposite."), ("4", "Left skew suggests the opposite."), ("5", "Left skew suggests the opposite.")])
X.q(70, "A", ["DI::Graphs_and_Charts"], "Easy", "Smallest |r| among the options.",
 steps(("Values", p("Extraversion–performance_caff 0.16 is the weakest of those listed."))) + final("Option 1"), [("2", "0.94."), ("3", "0.61, and a perfect curve."), ("4", "−0.56."), ("5", "−0.56.")])
X.q(71, "C", ["DI::Graphs_and_Charts"], "Hard", "Prediction needs a tight pattern, not necessarily a straight line.",
 steps(("Choice", p("true_arousal_plac against performance_plac lies exactly on an inverted-U curve: one value fixes the other."))) + final("Option 3"),
 [("1", "A loose cloud."), ("2", "Tight but scattered around a line."), ("4", "A loose cloud."), ("5", "C is exact.")])
X.q(72, "B", ["DI::Graphs_and_Charts"], "Medium", "The value in row i, column j matches the plot in row j, column i.",
 steps(("0.94", p("Row 2, column 4 (true_arousal_plac, arousal_plac) mirrors row 4, column 2."))) + final("Option 2"),
 [("1", "0.93 matches row 5, column 3."), ("3", "That pair is −0.53."), ("4", "−0.56: negative."), ("5", "That relation is positive (0.34), so b would be negative.")])

import x2017_valr, x2017_dm, x2017_gk  # noqa: E402,F401
