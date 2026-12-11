# -*- coding: utf-8 -*-
# XAT 2024: Quantitative Ability & DI (Q1–28). Decision Making, VALR and GK: x2024_dm.py, x2024_valr.py, x2024_gk.py.
from fmt import steps, final, trap, table, p
from xatlib import Xat
import x2024_figs as F

X = Xat(2024)
SLIP = lambda *o: [(x, "Does not satisfy the conditions.") for x in o]

X.q(1, "D", ["Arithmetic::Linear_Equations"], "Medium",
 "Write the two ‘twice’ statements as equations in the original Science (S) and Arts (A) counts.",
 steps(("After the first switch", p("Arts falls to A − 20 and Science is twice that: S = 2(A − 20).")),
       ("After the second switch", p("Science falls to S − 45 and Arts is twice that: A − 20 = 2(S − 45).")),
       ("Solve", p("S = 2(2S − 90) gives S = 60, so A = 50.")),
       ("Economics", p("Arts students (30) and all MatEco students (20 + 45 = 65) take Economics: 95."))) + final("Option 4: 95"),
 [("1", "Counts only the Science switchers."), ("2", "Counts only MatEco."), ("3", "Forgets some of the Arts students."), ("5", "95 is listed.")])

X.q(2, "D", ["Arithmetic::Progressions"], "Medium",
 "Let the classes be a, a + d, …, a + 9d.",
 steps(("Condition 1", p("5a + 10d = 2(5a + 35d), so a = −12d.")),
       ("Condition 2", p("4a + 6d = 462 → −48d + 6d = 462 → d = −11, a = 132.")),
       ("Class VI", p("a + 5d = 132 − 55 = 77."))) + final("Option 4: 77"),
 [("1", "Not a class size here."), ("2", "That is Class V."), ("3", "Not a class size here."), ("5", "77 is listed.")])

X.q(3, "D", ["Arithmetic::Time_Speed_and_Distance"], "Medium",
 "Going 100 km/h faster saves 2 hours on 11,200 km.",
 steps(("Planned speed", p(r"\(\dfrac{11200}{v} - \dfrac{11200}{v + 100} = 2\) gives \(v(v + 100) = 560000\), so v = 700 km/h and the planned flight was 16 h.")),
       ("At v + 350", p("11200 ÷ 1050 = 10 h 40 min.")),
       ("Arrival", p("Departure 9:30 AM + 10 h 40 min = 8:10 PM."))) + final("Option 4: 8:10 PM"),
 [("1", "That is the actual arrival at +100 km/h."), ("2", "Wrong departure time."), ("3", "Ignores the delay."), ("5", "Slip.")])

X.q(4, "A", ["Algebra::Logarithms"], "Medium",
 r"Change \(\log_{25}\) to base 5.",
 steps(("Rewrite", p(r"\(2\log_{25}(2x - 4) = \log_5(2x - 4)\).")),
       ("Equate", p("x − 2 = 2x − 4, so x = 2.")),
       ("Check", p(r"At x = 2 both arguments are 0 and the logs are undefined. No solution."))) + final("Option 1: 0") +
 trap("Always check that the root keeps every log’s argument positive."),
 [("2", "x = 2 makes the logs undefined."), ("3", "Only one candidate exists."), ("4", "Only one candidate exists."), ("5", "The equation is linear after simplifying.")],
 q=r"Consider the equation \(\log_5(x - 2) = 2\log_{25}(2x - 4)\), where x is a real number. For how many different values of x does the given equation hold?")

X.q(5, "D", ["Arithmetic::Profit_and_Loss"], "Easy",
 "Sell as many of the 480 tickets as possible at ₹250.",
 steps(("Tickets", p("80% of 3 × 200 = 480 tickets.")),
       ("Best case", p("Fill both ₹250 shows (400 seats) and sell the other 80 at ₹200: ₹1,16,000.")),
       ("Costs", p("₹10,000 + 3 × ₹5000 = ₹25,000. Profit ₹91,000."))) + final("Option 4: Rs. 91,000"),
 [("1", "Ignores the costs."), ("2", "Not the maximum."), ("3", "Leaves out the per-show cost."), ("5", "That is revenue.")])

