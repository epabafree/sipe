# -*- coding: utf-8 -*-
# XAT 2022: Quantitative Ability & DI (Q48–75). VALR, Decision Making and GK: x2022_valr.py, x2022_dm.py, x2022_gk.py.
from fmt import steps, final, trap, table, p
from xatlib import Xat
import x2022_figs as F

X = Xat(2022)
SLIP = lambda *o: [(x, "Does not satisfy the conditions.") for x in o]

X.q(48, "C", ["Number_System::HCF_and_LCM"], "Easy", "They all order together every LCM(2, 6, 8, 4, 3) weeks.",
 steps(("LCM", p("LCM = 24 weeks.")), ("In the year", p("Weeks 24 and 48 after 1 January fall in the same year; week 72 doesn’t. So 2 more occasions."))) + final("Option 3: 2"),
 [("1", "Misses week 48."), ("2", "Wrong LCM."), ("4", "Wrong LCM."), ("5", "Counts 1 January.")])
X.q(49, "E", ["Arithmetic::Linear_Equations"], "Easy", "2400/(n − 10) − 2400/n = 12.",
 steps(("Solve", p("n(n − 10) = 2000, so n = 50 planned members.")), ("Actual", p("50 − 10 = 40 made the laddoos."))) + final("Option 5: 40"),
 [("1", "Slip."), ("2", "That is the planned number."), ("3", "Slip."), ("4", "Slip.")])
X.q(50, "B", ["Geometry::Triangles"], "Medium", "Apply the angle-bisector theorem twice.",
 steps(("AD bisects ∠A", p("BD/DC = AB/AC: 6/5 = AB/9, so AB = 10.8.")),
       ("BD bisects ∠PBA", p("In triangle ABP, AD/DP = AB/BP: AD = 5 × 10.8/8 = 6.75.")),
       ("AP", p("6.75 + 5 = 11.75 cm."))) + final("Option 2: 11.75 cm"), SLIP("1", "3", "4", "5"),
 q="Ramesh and Reena are playing with triangle ABC. Ramesh draws a line that bisects ∠BAC; this line cuts BC at D. Reena then extends AD to a point P. In response, Ramesh joins B and P. Reena then announces that BD bisects ∠PBA, what a surprise! Together, Ramesh and Reena find that BD = 6 cm, AC = 9 cm, DC = 5 cm, BP = 8 cm, and DP = 5 cm.\n\nHow long is AP?")
X.q(51, "A", ["Arithmetic::Profit_and_Loss"], "Easy", "Cost of A : B = 5 × 1.2 : 8 × 1 = 6 : 8.",
 steps(("Costs", p("A cost ₹1200, B cost ₹1600.")), ("Profit", p("15% of 1200 + 10% of 1600 = 180 + 160 = ₹340."))) + final("Option 1: 340"), SLIP("2", "3", "4", "5"))
X.q(52, "B", ["Arithmetic::Progressions"], "Easy", "Each bounce goes up and comes down.",
 steps(("Distance", p("The first drop is 3 m; then every rebound height is travelled twice:") + r"\[3 + 2(2.4 + 1.92 + \dots)\]\[= 3 + 2 \times \frac{2.4}{0.2} = 27 \text{ m}\]")) + final("Option 2: 27 m"),
 [("1", "Counts each bounce once."), ("3", "Leaves out the first drop."), ("4", "Slip."), ("5", "Slip.")])
X.q(53, "C", ["Algebra::Algebraic_Identities"], "Easy", r"\(\tfrac{1}{a^3} + \tfrac{1}{b^3} = \tfrac{a^3 + b^3}{(ab)^3}\).",
 steps(("Product", p(r"\(128/(ab)^3 = 2\), so \((ab)^3 = 64\) and ab = 4.")), ("Squares", p(r"\(a^2b^2 = 16\)."))) + final("Option 3: 16"),
 [("1", "That is (ab)³."), ("2", "Slip."), ("4", "Slip."), ("5", "Slip.")])
