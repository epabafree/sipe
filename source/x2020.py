# -*- coding: utf-8 -*-
# XAT 2020: Quantitative Ability & DI (Q48–75). VALR, Decision Making and GK: x2020_valr.py, x2020_dm.py, x2020_gk.py.
from fmt import steps, final, trap, table, p
from xatlib import Xat
import x2020_figs as F

X = Xat(2020)
SLIP = lambda *o: [(x, "Does not satisfy the conditions.") for x in o]

X.q(48, "C", ["Arithmetic::Percentages"], "Easy", "Find each friend’s messages, then their jokes.",
 steps(("Messages", p("Bina 180, Divya 120, Anita = Chaitra = 150.")),
       ("Jokes", p("Anita 90, Bina 72, Chaitra 120, Divya 60: 342 in all.")),
       ("Share", p("(90 + 120)/342 ≈ 61.4%."))) + final("Option 3: 61.4"),
 [("1", "Slip."), ("2", "That is Bina and Divya’s share."), ("4", "Slip."), ("5", "Slip.")])
X.q(49, "C", ["Algebra::Functions"], "Easy", "Work inside out.",
 steps(("5 ⊙ 2", p("(5 + 2) × 2 = 14.")), ("14 ⊙ 5", p("(14 + 5) × 5 = 95."))) + final("Option 3: 95"), SLIP("1", "2", "4", "5"),
 q="If A ⊙ B = (A + B) × B, then what is (5 ⊙ 2) ⊙ 5?")
X.q(50, "A", ["Arithmetic::Time_Speed_and_Distance"], "Medium", "Put the start at the origin.",
 steps(("Landmarks", p("Tower 5 km east (Shyam after 15 min); banyan 5 km north (Ram after 30 min).")),
       ("Stop", p(r"After t hours they are \(\sqrt{(10t)^2 + (20t)^2} = 10\sqrt5\,t = 50\) km apart: \(t = \sqrt5\). Shyam is \(20\sqrt5\) km east.")),
       ("Distance", p(r"\(\sqrt{(20\sqrt5)^2 + 5^2} = \sqrt{2025} = 45\) km."))) + final("Option 1: 45"), SLIP("2", "3", "4", "5"),
 opts=["45", r"\(20\sqrt5 - 5\)", r"\(20\sqrt5 + 5\)", r"\(\tfrac{115}{3}\)", r"\(5\sqrt{21}\)"])
X.q(51, "D", ["Geometry::Similar_Triangles"], "Medium", "Crossed ladders: 1/h = 1/a + 1/b.",
 steps(("Formula", p(r"Similar triangles give \(CC' = \dfrac{60 \times 40}{60 + 40} = 24\) ft, whatever the distance AB."))) + final("Option 4: 24"),
 [("1", "Slip."), ("2", "Slip."), ("3", "The average, not the harmonic form."), ("5", "AB cancels out.")])
X.q(52, "A", ["Arithmetic::Progressions"], "Medium", "Stones every 5 m: 41 per side, the first at the start.",
 steps(("One side", p("Stones at 5, 10, …, 200 m each need a round trip: 2 × 5(1 + 2 + … + 40) = 8200 m.")),
       ("Both sides", p("16,400 m; he ends back at the start."))) + final("Option 1: 16400 metres"),
 [("2", "One way, one side."), ("3", "Slip."), ("4", "Counts one stone too few."), ("5", "One side only.")])
X.q(53, "B", ["Geometry::Mensuration"], "Easy", "Average depth 2.5 m.",
 steps(("Volume", p("50 × 25 × 2.5 = 3125 m³."))) + final("Option 2: 3125"),
 [("1", "Uses 2 m."), ("3", "Uses 3 m."), ("4", "Slip."), ("5", "Uses 1 m.")])
