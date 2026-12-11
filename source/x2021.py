# -*- coding: utf-8 -*-
# XAT 2021: Quantitative Ability & DI section only (Q1–28).
from fmt import steps, final, trap, table, p
from xatlib import Xat
import x2021_figs as F

X = Xat(2021)
SLIP = lambda *o: [(x, "Does not satisfy the conditions.") for x in o]

X.q(1, "E", ["Algebra::Logarithms"], "Medium", r"Bring both sides to base 2: \(\log_4(mn) = \tfrac12\log_2(mn)\).",
 steps(("Rewrite", p(r"\(\tfrac12\log_2(mn) = \log_2(m + n)\), so \(\sqrt{mn} = m + n\).")),
       ("Impossible", p(r"For positive m, n: \(m + n \ge 2\sqrt{mn} > \sqrt{mn}\). No values work."))) + final("Option 5"),
 [("1", "No m, n satisfy the equation."), ("2", "m = n gives 2m = m."), ("3", "No solution exists."), ("4", "No solution exists.")],
 q=r"If \(\log_4 m + \log_4 n = \log_2(m + n)\), where m and n are positive real numbers, then which of the following must be true?",
 opts=[r"\(\tfrac1m + \tfrac1n = 1\)", "m = n", r"\(m^2 + n^2 = 1\)", r"\(\tfrac1m + \tfrac1n = 2\)", "No values of m and n can satisfy the given equation"])
X.q(2, "C", ["Arithmetic::Linear_Equations"], "Easy", "After removing 2, the eggs must split into ninths.",
 steps(("Set up", p("Bought 9x + 2. Mother gets 4x, cooks 2, stores 4x − 2 ≤ 5, so x = 1.")), ("Max", p("11 eggs."))) + final("Option 3: 11"),
 [("1", "Not of the form 9x + 2."), ("2", "Not of the form 9x + 2."), ("4", "x = 2 overflows her fridge."), ("5", "x = 3 overflows.")])
X.q(3, "B", ["Arithmetic::Simple_and_Compound_Interest"], "Medium", "Rates are (10%, 5%) or (20%, 10%).",
 steps(("10% and 5%", p("x(1.21 − 1) + 2x(1.1025 − 1) = 0.21x + 0.205x = 0.415x = 830, so x = 2000 and M = 6000.")),
       ("20% and 10%", p("0.44x + 0.42x = 0.86x = 830 gives x ≈ 965 < 1000: ruled out."))) + final("Option 2: 6000"),
 [("1", "Slip."), ("3", "The ₹1000 minimum rules out the other case."), ("4", "Slip."), ("5", "Slip.")])
X.q(4, "C", ["Modern_Maths::Probability"], "Medium", "27 equally likely colour triples.",
 steps(("Fail cases", p("All three want white (1 way), all three want black (1), or two or more want the single red (exactly two: 3 × 2 = 6; all three: 1). That is 9 failing triples, so 18 succeed.")),
       ("Probability", p("18/27 = 2/3."))) + final(r"Option 3: \(\tfrac23\)"),
 SLIP("1", "2", "4", "5"), opts=[r"\(\tfrac45\)", r"\(\tfrac79\)", r"\(\tfrac23\)", r"\(\tfrac89\)", r"\(\tfrac13\)"])
X.q(5, "C", ["Arithmetic::Clocks"], "Easy", "The angle grows from 105° at 2:30 to 270° at 3:00.",
 steps(("Angle", p("Minute hand minus hour hand: 105 + 5.5t degrees, t minutes after 2:30.")),
       ("Smaller angle", p("Up to t ≈ 13.6 it rises to 180°, then the smaller angle is 360° minus that, falling to 90° at 3:00."))) + final("Option 3: 90"),
 [("1", "Not reached."), ("2", "That is at 2:30."), ("4", "The hands don’t meet in this window."), ("5", "Not reached.")])
X.q(6, "A", ["Arithmetic::Ratio_and_Proportion"], "Medium", "Count B-bound passengers from each kind of bus.",
 steps(("Non-stop", p("2/3 of buses, all to B: 2/3 of capacity.")), ("Stopping", p("1/3 of buses, 1/3 going on: 1/9.")),
       ("Share", p("(1/9) ÷ (2/3 + 1/9) = 1/7."))) + final(r"Option 1: \(\tfrac17\)"),
 SLIP("2", "3", "4", "5"), q=X.text(6).replace("City C? 7 1", "City C?").strip(),
 opts=[r"\(\tfrac17\)", r"\(\tfrac19\)", r"\(\tfrac13\)", r"\(\tfrac79\)", r"\(\tfrac49\)"])
