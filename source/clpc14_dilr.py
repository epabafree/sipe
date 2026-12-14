# -*- coding: utf-8 -*-
# Cope Launcher PC 14 (2023): DILR (15 of 20; the vehicles set, Q16–20, left out).
import re
from fmt import steps, final, trap, why, table, p
from clpc14 import P

DIR = "Answer the questions on the basis of the information given below."
D = P.Q["DILR"]
def T(n): return re.sub(r"\s(I{1,3})\. ", r"<br>\1. ", re.sub(r"\s*\n\s*", " ", D[n]["q"]))
def O(n): return [o.replace("\n", " ") for o in D[n]["opts"]]

P.dilr_set(1, "Set 1 — A ten-team hockey league", DIR,
 p("Ten teams — Australia, Belgium, England, Germany, India, Japan, Malaysia, Netherlands, South Korea, Spain — play each other once; there are no draws.") +
 "<ol type=\"i\"><li>Five teams have seven wins each.</li><li>Japan and the Netherlands each lost to South Korea, Spain and Australia.</li>"
 "<li>Malaysia beat Japan but lost to the Netherlands.</li><li>Australia beat Belgium and England.</li><li>Germany beat England.</li>"
 "<li>South Korea has four wins; Spain three.</li></ol>",
 "DILR::LR::Games_and_Tournaments",
 steps(("Top five", p("45 matches; five teams × 7 = 35 wins, leaving 10 for the other five — exactly the 10 games among themselves. So no bottom team ever beat a top team. Japan, Netherlands, Korea and Spain aren’t on 7; Malaysia lost to the Netherlands, so it is bottom too. Top five: Australia, Belgium, England, Germany, India, each with 5 wins over the bottom and 2 of 4 among themselves.")),
       ("Among the top", p("Australia beat Belgium and England, so lost to Germany and India. Germany beat England and Australia, so lost to Belgium and India. India beat Australia and Germany, lost to Belgium and England. Belgium beat Germany and India; England beat Belgium and India.")),
       ("Bottom", p("South Korea (4) beat all of Japan, Netherlands, Malaysia and Spain. Spain (3) beat Japan, Netherlands, Malaysia. Malaysia: one win (Japan). Japan v Netherlands is open: Japan 0 or 1 win, Netherlands 2 or 1."))) +
 final("Every result is fixed except Japan v Netherlands."),
 p("A seven-win team lost twice; anyone with three known losses is out."),
 p("<b>Round robins:</b> total wins = matches; fix the top group first."))
P.dq(1, T(1), [], "TITA", "7", "Easy", "Germany is in the top five.", steps(("Read", p("7."))) + final("7"))
P.dq(2, T(2), O(2), "MCQ", "3", "Medium", "Which result is open?", steps(("Read", p("Japan v Netherlands."))) + final("Option 3"), [("1", "Korea won."), ("2", "England won."), ("4", "Spain won.")])
P.dq(3, T(3), O(3), "MCQ", "2", "Easy", "Australia lost to Germany and India.", steps(("Read", p("India is listed."))) + final("Option 2"), [("1", "Australia won."), ("3", "Australia won."), ("4", "Australia won.")])
P.dq(4, T(4), O(4), "MCQ", "4", "Easy", "Check each.", steps(("Read", p("Malaysia has 1 win; Japan 0 or 1; Belgium beat the Netherlands; South Korea beat Spain."))) + final("Option 4"),
 [("1", "Malaysia has 1."), ("2", "Japan may have 0."), ("3", "Belgium won.")])
P.dq(5, T(5), O(5), "MCQ", "3", "Easy", "Semi-finalists come from the top five.", steps(("Read", p("India and Germany are both in it."))) + final("Option 3"), [("1", "Malaysia isn’t."), ("2", "Netherlands isn’t."), ("4", "Japan isn’t.")])

P.dilr_set(2, "Set 2 — A Diwali phone sale", DIR,
 p("21 products, labelled with the 21 consonants, are on sale. Samsung (10% off) has initials B–H, One Plus (17.5%) J–N, Oppo (12.5%) P–T, Redmi (15%) V–Z.") +
 p("MRP ranges (Rs.): 5001–7000, 7001–15000, 15001–25000, 25001–35000, 35001–50000, above 50000. Each range has one more product than the range above it.") +
 "<ol type=\"i\"><li>K, J, H share a range just below Y’s. L, M, W, X share a range below D’s.</li>"
 "<li>Ranges: C &lt; F &lt; G; V &lt; B &lt; C; Z &lt; K &lt; N.</li>"
 "<li>D and V share a range, not the lowest. S shares its range with exactly one other product.</li>"
 "<li>R and Q share a range, B is not in it. T and N share a range, not V’s or R’s.</li></ol>",
 "DILR::LR::Puzzles",
 steps(("Counts", p("21 = 6 + 5 + 4 + 3 + 2 + 1 from the lowest range up.")),
       ("Chain", p("G > F > C > B > V needs five ranges with V not lowest: V in the second, so G is in the top range. S’s range holds two products: the fifth.")),
       ("Result", table(["Range", "Products"], [["5001–7000", "L, M, P, W, X, Z"], ["7001–15000", "D, H, J, K, V"], ["15001–25000", "B, N, T, Y"], ["25001–35000", "C, Q, R"], ["35001–50000", "F, S"], ["above 50000", "G"]]))) +
 final("A unique grouping."),
 p("Ranges are ordered: ‘below’ means a lower price band."),
 p("<b>Ordering with group sizes:</b> the longest chain fixes the frame."))