X.q(54, "E", ["Number_System::Linear_Diophantine"], "Hard", "Each buyer spends the same; one has the ₹1000 bag.",
 steps(("Shares", p("Total = 1000 + 750 + 200m must be 3 × each share.")),
       ("Smallest m", p("Try small m: m = 7 gives 3150 = 3 × 1050. The large-bag buyer adds one small bag (1050); the others make 1050 from 4 mediums + 5 smalls and 3 mediums + 9 smalls."))) + final("Option 5: 7"),
 SLIP("1", "2", "3", "4"))
X.q(55, "E", ["Geometry::Circles"], "Medium", "A 60° chord of 12 cm makes OAB equilateral: r = 12.",
 steps(("Lengths", p(r"OP = \(6\sqrt3 \approx 10.39\); OM = 12, so OQ = 24 and PQ ≈ 13.61.")),
       ("Region", p(r"Triangle AQB (½ × 12 × 13.61 ≈ 81.6) minus the segment AMB (\(\tfrac12 \cdot 144(\tfrac{\pi}{3} - \tfrac{\sqrt3}{2}) \approx 13.0\)).")),
       ("Area", p("≈ 68.6, closest to 69 cm²."))) + final("Option 5: 69"), SLIP("1", "2", "3", "4"),
 q=X.text(55).replace("an angle of at", "an angle of 60° at").replace("(in cm ): 2", "(in cm²):").replace("[[IMG:p024_5]]", F.CIRCLE))

REV = table(["Year", "P", "Q", "R", "S"], [["2015", "150", "125", "150", "100"], ["2016", "175", "140", "160", "120"], ["2017", "200", "180", "180", "140"],
                                          ["2018", "250", "210", "200", "170"], ["2019", "250", "220", "240", "180"]])
X.group("56-58", "Four companies’ revenues",
 context=X.G["56-58"]["text"].replace("[[IMG:p024_6]]", REV + "\n\nRevenue in Rs. lakhs."),
 concept=p("Check growth rates as ratios, not differences; for ‘cannot be true’, test each option against every allowed case."))
X.q(56, "D", ["DI::Data_Tables"], "Easy", "Largest single-year jump in percentage terms.",
 steps(("Best per company", p("P 25% (2017–18); Q 28.6% (2016–17); R 20% (2018–19); S 21.4% (2017–18)."))) + final("Option 4: Q"),
 [("1", "25%."), ("2", "No tie."), ("3", "20%."), ("5", "21.4%.")])
X.q(57, "D", ["DI::Data_Tables"], "Medium", "Which series becomes an AP after changing one value?",
 steps(("P", p("150, 175, 200, (225), 250: the 2018 figure is off.")), ("S", p("100, 120, 140, (160), 180: again 2018.")),
       ("Q, R", p("No single change makes them an AP."))) + final("Option 4: P or S"),
 [("1", "R can’t be fixed."), ("2", "P also works."), ("3", "R can’t be fixed."), ("5", "S also works.")])
X.q(58, "A", ["DI::Data_Tables"], "Hard", "If all four rose 25%, the increase would be 30 + 25 + 30 + 20 = 105.",
 steps(("50% company", p("A 50% rise instead of 25% adds 2015 revenue × (1/3 − 1/5) = 2/15 of it. 125 − 105 = 20, so its 2015 revenue is 150: P or R.")),
       ("Increases", p("If P: 50, 25, 30, 20. If R: 30, 25, 50, 20. All four differ either way, so A can’t be true."))) + final("Option 1"),
 [("2", "Possible: both 100 if R is the 50% company and Q 25%."), ("3", "True in both cases."), ("4", "True: either could be the one."), ("5", "True in both cases.")])

X.q(59, "C", ["Arithmetic::Ratio_and_Proportion"], "Medium", "Let the defectives be c of 6, t of 5, r of 4.",
 steps(("Condition", p("(c + t + r)/15 = 2t/5, so c + r = 5t.")),
       ("Order", p("t/5 < c/6 < r/4. t = 1 gives c + r = 5 with c ≥ 2 and r/4 > c/6: c = 2, r = 3. t ≥ 2 needs c + r ≥ 10, impossible with c/6 < r/4 ≤ 1."))) + final("Option 3: exactly 3"),
 SLIP("1", "2", "4", "5"))