X.q(54, "D", ["Number_System::Digits"], "Medium", "Squares end only in 0, 1, 4, 5, 6 or 9.",
 steps(("Range", p("X² has three digits, so X is 10–31.")),
       ("I", p("The only prime last digit possible is 5: X = 15 or 25.")),
       ("II", p("Y = X/3: X = 12 (144), 15 (225) or 27 (729).")),
       ("Together", p("X = 15."))) + final("Option 4"),
 [("1", "Neither works alone."), ("2", "II leaves 12, 15, 27."), ("3", "I leaves 15, 25."), ("5", "Together they work.")])
X.q(55, "C", ["Geometry::Trigonometry"], "Medium", "Complementary angles: tan α · tan(90° − α) = 1.",
 steps(("Height", p(r"\(\tfrac{h}{4} \cdot \tfrac{h}{16} = 1\), so h = 8 m.")), ("From B", p("tan θ = 8/8 = 1: θ = 45°."))) + final("Option 3: 45"),
 [("1", "Slip."), ("2", "Slip."), ("4", "Enough information is given."), ("5", "Slip.")])

X.group("56-58", "Five universities’ enrolment",
 context=X.G["56-58"]["text"].replace("[[IMG:p027_4]]", F.UNIVC).replace(" However, these four pieces of information are available:", "\n\nHowever, these four pieces of information are available:").replace(" W:", "\n\nW:").replace(" X:", "\n\nX:").replace(" Y:", "\n\nY:").replace(" Z:", "\n\nZ:"),
 setsol=steps(("Z", p("One of LTU/PKU falls every year (only Univ 5), the other never falls (only Univ 1).")),
              ("X", p("LTU repeats a value in consecutive years at least twice: Univ 1 (2014–15, 2019–20). So LTU = Univ 1, PKU = Univ 5.")),
              ("Y", p("Univ 2 rose 2.6 → 5.1 (2.5) from 2015 to 2019, about half of Univ 4’s 5.0 in 2020: JSU = Univ 2, TRU = Univ 4.")),
              ("W", p("Net changes: Univ 4 +0.2, Univ 3 −0.1, the closest pair: MPU = Univ 3."))),
 concept=p("Use the most restrictive clue first, then check the rest; to test whether a clue is needed, drop it and see if another assignment fits."))
X.q(56, "D", ["DI::Graphs_and_Charts"], "Medium", "Y ties JSU’s rise to TRU’s 2020 figure.",
 steps(("Result", p("Univ 4 must be TRU."))) + final("Option 4: Only TRU"), [("1", "MPU is Univ 3."), ("2", "PKU is Univ 5."), ("3", "PKU is Univ 5."), ("5", "MPU is Univ 3.")])
X.q(57, "B", ["DI::Graphs_and_Charts"], "Easy", "LTU (Univ 1) had 3.2 in 2014.",
 steps(("Twice", p("6.4 ≈ Univ 5’s 6.5: PKU."))) + final("Option 2: Only PKU’s"), [("1", "JSU had 1.8."), ("3", "TRU had 4."), ("4", "Neither."), ("5", "MPU had 0.5.")])
X.q(58, "C", ["DI::Graphs_and_Charts"], "Hard", "Drop each clue and re-solve.",
 steps(("Without Z", p("X allows LTU to be Univ 1 or Univ 3 (both repeat a value twice), but only Univ 1 lets W and Y fit too, so the answer stays unique.")),
       ("Without X or Y", p("Two assignments fit, so both are needed."))) + final("Option 3: Z"),
 [("1", "Each of X and Y is needed."), ("2", "Without Y, Univ 3 and 4 can swap."), ("4", "Z can go."), ("5", "Without X, Univ 1 and 5 can swap.")])

X.group("59-61", "Broken pencils in twenty boxes",
 context=X.G["59-61"]["text"].replace("[[IMG:p029_4]]", F.PENCILS).replace(" * Box", "\n\n• Box").replace(" * No box", "\n\n• No box").replace(" Following is", "\n\nFollowing is"),
 setsol=steps(("Limits", p("Boxes 1–6 (50): 3 to 10 broken. Boxes 7–16 (100): 5 to 20. Boxes 17–20 (200): 10 to 40.")),
              ("Forced", p("29, 31 and 33 exceed 20, so they are in boxes 17–20. The fourth big box holds one of 11, 15, 19 or 20.")),
              ("Small boxes", p("Boxes 1–6 take six of the ten values 5–9; boxes 7–16 take the other four plus the rest of 11–20."))),
 concept=p("Turn percentage limits into count limits for each box size, then place the values that only one size can hold."))