P.dq(6, T(6), O(6), "MCQ", "2", "Easy", "Same range or not?", steps(("Read", p("T-Y, J-V, S-F share a range; P (lowest) and K (second) don’t."))) + final("Option 2"), [("1", "Same range."), ("3", "Same range."), ("4", "Same range.")])
P.dq(7, T(7), [], "TITA", "19000", "Medium", "Oppo: P, Q, R, S, T at their range tops.", steps(("MRPs", p("7000 + 35000 + 35000 + 50000 + 25000 = 152000.")), ("Discount", p("12.5% = 19,000."))) + final("19000"))
P.dq(8, T(8), O(8), "MCQ", "2", "Hard", "One Plus: J, K (7001–15000), L, M (5001–7000), N (15001–25000); 10 units.",
 steps(("Least", p("One each, the other 5 at 5001: 7 × 5001 + 2 × 7001 + 15001 = 64010; 17.5% = 11,201.75.")), ("Most", p("Extra 5 on N at 25000: 2 × 7000 + 2 × 15000 + 6 × 25000 = 194000; 17.5% = 33,950."))) + final("Option 2"),
 [("1", "Wrong ends."), ("3", "Wrong ends."), ("4", "Wrong ends.")])
P.dq(9, T(9), O(9), "MCQ", "1", "Medium", "Y: 15% of 15001–25000; D: 10% of 7001–15000.", steps(("Range", p("Y’s discount 2250.15–3750; D’s 700.1–1500. Difference 750.15 to 3049.9.")), ("Answer", p("745 is below it."))) + final("Option 1"), [("2", "In range."), ("3", "In range."), ("4", "In range.")])
P.dq(10, T(10), O(10), "MCQ", "2", "Medium", "Compare ranges.", steps(("I", p("P (lowest) isn’t above Y.")), ("II", p("H isn’t above Y.")), ("III", p("F > R > N > K > Z, ranges 5, 4, 3, 2, 1 ✓."))) + final("Option 2"), [("1", "I fails."), ("3", "Both fail."), ("4", "II fails.")])

P.dilr_set(3, "Set 3 — Truth-tellers in a tech firm", DIR,
 p("Abha, Bhagat, Chhavi, Dev and Eshan have different roles (Software Engineer, Product Manager, Data Scientist, Business Analyst, Marketing Specialist) and different ages (26, 28, 29, 32, 35). Each is an HPT (always truthful), DPT (always lies) or FPT (alternates true/false). There are at least two HPTs, one DPT and one FPT.") +
 "<ol type=\"i\"><li>Abha: I am HPT. I am the Marketing Specialist. Dev is FPT. I am 35.</li>"
 "<li>Bhagat: I am HPT. I am the Data Scientist. Chhavi is DPT. I am 32.</li>"
 "<li>Chhavi: I am FPT. I am the Business Analyst. Dev is Marketing Specialist or Product Manager. I am 28.</li>"
 "<li>Dev: I am HPT. I am not the Marketing Specialist. Eshan is DPT. I am 26.</li>"
 "<li>Eshan: I am HPT. I am the Business Analyst. Abha is not DPT. I am not 29.</li></ol>",
 "DILR::LR::Puzzles",
 steps(("Chhavi", p("An HPT can’t say ‘I am FPT’. Chhavi is DPT or FPT.")),
       ("Cases", p("Checking every type assignment leaves two: (Abha, Bhagat, Chhavi, Dev, Eshan) = (H, H, D, F, H) or (H, D, F, F, H).")),
       ("Case 1", p("Abha MS 35, Bhagat DS 32, Eshan BA, Dev FPT (truth-lie pattern), Chhavi DPT: roles and ages fill in with the Product Manager aged 29.")),
       ("Case 2", p("Bhagat DPT, Chhavi FPT, Dev FPT: the remaining statements force Dev to be Product Manager."))) +
 final("Abha and Eshan are always HPT; Dev always FPT."),
 p("Self-claims: only a DPT or FPT can claim to be FPT."),
 p("<b>Truth-type puzzles:</b> start with impossible self-descriptions."))
P.dq(11, T(11), [], "TITA", "2", "Medium", "Who varies?", steps(("Read", p("Bhagat (H or D) and Chhavi (D or F): 2."))) + final("2"))
P.dq(12, T(12), [], "TITA", "29", "Hard", "That’s case 1.", steps(("Read", p("The Product Manager is 29."))) + final("29"))
P.dq(13, T(13), O(13), "MCQ", "4", "Hard", "Case 2.", steps(("Read", p("Dev is the Product Manager there, so ‘Dev does not work as PM’ is false."))) + final("Option 4"),
 [("1", "Can hold."), ("2", "Holds."), ("3", "Can hold.")])
P.dq(14, T(14), O(14), "MCQ", "3", "Medium", "Chhavi is D or F.", steps(("Read", p("Dev is FPT, matching Chhavi in case 2."))) + final("Option 3"), [("1", "Always H."), ("2", "H when Chhavi is D; D when she is F."), ("4", "Always H.")])
P.dq(15, T(15), O(15), "MCQ", "3", "Hard", "Test against both cases.", steps(("Read", p("The Business Analyst can be 28 and the Data Scientist 29; the Software Engineer is never 32."))) + final("Option 3"),
 [("1", "II fails."), ("2", "II fails."), ("4", "II fails.")])