X.q(60, "C", ["Number_System::Surds"], "Medium", "Simplify each one.",
 steps(("A", p(r"\(\tfrac{\pi}{2}(\tfrac1\pi + 1) - \tfrac\pi2 = \tfrac12\).")), ("B", p("Pairs sin²k° + sin²(90 − k)° = 1: total 44.5.")),
       ("C", p(r"\(\sqrt2(3\sqrt2 - \tfrac{4}{\sqrt2}) + \sqrt3 = 2 + \sqrt3\): irrational.")), ("D", p(r"\(\tfrac{9}{3} + \tfrac{22}{7}\): rational.")),
       ("E", p(r"\((4 - \pi) \cdot \dfrac{1}{1 - \pi/4} = 4\)."))) + final("Option 3"),
 [("1", "Equals ½."), ("2", "Equals 44.5."), ("4", "Rational."), ("5", "Equals 4.")],
 opts=[r"\(\tfrac{\pi}{2}\left[\tfrac{1}{\pi} + 1\right] - \tfrac{\pi}{2}\)", r"\(\sin^2 1^\circ + \sin^2 2^\circ + \dots + \sin^2 89^\circ\)",
       r"\(\sqrt2\left(3\sqrt2 - \tfrac{4}{\sqrt2}\right) + \sqrt3\)", r"\(\tfrac{\sqrt[3]{729}}{3} + \tfrac{22}{7}\)",
       r"\((4 - \pi)\left[1 + \tfrac{\pi}{4} + (\tfrac{\pi}{4})^2 + \dots\right]\)" " (infinite terms)"])
X.q(61, "D", ["Geometry::Circles"], "Hard", "Centres must stay 1.25 m from every side.",
 steps(("Usable length", p("Along a 50 m diagonal (direction 4 : 3), a centre needs to be at least 1.25/0.6 ≈ 2.08 m from each corner: about 45.8 m usable.")),
       ("Per diagonal", p("Spacing 2.5 m with one circle at the centre: 9 on each side plus the centre = 19.")),
       ("Both", p("19 + 18 (sharing the centre) = 37. The circles nearest the centre on different diagonals are 3 m apart, so they don’t overlap."))) + final("Option 4: 37"),
 SLIP("1", "2", "3", "5"))
X.q(62, "E", ["Arithmetic::Time_Speed_and_Distance"], "Hard", "Track the gap hour by hour.",
 steps(("Set up", p("The tortoise takes 12 hours; the hare makes a 12 km round trip every hour.")),
       ("Count", p("Solving |hare − tortoise| = 1 on each straight stretch gives 40 distinct moments, including the two instants when the hare is at O and the tortoise is 1 km away (t = 1 h and t = 11 h)."))) + final("Option 5: 40"),
 SLIP("1", "2", "3", "4"))
X.q(63, "B", ["Algebra::Inequalities"], "Medium", "A big A² term pays; B⁴ costs.",
 steps(("B and A", p("B = 0 and A = 1 (2A + B ≤ 2) maximise 15A² − 3B⁴.")),
       ("C and D", p("C ≤ 12 − 4 = 8 and D ≤ 15 − 3 = 12; both add to Z, so D = 12."))) + final("Option 2: 12"),
 [("1", "D ≤ 15 − 3A."), ("3", "D adds to Z."), ("4", "Not the max."), ("5", "Not the max.")],
 q=r"Consider four non-negative integers A, B, C and D, and \(Z = 15A^2 - 3B^4 + C + 0.5D\). All of the following must hold:" "\n\n" r"(i) \(2A + B \le 2\)" "\n\n" r"(ii) \(4A + 2B + C \le 12\)" "\n\n" r"(iii) \(3A + 4B + D \le 15\)" "\n\n" "If Z needs to be maximised, what value must D take?")
X.q(64, "D", ["Geometry::Circles"], "Medium", "Ptolemy on the cyclic quadrilateral XYPZ.",
 steps(("Ptolemy", p("XP·YZ = XY·PZ + XZ·YP. All sides of XYZ are equal, so XP = YP + PZ."))) + final("Option 4"),
 SLIP("1", "2", "3", "5"))