X.q(6, "B", ["Algebra::Maxima_and_Minima"], "Medium",
 "Price p (multiple of 10, at least 120) sells 300 − (p − 160) plates.",
 steps(("Profit", p("(p − 120)(460 − p), largest near p = 290.")),
       ("Check limits", p("At p = 290: 170 plates, under the 400 cap. Profit 170 × 170 = ₹28,900."))) + final("Option 2: Rs. 28,900"),
 [("1", "Not the maximum."), ("3", "Ignores the cost per plate."), ("4", "Uses revenue, not profit."), ("5", "28,900 is listed.")])

X.q(7, "A", ["Geometry::Circles"], "Medium",
 "The pond’s centre is the base’s midpoint; its radius is the distance to an equal side.",
 steps(("Equal side", p(r"\(\sqrt{150^2 + 200^2} = 250\) ft.")),
       ("Radius", p("Area of the half triangle = ½ × 150 × 200 = ½ × 250 × r, so r = 120 ft.")),
       ("Outside half", p(r"\(\tfrac12\pi \cdot 120^2 \approx 22{,}619\) sq ft × ₹1400 ≈ ₹3.17 crore."))) + final("Option 1: Rs. 3,16,80,000"),
 [("2", "Wrong radius."), ("3", "Pays for the whole pond."), ("4", "Wrong radius."), ("5", "Slip.")])

X.q(8, "A", ["Geometry::Triangles"], "Hard",
 "Rivu stands at a right angle, so he lies on the circle with Raju–Ratan as diameter.",
 steps(("Set up", p("Raju–Ratan is the ground’s length L (the hypotenuse). If the legs are a and b, then a² + b² = L² and the time is (a + b + L)/10 + 3 + 2 seconds.")),
       ("I alone", p(r"L = 80 and Rivu is 25 m from the Raju–Ratan line, so ab = 80 × 25 = 2000. Then \(a + b = \sqrt{6400 + 4000} \approx 102\) m, and the time ≈ 18.2 + 5 = 23.2 s. Sufficient.")),
       ("II alone", p("ab = 2000, but L is unknown, so a + b is not fixed. Not sufficient."))) + final("Option 1"),
 [("2", "The length of the ground is missing."), ("3", "II alone fails."), ("4", "I alone suffices."), ("5", "I alone suffices.")])

X.q(9, "C", ["Number_System::HCF_and_LCM"], "Medium",
 "990 = 2·3²·5·11, 6930 = 2·3²·5·7·11, 550 = 2·5²·11, 110 = 2·5·11.",
 steps(("From the LCM", p("The number must contain 7 and divides 6930.")),
       ("From the GCD", p("It must contain 2, 5 and 11 but not 5².")),
       ("Smallest", p("2 × 5 × 7 × 11 = 770 (any power of 3 up to 3² is allowed; none is needed). Digit sum 14."))) + final("Option 3: 14"),
 [("1", "Slip."), ("2", "That is 2310 with a 3."), ("4", "That is 6930."), ("5", "14 is listed.")])

X.q(10, "D", ["Algebra::Polynomials"], "Easy",
 "Try x = 3.",
 steps(("Factor", p(r"\(P(3) = 54 - 99 + 51 - 6 = 0\), and \(P(x) = (x - 3)(2x - 1)(x - 2)\).")),
       ("Radii", p("3, 2, ½.")),
       ("Areas", p("9 : 4 : ¼ = 36 : 16 : 1."))) + final("Option 4: 36:16:1"),
 [("1", "Ratio of radii, roughly."), ("2", "Squares the wrong radii."), ("3", "Slip."), ("5", "36:16:1 is listed.")],
 q=r"The roots of the polynomial \(P(x) = 2x^3 - 11x^2 + 17x - 6\) are the radii of three concentric circles. The ratio of their areas, when arranged from the largest to the smallest, is:")

X.q(11, "B", ["Modern_Maths::Permutations_and_Combinations"], "Medium",
 "Let v and n be the gluten-free vegetarian and non-vegetarian counts.",
 steps(("Equation", p(r"\(\binom{16}{2}\binom{9}{3} = 12\binom{v}{2}n\): 120 × 84 = 10080, so \(\binom{v}{2}n = 840\).")),
       ("Options", p("v = 16, n = 7 (120 × 7) or v = 15, n = 8 (105 × 8).")),
       ("Gluten", p("Either way 25 − 23 = 2 items contain gluten."))) + final("Option 2: 2"),
 SLIP("1", "3", "4", "5"))