X.q(7, "C", ["Geometry::Triangles"], "Medium", "AD ∥ BC makes triangles EBC and EAD similar.",
 steps(("EB", p(r"\(\sqrt{1.3^2 - 0.5^2} = 1.2\).")), ("Scale", p("ED/EC = 5, so EA = 6.")),
       ("Route", p("AB = 6 + 1.2 = 7.2; BC = 1.3; CD = 0.5 + 2.5 = 3. Total 11.5 km."))) + final("Option 3: 11.5"), SLIP("1", "2", "4", "5"))
X.q(8, "D", ["Algebra::Functions"], "Hard", "Simplify f/g away from x = ±1, then check x = 1 separately.",
 steps(("General x", p(r"\(\dfrac{f}{g} = \dfrac{x^2 + 1}{(x + 1)^2} \ge \tfrac12\), since \(2(x^2 + 1) - (x + 1)^2 = (x - 1)^2 \ge 0\).")),
       ("x = 1", p("f(1) = 1, g(1) = 3: f/g = 1/3. (At x = −1, g = 0.)")),
       ("Minimum", p("1/3."))) + final(r"Option 4: \(\tfrac13\)"),
 [("1", "The minimum away from x = 1."), ("2", "f/g is never negative."), ("3", "Not reached."), ("5", "Not the minimum.")],
 q=r"Let \(f(x) = \dfrac{x^2 + 1}{x^2 - 1}\) if \(x \ne 1, -1\), and f(x) = 1 if x = 1, −1. Let \(g(x) = \dfrac{x + 1}{x - 1}\) if \(x \ne 1\), and g(x) = 3 if x = 1. What is the minimum possible value of \(\dfrac{f(x)}{g(x)}\)?",
 opts=[r"\(\tfrac12\)", "−1", r"\(\tfrac14\)", r"\(\tfrac13\)", "1"])
X.q(9, "B", ["Arithmetic::Boats_and_Streams"], "Medium", "Find the stream speed first.",
 steps(("Stream", p("12/(5 − c) − 12/(5 + c) = 1 gives c = 1.")), ("Round trip", p("N/4 + N/6 ≥ 2, so N ≥ 4.8 km."))) + final("Option 2: 4.8"), SLIP("1", "3", "4", "5"))
MAGIC = table(["", "", ""], [["3x + 4y", "2x", "2x + y + z"], ["2x²", "4y", "y² + z"], ["y + z", "3x + 2z", "z − 1"]], first_col_header=False)
X.q(10, "B", ["Algebra::Linear_Equations"], "Medium", "Set row, column and diagonal sums equal.",
 steps(("Solve", p("The equal sums force x = 2, y = 3, z = 7 (checked over all small integers).")),
       ("Square", p("Rows: 18 + 4 + 14, 8 + 12 + 16, 10 + 20 + 6, each 36."))) + final("Option 2: 36"), SLIP("1", "3", "4", "5"),
 q=X.text(10).replace("[[IMG:p007_4]]", MAGIC).replace("x, y, and Z", "x, y and z"))
X.q(11, "A", ["Arithmetic::Time_Speed_and_Distance"], "Medium", "Measure everything in tiger-steps.",
 steps(("Speeds", p("A deer step = 1.5 tiger steps. In one ‘beat’ the deer goes 5 × 1.5 = 7.5, the tiger 6: the deer gains 1.5.")),
       ("Gap", p("40 deer steps = 60 tiger steps: 40 beats, so 40 × 5 = 200 deer steps."))) + final("Option 1: 200"),
 [("2", "Ratios suffice."), ("3", "Slip."), ("4", "Slip."), ("5", "Slip.")])

INC = table(["Team size", "Lead gets", "Others get"], [["1", "100%", "—"], ["2", "90%", "70%"], ["3", "80%", "50% each"], ["4", "70%", "40% each"], ["More than 4", "200/n % each", "(n = team size)"]])
X.group("12-14", "Project incentives",
 context=X.G["12-14"]["text"].replace("[[IMG:p008_4]]", INC).replace(" 1. One project", "\n\n1. One project").replace(" 2. Exactly", "\n\n2. Exactly").replace(" 3. Only", "\n\n3. Only"),
 setsol=steps(("Team totals", p("A 2-member team pays 160% of the rating amount, a 3-member team 180%, the 6-member team 200%.")),
              ("C projects", p("Three C projects paid ₹4.8 lakh = 3 × 1.6, so all three are 2-member teams.")),
              ("The rest", p("₹40.2 lakh across the 6-member team and four 3-member teams, with one A*. Only the 6-member team at B (6) plus A* (10.8), A, A (9 each) and B (5.4) on the 3-member teams works."))),
 concept=p("Turn each team size into a payout multiplier, then match totals."))