X.q(65, "D", ["Arithmetic::Partnership"], "Medium", "Let the Y–Z part be 5p and the rest R.",
 steps(("X and Z", p("X = 0.25R; Z = 3p + 0.4R = 4X = R, so 3p = 0.6R.")), ("Totals", p("5p + R = 2,00,000 gives R = 1,00,000, p = 20,000.")),
       ("Y", p("2p + 0.35R = 40,000 + 35,000 = ₹75,000."))) + final("Option 4: Rs. 75,000"), SLIP("1", "2", "3", "5"))
X.q(66, "D", ["Geometry::Circles"], "Hard", "Each circle sits in a corner: centres at (2/3, 2/3) and (4/3, 4/3).",
 steps(("Distance", p(r"d = \(\tfrac{2\sqrt2}{3}\); with r = 2/3, d/(2r) = 1/√2, so each half-angle is 45°.")),
       ("Overlap", r"\[2r^2 \cdot \tfrac{\pi}{4} - \tfrac{d}{2}\sqrt{4r^2 - d^2}\]\[= \tfrac{2\pi}{9} - \tfrac49 = \tfrac{2(\pi - 2)}{9}\]")) + final(r"Option 4: \(\tfrac{2(\pi - 2)}{9}\)"),
 SLIP("1", "2", "3", "5"),
 q=X.text(66).replace("exactly equal to km", "exactly equal to 2/3 km").replace("(in sq. km). 3 2", "(in sq. km).").replace("(in sq. km). ​3 2", "(in sq. km)."),
 opts=[r"\(\tfrac{5(\pi + 4)}{27}\)", r"\(\tfrac{2(2\pi - 3\sqrt3)}{27}\)", r"\(\tfrac{\pi - 2}{9}\)", r"\(\tfrac{2(\pi - 2)}{9}\)", r"\(\tfrac{4(\pi - 3\sqrt3)}{27}\)"])

X.group("67-68", "Choosing electives",
 setsol=steps(("Totals", p("E1 = a, E2 = 2a, E3 = 3a. Counting choices: 6a = 190 + 50 = 240, so a = 40: E1 40, E2 80, E3 120.")),
              ("Singles", p("140 choose exactly one."))),
 concept=p("Total choices = students + students counted twice."))
X.q(67, "C", ["LR::Venn_Diagrams"], "Medium", "The 50 doubles can split among pairs in many ways.",
 steps(("Unknown", p("E1 ∩ E2 is not fixed."))) + final("Option 3"),
 [("1", "40."), ("2", "190 − 120 = 70."), ("4", "120."), ("5", "140.")])
X.q(68, "A", ["LR::Venn_Diagrams"], "Hard", "Two pair counts fix the third (they sum to 50).",
 steps(("A", p("Only-E2 and E2∩E3 give E1∩E2 = 80 − only-E2 − E2∩E3, then E1∩E3 = 50 − the other two, and all singles follow.")),
       ("Not B", p("B gives all three pairs, but two would do, so it isn’t necessary."))) + final("Option 1"),
 [("2", "Sufficient but not necessary."), ("3", "Not sufficient."), ("4", "Pairs are unknown."), ("5", "Not sufficient.")])
X.q(69, "E", ["Modern_Maths::Probability"], "Medium", "200 equally likely pairs.",
 steps(("Count", p("Divisors 1, 2, 3 always give remainder ≤ 2 (120 pairs). Divisor 4: 30 of 40. Divisor 5: 24 of 40.")), ("Probability", p("174/200 = 0.87."))) + final("Option 5: 0.87"),
 SLIP("1", "2", "3", "4"))