X.q(12, "C", ["Geometry::Coordinate_Geometry"], "Medium",
 "Coinciding lines have proportional coefficients.",
 steps(("Ratio", p(r"\(\dfrac{q}{3} = \dfrac{r}{21} = \dfrac{-7}{p} = t\), so q = 3t, r = 21t, p = −7/t.")),
       ("t > 0", p("q, r positive with r = 7q > q; p negative. Largest is r.")),
       ("t < 0", p("q, r negative with r < q; p positive. Largest is p.")),
       ("So", p("q is never the largest."))) + final("Option 3"),
 [("1", "Always true."), ("2", "True when t < 0."), ("4", "Always true."), ("5", "Always true.")],
 q=r"Consider the system of two linear equations: \(3x + 21y + p = 0\) and \(qx + ry - 7 = 0\), where p, q and r are real numbers." "\n\n" "Which of the following statements DEFINITELY CONTRADICTS the fact that the lines represented by the two equations are coinciding?")

X.q(13, "E", ["Number_System::Divisibility"], "Medium",
 "abbb = 1000a + 111b.",
 steps(("Reduce", p("a always divides 1000a, so we need a | 111b = 3 × 37 × b.")),
       ("37", p("a ≤ 9 shares no factor with 37, so a | 111b exactly when a | 3b.")),
       ("Check", p("A brute-force check over all a, b confirms: 3b divisible by a is necessary and sufficient."))) + final("Option 5"),
 [("1", "Sufficient, not necessary (a = 3, b = 1 works)."), ("2", "Sufficient, not necessary."), ("3", "Necessary but not sufficient (a = 7, b = 1)."),
  ("4", "Necessary but not sufficient (a = 9, b = 1).")])

X.q(14, "B", ["Geometry::Circles"], "Medium",
 "Put B at the origin: the circles’ centres are (r, r) and (3r, r).",
 steps(("Hypotenuse", p("AC: 3x + 4y = 72.")),
       ("Tangency", p(r"Distance from (3r, r) to AC is r: \(\dfrac{72 - 9r - 4r}{5} = r\), so 72 = 18r.")),
       ("r", p("r = 4 cm."))) + final("Option 2: 4 cm"),
 [("1", "Slip."), ("3", "Slip."), ("4", "Slip."), ("5", "4 cm is listed.")],
 q=X.text(14).replace("[[IMG:p010_5]]", F.CIRCLES))

X.q(15, "A", ["Number_System::Fractions"], "Medium",
 "The third box holds 1 − 1/3 − k/5 of the jewels.",
 steps(("k", p("k = 1 leaves 7/15, k = 2 leaves 4/15, k = 3 leaves 1/15; k ≥ 4 leaves nothing.")),
       ("Whole number", p("66 must be that fraction of a whole number: 66 × 15/7 and 66 × 15/4 are not integers; 66 × 15 = 990 is."))) + final("Option 1: 990"),
 [("2", "Not consistent with any k."), ("3", "Not consistent."), ("4", "Not consistent."), ("5", "Only k = 3 works.")])

X.group("16-17", "Aman’s vegetable shopping",
 setsol=steps(("Equations", p("5c + 4p = 80 and 4c + 5o = 93, all positive integers.")),
              ("Solve", p("c must make 80 − 5c divisible by 4 and 93 − 4c divisible by 5: c = 12, p = 5, o = 9."))),
 concept=p("Use divisibility to pin down integer prices."))
X.q(16, "E", ["Algebra::Linear_Equations"], "Easy", "Onion is ₹9 a kg.",
 steps(("Buy", p("11 kg = ₹99, leaving ₹1."))) + final("Option 5: Rs. 1"), SLIP("1", "2", "3", "4"))