X.q(12, "E", ["LR::Arrangements"], "Medium", "4.8 = 3 × 1.6.", steps(("Result", p("All three are 2-member teams."))) + final("Option 5"),
 [("1", "Totals 5.4."), ("2", "Only 2-member works."), ("3", "Totals 5.4."), ("4", "Totals 5.2.")])
X.q(13, "A", ["LR::Arrangements"], "Medium", "Test A* on the 6-member team.", steps(("Result", p("Only a 3-member A* team balances the total."))) + final("Option 1"),
 [("2", "The 6-member team is B."), ("3", "2-member teams are C."), ("4", "2-member teams are C."), ("5", "The 6-member team is B.")])
X.q(14, "E", ["LR::Arrangements"], "Medium", "Two 3-member A teams.", steps(("Total", p("2 × 5 × 1.8 = ₹18 lakh."))) + final("Option 5: 18"), SLIP("1", "2", "3", "4"))

X.group("15-17", "A shopping survey",
 context=X.G["15-17"]["text"].replace("buy again.com", "buyagain.com").replace(" 1. Are", "\n\n1. Are").replace(" 2. Specify", "\n\n2. Specify").replace(" 3. How", "\n\n3. How"),
 setsol=steps(("Totals", p("80 men, 160 women; 60 unhappy, 80 happy, 100 neutral.")),
              ("ii", p("Happy shoppers 1 + 1 + 6 = 8 parts = 80, so a part is 10: happy men 20 (10 first-time, 10 returning), neutral men 40, neutral women 60, unhappy women 40, happy women 60, unhappy men 20.")),
              ("iii", p("First-time: happy men 10, neutral men 10, unhappy women 10, other women 20. First-time total 65 gives 15 unhappy men, so 15 happy and 5 neutral first-time women."))),
 concept=p("Fix the totals, then fill the table from the ratio with a known anchor."))
X.q(15, "D", ["LR::Venn_Diagrams"], "Easy", "Happy men = 2 parts.", steps(("Answer", p("20."))) + final("Option 4: 20"), SLIP("1", "2", "3", "5"))
X.q(16, "A", ["LR::Venn_Diagrams"], "Medium", "Compare the first-time counts.",
 steps(("Values", p("Neutral first-time women 5; unhappy first-time women 10; unhappy first-time men 15; neutral first-time men 10; happy returning men 10."))) + final("Option 1"),
 [("2", "10."), ("3", "15."), ("4", "10."), ("5", "10.")])
X.q(17, "C", ["LR::Venn_Diagrams"], "Easy", "Every cell was fixed above.", steps(("Result", p("All are determined."))) + final("Option 3"),
 [("1", "10."), ("2", "50."), ("4", "30."), ("5", "10.")])

X.q(18, "A", ["Geometry::Mensuration"], "Easy", "Three faces meeting at a corner are painted.",
 steps(("Unpainted", p("Peel one layer off each painted face: 5 × 5 × 5 = 125."))) + final("Option 1: 125"),
 [("2", "Slip."), ("3", "Slip."), ("4", "Slip."), ("5", "Slip.")])
X.q(19, "A", ["Geometry::Triangles"], "Medium", "With AB = 1, the other two integer sides must be equal.",
 steps(("Sides", p("|BC − CA| < 1 forces BC = CA = n ≥ 2: isosceles.")),
       ("Angle", p(r"CD is the altitude; sin ∠ACD = ½ ÷ n, largest at n = 2: \(\sin^{-1}(0.25) \approx 14.5^\circ\)."))) + final("Option 1: 15"),
 SLIP("2", "3", "4", "5"))
X.q(20, "E", ["Algebra::Inequalities"], "Medium", "Factor x² − y² = 20.",
 steps(("x, y", p("(x − y)(x + y) = 20 with same parity: 2 × 10, so x = 6, y = 4.")),
       ("z", p("64 − 72 − 4z ≥ −12 gives z ≤ 1, so z = 1."))) + final("Option 5: 1"),
 [("1", "z is fixed."), ("2", "Too big."), ("3", "Enough is given."), ("4", "Too big.")],
 q=r"Find z, if it is known that:" "\n\n" r"a: \(-y^2 + x^2 = 20\)" "\n\n" r"b: \(y^3 - 2x^2 - 4z \ge -12\)" "\n\n" "c: x, y and z are all positive integers")
X.q(21, "E", ["LR::Coding_Decoding"], "Medium", "Try k = 6 on ‘flight’.",
 steps(("Swap", p("‘flight’ has 6 letters < 2k, so it is reversed: ‘thgilf’.")), ("Shift by 6", p("t → z, h → n, g → m, i → o, l → r, f → l: ‘znmorl’."))) + final("Option 5: 6"),
 SLIP("1", "2", "3", "4"))