X.q(59, "C", ["DI::Data_Tables"], "Medium", "Check each list against the frequencies and limits.",
 steps(("Option 3", p("7, 7, 7, 7, 11, 15, 15, 19, 20, 20 leaves 5, 6, 6, 9, 9, 9 for boxes 1–6 and 20, 29, 31, 33 for 17–20. Valid."))) + final("Option 3"),
 [("1", "29 is over 20%."), ("2", "Uses three 6s; there are two."), ("4", "No box has 13."), ("5", "Leaves only five values for boxes 1–6.")])
X.q(60, "D", ["DI::Data_Tables"], "Medium", "20% of a 100-box is 20; of a 200-box it is 40.",
 steps(("D", p("Three boxes have 20 broken, but one of them may be among boxes 17–20, where 20 is only 10%. So ‘exactly three at 20%’ is not certain.")),
       ("Others", p("A: boxes 1–6 have at most 9, boxes 17–20 at least 11. B: 20/100 = 20% is the maximum. C: four small values go to 7–16. E: forced."))) + final("Option 4"),
 [("1", "Always true."), ("2", "Always true."), ("3", "Always true."), ("5", "Always true.")])
X.q(61, "E", ["DI::Data_Tables"], "Hard", "Box 17 holds the fourth big value (11, 15, 19 or 20).",
 steps(("E", p("A total of 133 for boxes 7–16 occurs with box 17 = 19, 20 or 11, so it doesn’t fix box 17.")),
       ("Others", p("124 occurs only with 20; a 108 total for boxes 17–20 means 15; the others also leave a single value."))) + final("Option 5"),
 [("1", "Only one case gives 124."), ("2", "108 − 93 = 15."), ("3", "Fixes it."), ("4", "Fixes it.")])

ANS = table(["", "O", "P", "Q", "R", "S", "T"], [
    ["Q1", "D", "D", "A", "A", "D", "A"], ["Q2", "B", "B", "A", "C", "B", "C"], ["Q3", "C", "A", "A", "D", "A", "B"], ["Q4", "B", "B", "C", "A", "B", "B"],
    ["Q5", "C", "B", "C", "B", "C", "B"], ["Q6", "C", "D", "D", "C", "C", "D"], ["Q7", "B", "A", "B", "A", "A", "B"], ["Q8", "C", "C", "D", "C", "D", "C"],
    ["Q9", "A", "B", "D", "B", "B", "D"], ["Q10", "C", "D", "A", "C", "A", "C"], ["Total", "2", "5", "7", "3", "7", "2"]])
X.group("62-64", "Six candidates’ answers",
 context=X.G["62-64"]["text"].replace("[[IMG:p030_4]]", ANS + "\n\nO = Om, P = Pavan, Q = Qadir, R = Rakesh, S = Simranjeet, T = Tracey."),
 setsol=steps(("Solve", p("Each candidate’s total is the number of questions where his answer matches the key. Checking all keys (a solver over 4¹⁰ cases) leaves exactly one: A B A C C D A D B A.")),
              ("Correct counts", p("Q1 3, Q2 3, Q3 3, Q4 1, Q5 3, Q6 3, Q7 3, Q8 2, Q9 3, Q10 2."))),
 concept=p("Start with high and low scorers: a 2-mark candidate rules out most of his answers, a 7-mark one confirms most."))
X.q(62, "D", ["LR::Arrangements"], "Hard", "The unique key has C for Q5.",
 steps(("Answer", p("C."))) + final("Option 4: C"), [("1", "The key is unique."), ("2", "Not the key."), ("3", "Not the key."), ("5", "Not the key.")])
X.q(63, "C", ["LR::Arrangements"], "Hard", "Look up D in the key.",
 steps(("Key", p("D is correct only for Q8 (Q1 is A, Q9 is B)."))) + final("Option 3: Q8"),
 [("1", "Q1 and Q9 aren’t D."), ("2", "Q1 is A."), ("4", "Q1 is A."), ("5", "Q9 is B.")])