X.q(17, "A", ["Modern_Maths::Probability"], "Medium", "9x + 5y ≤ 100 and the remainder is below ₹5.",
 steps(("Combos", p("(x onion, y potato): (1, 18), (2, 16), (3, 14), (4, 12), (5, 11), (6, 9), (7, 7), (8, 5), (9, 3), (10, 2): ten ways.")),
       ("More onion", p("(8, 5), (9, 3), (10, 2): 3 of 10."))) + final("Option 1: 3/10"),
 [("2", "Slip."), ("3", "Slip."), ("4", "Slip."), ("5", "Counts (7, 7).")],
 opts=[r"\(\tfrac{3}{10}\)", r"\(\tfrac{5}{6}\)", r"\(\tfrac{2}{9}\)", r"\(\tfrac{7}{20}\)", r"\(\tfrac{4}{10}\)"])

EXP = table(["Expertise", "Applicants"], [
    ["Data analysis (DA)", "12"], ["Database handling (DH)", "5"], ["Coding (C)", "7"], ["DA and DH", "2"],
    ["DH and C", "3"], ["DA and C", "6"], ["All three", "x"]])
X.group("18-19", "Data analyst applicants",
 context=X.G["18-19"]["text"].replace("2 × 8 table", "table").replace("[[IMG:p012_5]]", EXP),
 setsol=steps(("Exactly-one regions", p("Coding only = 7 − 3 − 6 + x = x − 2, so x ≥ 2.")),
              ("Pairs", p("Data analysis and database handling only = 2 − x ≥ 0, so x ≤ 2. Hence x = 2.")),
              ("Union", p("12 + 5 + 7 − 2 − 3 − 6 + 2 = 15 with some expertise; 41 − 15 = 26 with none."))),
 concept=p("Every region of a Venn diagram must be non-negative; those limits often fix the unknown."))
X.q(18, "B", ["LR::Venn_Diagrams"], "Medium", "Check that every region is non-negative.",
 steps(("Limits", p("x ≥ 2 from Coding only; x ≤ 2 from the first pair."))) + final("Option 2: 2 only"),
 [("1", "0 and 1 make Coding only negative."), ("3", "Coding only would be −1."), ("4", "Both make a region negative."), ("5", "1 fails.")])
X.q(19, "C", ["LR::Venn_Diagrams"], "Easy", "Inclusion–exclusion with x = 2.",
 steps(("Count", p("41 − 15 = 26."))) + final("Option 3: 26"), [("1", "x is fixed."), ("2", "Slip."), ("4", "Uses x = 1."), ("5", "Uses x = 0.")])

X.group("20-22", "Teachers’ experience: a five-number summary",
 setsol=steps(("A", p("The minimum is 2 and no recorded value is 2, so A = 2.")),
              ("Order", p("Sorted, the list starts 2, 5, 6, 7, … The lower hinge is the mean of the 3rd and 4th values (6.5) and the median, the 7th value, is 12; B must keep both in place.")),
              ("Range of B", p("Trying every B: the summary holds exactly for B = 7, 8, 9, 10, 11, 12."))),
 concept=p("Write the sorted list with the unknowns, then test each candidate against every summary figure."))
X.q(20, "C", ["Arithmetic::Averages"], "Medium", "B can be 7 to 12.",
 steps(("Check", p("Of the options only 8 lies in 7–12."))) + final("Option 3: 8"),
 [("1", "A is 2 and B > A."), ("2", "Shifts the lower hinge."), ("4", "Changes the median."), ("5", "Changes the upper hinge.")])
X.q(21, "E", ["Arithmetic::Averages"], "Medium", "The other eleven sum to 171.",
 steps(("Average", p("(171 + 2 + B)/13 = 14 needs B = 9, which is allowed."))) + final("Option 5: 14"),
 [("1", "Needs B = −17."), ("2", "B would not be a whole number."), ("3", "Needs B = −4."), ("4", "B would not be a whole number.")])
X.q(22, "C", ["Arithmetic::Averages"], "Hard", "The corrected total is 15 × 13 = 195.",
 steps(("Equation", p("171 + 2 + B + v = 195, where v is the value recorded at half its size (it doubles, adding v). So B + v = 22.")),
       ("Search", p("B is 7–12 and v is one of the recorded values: only v = 12, B = 10 works."))) + final("Option 3: 10"),
 SLIP("1", "2", "4", "5"))