X.group("22-24", "Patients’ height, weight and age",
 context=X.G["22-24"]["text"].replace("[[IMG:p014_4]]", F.BUBBLES),
 setsol=steps(("BMI", p("Weight ÷ (height in m)². For example 77 kg at 170 cm: 77 ÷ 2.89 ≈ 26.6."))),
 concept=p("Read colour for gender, position for height and weight, size for age; compute BMI only for the points the question needs."))
X.q(22, "A", ["DI::Graphs_and_Charts"], "Medium", "Women at 50 kg or more: five bubbles.",
 steps(("Ages", p("About 50, 50, 65, 65 and 80: average ≈ 62."))) + final("Option 1: 62"), SLIP("2", "3", "4", "5"))
X.q(23, "D", ["DI::Graphs_and_Charts"], "Medium", "Heavy and short.",
 steps(("Candidates", p("77 kg at 170 cm ≈ 26.6; 69 kg at 160 cm ≈ 27.0. Highest ≈ 27."))) + final("Option 4: 27"),
 [("1", "Too low."), ("2", "No one is that heavy for their height."), ("3", "Too high."), ("5", "Too low.")])
X.q(24, "A", ["DI::Graphs_and_Charts"], "Medium", "The biggest bubbles are about 80.",
 steps(("Oldest", p("41 kg at 150 cm: BMI 18.2, underweight. 61 kg at 175 cm: BMI ≈ 19.9, normal."))) + final("Option 1: 20"), SLIP("2", "3", "4", "5"))

X.q(25, "D", ["Geometry::Trigonometry"], "Medium", "Let ED = d.",
 steps(("Heights", p(r"CD = d/√3, BD = d, AD = d√3.")),
       ("Ratio", p(r"AB : BC : CD = \(d(\sqrt3 - 1) : d(1 - \tfrac{1}{\sqrt3}) : \tfrac{d}{\sqrt3}\); multiply by √3: \((3 - \sqrt3) : (\sqrt3 - 1) : 1\)."))) + final("Option 4"),
 SLIP("1", "2", "3", "5"),
 opts=[r"\((3 + \sqrt3) : (1 + \sqrt3) : 1\)", r"\((3 - \sqrt3) : 1 : (\sqrt3 - 1)\)", "1 : 1 : 1", r"\((3 - \sqrt3) : (\sqrt3 - 1) : 1\)", r"\((\sqrt3 - 1) : 1 : (3 - \sqrt3)\)"])
X.q(26, "E", ["Geometry::Circles"], "Hard", r"R has radius √3 and is centred at the midpoint of the two centres.",
 steps(("Chord", p(r"AB = 2√3, so R has radius √3.")),
       ("Overlap", p(r"R ∩ P = the half of R on P’s side (half-disc, \(\tfrac{3\pi}{2}\)) plus the part of R on the far side that is inside P: a segment of P cut by AB, \(\tfrac{4\pi}{3} - \sqrt3\).")),
       ("Total", p(r"\(\tfrac{3\pi}{2} + \tfrac{4\pi}{3} - \sqrt3 = \tfrac{17\pi}{6} - \sqrt3\) (≈ 7.17, confirmed numerically)."))) + final("Option 5"),
 SLIP("1", "2", "3", "4"),
 opts=[r"\(\tfrac{8\pi}{3} - 2\sqrt3\)", r"\(\tfrac{8\pi}{3}\)", r"\(\tfrac{13\pi}{3} - \sqrt3\)", r"\(\tfrac{17\pi}{6} - 2\sqrt3\)", r"\(\tfrac{17\pi}{6} - \sqrt3\)"])
X.q(27, "D", ["Number_System::HCF_and_LCM"], "Easy", "LCM of 60, 90, 40, 80 seconds.",
 steps(("Next meeting", p("LCM = 720 s = 12 min, before 4:30.")), ("Laps", p("12 + 8 + 18 + 9 = 47."))) + final("Option 4: 47"),
 [("1", "Slip."), ("2", "Slip."), ("3", "They meet at 4:12."), ("5", "Slip.")])
X.q(28, "E", ["Number_System::Divisibility"], "Medium", "Divisible by 2·3·5·7·11·13 = 30030.",
 steps(("Form", p("Ends in 0 (2 and 5) and is a multiple of 1001 = 7·11·13, so it reads abcabc. With ‘…42_’ it is 420420, which is also divisible by 3.")),
       ("First digit", p("4."))) + final("Option 5: 4"), SLIP("1", "2", "3", "4"))