X.q(64, "B", ["LR::Arrangements"], "Medium", "Count correct answers per question.",
 steps(("Fewest", p("Q4: only Qadir (C)."))) + final("Option 2: Q4"), [("1", "Q3 had 3."), ("3", "Q5 had 3."), ("4", "Q10 had 2."), ("5", "Q2 had 3.")])

X.q(65, "B", ["Number_System::Fractions"], "Medium", "Write the repeating decimal as a fraction.",
 steps(("Fraction", p(r"\(3.\overline{1416} = 3 + \tfrac{1416}{9999} = \tfrac{31413}{9999} = \tfrac{10471}{3333}\) in lowest terms.")),
       ("A − B", p("10471 − 3333 = 7138."))) + final("Option 2: 7138"),
 [("1", "Not in lowest terms."), ("3", "Slip."), ("4", "Not in lowest terms."), ("5", "Slip.")])

X.group("66-68", "A stock’s candlestick chart",
 context=X.G["66-68"]["text"].replace("[[IMG:p031_4]]", F.CANDLES).replace("pieced by a line", "pierced by a line"),
 setsol=steps(("Read the chart", table(["Day", "Open", "Close", "High"], [[str(i + 1), str(o), str(c), str(h)] for i, (o, c, h, l) in enumerate(F.CANDLE)]))),
 concept=p("White body: close above open. Black body: open above close. The wick ends are the day’s high and low."))
X.q(66, "C", ["DI::Graphs_and_Charts"], "Easy", "Only white days rose; compare (close − open)/open.",
 steps(("White days", p("Day 1: 30/2365 ≈ 1.27%; Day 2: 29/2395 ≈ 1.21%; Day 3: 30/2404 ≈ 1.25%; Day 10: 14/2278 ≈ 0.6%."))) + final("Option 3: Day 1"),
 [("1", "Small rise."), ("2", "Slightly lower."), ("4", "Fell."), ("5", "Fell.")])
X.q(67, "B", ["DI::Graphs_and_Charts"], "Medium", "Compare highs two days apart.",
 steps(("Largest", p("Day 6 (≈2399) to Day 8 (≈2328): about 70."))) + final("Option 2: 70"),
 [("1", "Smaller."), ("3", "No pair differs that much."), ("4", "Smaller."), ("5", "Smaller.")])
X.q(68, "C", ["DI::Graphs_and_Charts"], "Medium", "Long upper wicks over low opens.",
 steps(("Ratios", p("Day 10: 2330/2278 ≈ 1.023; Day 1: 2415/2365 ≈ 1.021; Day 9: 2328/2297 ≈ 1.013."))) + final("Option 3: Day 10"),
 [("1", "About 1.015."), ("2", "About 1.009."), ("4", "Just below Day 10."), ("5", "About 1.013.")])

X.q(69, "D", ["Algebra::Inequalities"], "Medium", "Small integers only: W⁴ + X³ + Y² + Z ≤ 4.",
 steps(("Squeeze", p("X ≥ 1 in the first condition leaves W⁴ + Y² + Z ≤ 3, while the last needs Y² + Z ≥ 3. So W = 0, X = 1 and Y² + Z = 3.")),
       ("Y and Z", p("Y = −1 gives Z = 2 (Y = −2 would need Z = −1). The other two conditions hold: 1 + 2 ≥ 2 and 0 + 1 ≤ 2.")),
       ("Value", p("0 + 1 + 1 + 4 = 6."))) + final("Option 4: 6"),
 SLIP("1", "2", "3", "5"),
 q="Wilma, Xavier, Yaska and Zakir each pick one integer. Xavier and Zakir picked positive integers, Yaska a negative one, and Wilma’s is negative, zero or positive. Writing W, X, Y, Z for their integers:" "\n\n" r"\[W^4 + X^3 + Y^2 + Z \le 4\]\[X^3 + Z \ge 2\]\[W^4 + Y^2 \le 2\]\[Y^2 + Z \ge 3\]" "\n\n" r"Which of these can \(W^2 + X^2 + Y^2 + Z^2\) possibly evaluate to?")