RR = table(["Over", "Run rate"], [["N − 2", "8.00"], ["N", "7.43"], ["N + 2", "8.11"], ["N + 4", "8.45"], ["N + 6", "8.08"]])
X.group("23-25", "Run rates in a T20 innings",
 context=X.G["23-25"]["text"].replace("[[IMG:p015_5]]", RR),
 setsol=steps(("Totals", p("Runs after k overs = k × rate, a whole number between 6k and 15k. Only N = 7 makes all five work: 40 after 5, 52 after 7, 73 after 9, 93 after 11, 105 after 13.")),
              ("Pairs", p("Overs 6–7: 12 (each exactly 6). 8–9: 21. 10–11: 20. 12–13: 12 (each 6)."))),
 concept=p("Turn rounded averages into exact totals, then test each N."))
X.q(23, "A", ["DI::Data_Tables"], "Medium", "7.43 × N must be close to a whole number.",
 steps(("Check", p("N = 7 gives 52.01 ≈ 52 and fits every row; the others fail."))) + final("Option 1: 7"), SLIP("2", "3", "4", "5"))
X.q(24, "D", ["DI::Data_Tables"], "Medium", "Overs 8 + 9 = 21 and 10 + 11 = 20.",
 steps(("9 and 10", p("Over 9 can be 6–15 and over 10 can be 6–14, so 22 is possible.")),
       ("Others", p("6 + 7 = 12; 7 + 8 ≤ 21; 8 + 9 = 21; 10 + 11 = 20."))) + final("Option 4: 9 and 10"),
 [("1", "Exactly 12."), ("2", "At most 21."), ("3", "Exactly 21."), ("5", "Exactly 20.")])
X.q(25, "A", ["DI::Data_Tables"], "Medium", "Overs 6 and 7 total 12 with each at least 6.",
 steps(("So", p("Over 7 must be 6, the lowest possible."))) + final("Option 1: 7"),
 [("2", "Could be 6–15."), ("3", "Could be 6–15."), ("4", "Could be 6–14."), ("5", "Could be 6–14.")])

X.group("26-28", "Five discount coupons",
 setsol=steps(("Ranges", table(["Coupon", "Discount"], [["A", "250 (spend ≥ 1200)"], ["B", "15%, 75–300 (spend ≥ 500)"], ["C", "100 (spend ≥ 600)"],
                                                        ["D", "10%, 25–100 (spend ≥ 250)"], ["E", "50 (spend ≥ 200)"]]))),
 concept=p("List each coupon’s possible discount range, then test combinations."))
X.q(26, "E", ["Arithmetic::Percentages"], "Medium", "Which three-plus-one leaves room for 710?",
 steps(("Without E", p("250 + 100 + B + D = 710 needs B + D = 360: e.g. 300 + 60. Possible.")),
       ("Others", p("Without A: at most 300 + 100 + 100 + 50 = 550. Without B: at most 500. Without C: B + D = 410 > 400. Without D: B = 310 > 300."))) + final("Option 5: Coupon E"),
 [("1", "Total can’t reach 710."), ("2", "Total can’t reach 710."), ("3", "Needs B + D = 410."), ("4", "Needs B = 310.")])
X.q(27, "B", ["Arithmetic::Percentages"], "Hard", "D is never the best coupon, so the four are A, B, C, E.",
 steps(("D", p("Below ₹500, E’s ₹50 beats D’s 10%; from ₹500, B’s 15% beats it.")),
       ("Cheapest optimal spends", p("A at 1200, B at 500, C at 600, E at 200.")),
       ("Total", p("₹2500."))) + final("Option 2: Rs. 2500"),
 [("1", "Uses an impossible spend."), ("3", "Not minimal."), ("4", "Not minimal."), ("5", "Includes D, which is never optimal.")])
X.q(28, "D", ["Arithmetic::Percentages"], "Hard", "Split the ₹4300 to collect as many large discounts as possible.",
 steps(("Plan", p("A ₹1300 bill (1000 + 300) gets A’s ₹250; a ₹2000 bill gets B’s full ₹300; the last ₹1000 bill gets B’s ₹150.")),
       ("Total", p("250 + 300 + 150 = ₹700; checking every split confirms this is the maximum."))) + final("Option 4: Rs. 700"),
 [("1", "Not the best split."), ("2", "Not the best split."), ("3", "Not the best split."), ("5", "700 is listed.")])

import x2024_dm, x2024_valr, x2024_gk  # noqa: E402,F401