X.q(70, "E", ["Arithmetic::Time_and_Work"], "Hard", "Count working days in each window.",
 steps(("(i)", p("In 6 days X works 5, Y works 5: 5x + 5y = 1.")), ("(ii)", p("In 8 days X works 6, Z works 7: 6x + 7z = 2.")),
       ("(iii)", p("In 12 days Y and Z each work 10: 10y + 10z = 3.")), ("Rates", p("x = y = 0.1, z = 0.2 jobs/day.")),
       ("Together", p("All three work days 1–3: 0.4 a day, so the job is done in 2.5 days."))) + final("Option 5: 2.5 days"),
 SLIP("1", "2", "3", "4"))
X.q(71, "A", ["Number_System::Remainders"], "Medium", "Reduce the bases mod 7.",
 steps(("Mod 7", p(r"\(19 \equiv 5\), \(20 \equiv 6 \equiv -1\). \(5^{20} = 5^{18} \cdot 25 \equiv 4\); \((-1)^{19} = -1\).")), ("Difference", p("4 − (−1) = 5."))) + final("Option 1: 5"),
 SLIP("2", "3", "4", "5"), q=r"What is the remainder if \(19^{20} - 20^{19}\) is divided by 7?")
X.q(72, "D", ["Arithmetic::Fractions"], "Medium", "Count water in small-drum units.",
 steps(("Range", p("The total is 4⅓ (if the big drum is half full) to 4⅚ small drums, depending on which drum held what.")), ("So", p("Always more than 4, never more than 5."))) + final("Option 4"),
 [("1", "Over 4 units."), ("2", "Over 4 units."), ("3", "Never 3 or 4."), ("5", "Five always suffice.")])

GDP = table(["Nation", "GDP (US$ tn)"], [["Brazil", "2"], ["China", "10"], ["France", "3"], ["Germany", "4"], ["Japan", "5"], ["India", "2"], ["Russia", "2"], ["UK", "3"], ["USA", "17"]])
X.group("73-75", "Nine economies by sector",
 context=X.G["73-75"]["text"].replace("[[IMG:p032_5]]", F.SECTORS).replace("[[IMG:p032_6]]", GDP)
   .replace(" ii)", "\n\nii)").replace(" iii)", "\n\niii)").replace(" iv)", "\n\niv)").replace(" v)", "\n\nv)").replace("However,it", "However, it"),
 setsol=steps(("iv", p("A, B and G share a GDP: they are Brazil, India and Russia (2 each).")),
              ("ii", p("China’s agriculture is $1 tn = 10% of 10: Nation F. India is third after the USA: India = A (17% of 2 = 0.34).")),
              ("iii", p("Highest service shares: D (79%) = UK, H (78%) = France.")),
              ("v", p("India’s industry 0.6 lies between Russia’s and Brazil’s: Russia = B (0.70), Brazil = G (0.46).")),
              ("Left", p("C, E, I are the USA, Germany and Japan. The USA’s farming must beat India’s 0.34: C (0.51) or E (0.85). Germany and Japan can’t be placed for sure."))),
 concept=p("Start with clues that pin one nation each, then use the leftover clues to narrow the rest."))
X.q(73, "A", ["DI::Graphs_and_Charts"], "Medium", "China, India, UK, France, Russia, Brazil.",
 steps(("Count", p("Six are fixed; the USA, Germany and Japan are not."))) + final("Option 1: 6"), SLIP("2", "3", "4", "5"))
X.q(74, "D", ["DI::Graphs_and_Charts"], "Medium", "Which is still possible?",
 steps(("D", p("If the USA is C, Japan can be E (5% of 5 = 0.25 < 0.34)."))) + final("Option 4"),
 [("1", "USA can’t be I (0.17 < 0.34)."), ("2", "Russia is B."), ("3", "China is F."), ("5", "India is A.")])
X.q(75, "A", ["DI::Graphs_and_Charts"], "Hard", "Which extra clue still leaves two options?",
 steps(("A", p("Germany’s industry 1.2 = 30% of 4: Germany = I. The USA and Japan can still be C or E either way."))) + final("Option 1"),
 [("2", "Fixes the USA."), ("3", "Fixes Japan."), ("4", "Fixes Japan."), ("5", "Fixes both.")])

import x2020_valr, x2020_dm, x2020_gk  # noqa: E402,F401