X.q(70, "C", ["Arithmetic::Progressions"], "Medium", "Common differences are (y − x)/3 and (z − x)/3.",
 steps(("Ratio", p(r"\(\dfrac{a_1 - a_2}{b_1 - b_2} = \dfrac{y - x}{z - x}\): positive over negative, so negative.")), ("Only", p("−3 is negative."))) + final("Option 3: −3"),
 [("1", "Positive."), ("2", "Positive."), ("4", "Positive."), ("5", "Zero needs y = x.")],
 q=r"If both the sequences x, a₁, a₂, y and x, b₁, b₂, z are in A.P., and y > x and z < x, then which of the following values can \(\dfrac{a_1 - a_2}{b_1 - b_2}\) possibly take?")
X.q(71, "D", ["Arithmetic::Clocks"], "Hard", "With am/pm shown, the watches agree when Jim is a whole 24 hours behind.",
 steps(("Rate", p("Jim loses 3 minutes per hour, so 24 hours every 480 hours = 20 days.")),
       ("Period", p("1 January noon to 1 June noon = 151 days: agreements at days 0, 20, …, 140 (8 instances).")),
       ("Reset", p("At the June reset the watches agree again: 9."))) + final("Option 4: 9"),
 [("1", "Slip."), ("2", "Misses the endpoints."), ("3", "Uses 12 hours, ignoring am/pm."), ("5", "Uses 12 hours.")])
X.q(72, "B", ["Number_System::Digits"], "Medium", "Digits a, a/2, 3a/2 with a even.",
 steps(("Candidates", p("213, 426, 639.")), ("+198", p("426 → 624 is 198 more. Middle digit 2."))) + final("Option 2: 2"), SLIP("1", "3", "4", "5"))
X.q(73, "B", ["Modern_Maths::Probability"], "Medium", "At least ₹90 needs at least one ₹50 note.",
 steps(("Count", p(r"Two 50s with any third note: 8 ways. One 50 with 20 + 20: 2 × 3 = 6. Total 14 of \(\binom{10}{3} = 120\).")), ("Probability", p("14/120 = 7/60."))) + final(r"Option 2: \(\tfrac{7}{60}\)"),
 SLIP("1", "3", "4", "5"), opts=[r"\(\tfrac{1}{20}\)", r"\(\tfrac{7}{60}\)", r"\(\tfrac{1}{15}\)", r"\(\tfrac{11}{60}\)", r"\(\tfrac{3}{20}\)"])
X.q(74, "C", ["Number_System::HCF_and_LCM"], "Easy", "Box size = HCF of all four counts.",
 steps(("HCF", p("HCF(126, 162, 198, 306) = 18.")), ("Boxes", p("7 + 9 + 11 + 17 = 44."))) + final("Option 3: 44"), SLIP("1", "2", "4", "5"))
X.q(75, "A", ["Algebra::Functions"], "Medium", "The log needs 3x − 7 > 0; the root needs 2x² − 7x + 6 > 0.",
 steps(("Log", p("x > 7/3.")), ("Root", p("(2x − 3)(x − 2) > 0: x < 3/2 or x > 2.")), ("Both", p("x > 7/3."))) + final(r"Option 1: \((\tfrac73, \infty)\)"),
 [("2", "Includes x < 7/3."), ("3", "Includes x < 7/3."), ("4", "Includes x < 7/3."), ("5", "Wrong side.")],
 q=r"Consider the real-valued function \(f(x) = \dfrac{\log(3x - 7)}{\sqrt{2x^2 - 7x + 6}}\). Find the domain of f(x).",
 opts=[r"\((\tfrac73, \infty)\)", r"\(\mathbb{R} - \{\tfrac73\}\)", r"\(\mathbb{R} - \{\tfrac32, 2\}\)", r"\(\mathbb{R} - \{\tfrac32, 2, \tfrac73\}\)", r"\((-\infty, \tfrac73)\)"])

import x2022_valr, x2022_dm, x2022_gk  # noqa: E402,F401
