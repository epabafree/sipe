# -*- coding: utf-8 -*-
# Cope Launcher PC 5 (2023): DILR (20 of 20).
import re
from fmt import steps, final, trap, why, table, p
from clpc05 import P

DIR = "Answer the questions on the basis of the information given below."
D = P.Q["DILR"]
def T(n): return re.sub(r"\s(I{1,3})\. ", r"<br>\1. ", D[n]["q"].replace("\n", " "))

P.dilr_set(1, "Set 1 — Receiving 21 dignitaries", DIR,
 p("Twenty-one dignitaries (one President, one Vice-President, one Prime Minister, and Ministers, Senators, DGs, Judges and Ambassadors) were each received by one of four Indian officers: Secretary (rank 1), Additional Secretary, Joint Secretary, Director (rank 4). The President, VP and PM must be received by an officer of at least Secretary, Additional Secretary and Joint Secretary rank respectively. There was one more Minister than each of Senators, DGs and Judges (which were equal in number).") +
 "<ol type=\"i\"><li>No officer received more than two dignitaries of the same post, and each received at least four.</li>"
 "<li>The officer who received the VP also received the Senators and Judges; the officer who received the DGs also received Ambassadors.</li>"
 "<li>The Joint Secretary received 6 dignitaries of 5 different posts. For each of those posts, a different number of the same post was received by either the Secretary or the Director, but not both.</li>"
 "<li>The Additional Secretary received dignitaries of 3 different posts; the Director received one Ambassador.</li></ol>",
 "DILR::LR::Puzzles",
 steps(("Counts", p("With N each of Senators, DGs and Judges and M Ambassadors: 3 + (N + 1) + 3N + M = 21. Clue (iii) needs at least 3 of each of those posts, so N = 3, M = 5, Ministers 4.")),
       ("Joint Secretary", p("Not the PM (only one). Director has 1 Ambassador, so JS has 2; plus one each of Minister, Senator, DG, Judge.")),
       ("The rest", p("The VP’s officer must be the Secretary (Senators and Judges); the DG officer must also have Ambassadors, so the Director:") +
        table(["Post", "Sec", "AS", "JS", "Dir"], [["Pres", "1", "", "", ""], ["VP", "1", "", "", ""], ["PM", "", "1", "", ""], ["Min (4)", "", "1", "1", "2"],
              ["Sen (3)", "2", "", "1", ""], ["DG (3)", "", "", "1", "2"], ["Judge (3)", "2", "", "1", ""], ["Amb (5)", "", "2", "2", "1"], ["Total", "6", "4", "6", "5"]]))) +
 final("Unique table above."),
 p("The Joint Secretary’s 6-from-5 pattern plus ‘a different number elsewhere’ forces N = 3."),
 p("<b>Allocation grids:</b> fix the column totals and the most constrained row first."))
P.dq(1, T(1), D[1]["opts"], "MCQ", "2", "Medium", "Read the Director’s column.", steps(("Read", p("2 DGs."))) + final("Option 2"), [("1", "That’s the JS."), ("3", "All DGs."), ("4", "Fixed.")])
P.dq(2, T(2), D[2]["opts"], "MCQ", "3", "Medium", "Check both.",
 steps(("I", p("Ministers went to AS, JS and Director; each also received Ambassadors: true.")), ("II", p("Secretary: 1 + 1 + 2 + 2 = 6: true."))) + final("Option 3"),
 [("1", "II true too."), ("2", "I true too."), ("4", "Both true.")])
P.dq(3, "Which officer received dignitaries who all held different posts (no two of the same post)?", D[3]["opts"], "MCQ", "4", "Medium", "Look for a column of 1s.",
 steps(("Check", p("Secretary has 2 Senators, AS 2 Ambassadors, JS 2 Ambassadors, Director 2 Ministers: none."))) + final("Option 4"),
 [("1", "2 Ambassadors."), ("2", "Both have a pair."), ("3", "Both have a pair.")])
P.dq(4, T(4), D[4]["opts"], "MCQ", "3", "Easy", "AS + Director.", steps(("Sum", p("(4 + 5) ÷ 21 = 3/7."))) + final("Option 3"),
 [("1", "12/21."), ("2", "Slip."), ("4", "Slip.")])
P.dq(5, T(5), D[5]["opts"], "MCQ", "2", "Easy", "AS 2, Secretary 0.", steps(("Sum", p("2."))) + final("Option 2"), [("1", "Slip."), ("3", "Adds the Director’s."), ("4", "Adds the JS’s.")])

P.dilr_set(2, "Set 2 — Four projects for CS students", DIR,
 p("Two-fifths of 625 first-year students (250) are in CS; each works on at least one of projects A, B, C, D.") +
 "<ol type=\"i\"><li>44% worked on A and 58% on C.</li><li>12% worked only on B and 8% only on D.</li><li>8% worked on all four; 26% on exactly one.</li>"
 "<li>6% worked only on A, B, C and 4% only on A, B, D; 30% on exactly three.</li><li>6% only on B and D, which is 40% less than only B and C.</li>"
 "<li>Only A and C = only A and D.</li><li>Only A and B = only C and D = 50% of only A, C and D.</li></ol>",
 "DILR::LR::Venn_Diagrams",
 steps(("Bands", p("Exactly one 26, exactly three 30, all four 8, so exactly two = 36.")),
       ("Pairs", p("BC = 10, BD = 6; AC = AD = x, AB = CD = y; 2x + 2y + 16 = 36 so x + y = 10.")),
       ("C and A", p("C: only-C + x + 10 + y + 6 + ACD + BCD + 8 = 58 with ACD + BCD = 20, so only-C = 4 and only-A = 2. A then gives 3y + 2x = 24 (ACD = 2y): y = 4, x = 6, ACD = 8, BCD = 12.") +
        table(["Only", "%", "No."], [["A", "2", "5"], ["B", "12", "30"], ["C", "4", "10"], ["D", "8", "20"], ["AB", "4", "10"], ["AC", "6", "15"], ["AD", "6", "15"], ["BC", "10", "25"], ["BD", "6", "15"], ["CD", "4", "10"],
              ["ABC", "6", "15"], ["ABD", "4", "10"], ["ACD", "8", "20"], ["BCD", "12", "30"], ["ABCD", "8", "20"]]))) +
 final("Every region is fixed."),
 p("Use the exactly-one and exactly-three totals to get exactly-two, then the C total."),
 p("<b>Four-set Venns:</b> work in percent, convert once at the end."))
P.dq(6, T(6), [], "TITA", "5", "Medium", "AC 15, CD 10.", steps(("Difference", p("5."))) + final("5"))
P.dq(7, T(7), [], "TITA", "140", "Medium", "Add every region with D.", steps(("D", p("8 + 6 + 6 + 4 + 4 + 8 + 12 + 8 = 56% of 250 = 140."))) + final("140"))
P.dq(8, T(8), D[8]["opts"], "MCQ", "4", "Medium", "Every region with B.", steps(("B", p("12 + 4 + 10 + 6 + 6 + 4 + 12 + 8 = 62%."))) + final("Option 4"), [("1", "Miscount."), ("2", "Miscount."), ("3", "Miscount.")])
P.dq(9, T(9), D[9]["opts"], "MCQ", "3", "Easy", "Only C 4%; BCD 12%.", steps(("Ratio", p("1 : 3."))) + final("Option 3"), [("1", "Slip."), ("2", "Slip."), ("4", "Slip.")])
P.dq(10, T(10), D[10]["opts"], "MCQ", "3", "Hard", "Check each.",
 steps(("I", p("Neither A nor D: only B + only C + BC = 26%, not 24%: false.")), ("II", p("Neither B nor D: 2 + 4 + 6 = 12% = 30, not 35: false.")),
       ("III", p("Exactly two 36 : at least three 38 = 18 : 19: true."))) + final("Option 3"),
 [("1", "I is false."), ("2", "II is false."), ("4", "I is false.")])

P.dilr_set(3, "Set 3 — Purchases at a supermarket", DIR,
 p("Purchases of products A–D by five customers; some cells are hidden:") +
 table(["", "A", "B", "C", "D"], [["P", "10", "8", "?", "15"], ["Q", "?", "5", "12", "9"], ["R", "7", "4", "6", "?"], ["S", "5", "?", "10", "7"], ["T", "8", "6", "?", "12"]]) +
 "<ol type=\"i\"><li>Product averages are distinct integers, with A’s below C’s.</li><li>Q’s and T’s averages are equal; only P, Q and T have integer averages.</li><li>Every hidden cell is from 6 to 15.</li></ol>",
 "DILR::DI::Data_Tabulation",
 steps(("Product sums", p("Each column total must be a multiple of 5.")),
       ("Search", p("Trying the hidden cells against all the clues leaves P–C 7, Q–A 10, R–D 12, T–C 10, and S–B 7 or 12.") +
        table(["", "A", "B", "C", "D", "Avg"], [["P", "10", "8", "7", "15", "10"], ["Q", "10", "5", "12", "9", "9"], ["R", "7", "4", "6", "12", "7.25"], ["S", "5", "7/12", "10", "7", "7.25/8.5"], ["T", "8", "6", "10", "12", "9"], ["Avg", "8", "6/7", "9", "11", ""]]))) +
 final("Only S–B is open (7 or 12)."),
 p("Column multiples of 5 cut the options fast; the customer-average rules finish it."),
 p("<b>Missing-cell tables:</b> turn every average into a divisibility condition."))
P.dq(11, T(11), [], "TITA", "7", "Medium", "Read P–C.", steps(("Read", p("7."))) + final("7"))
P.dq(12, T(12), D[12]["opts"], "MCQ", "3", "Medium", "Column averages.", steps(("Read", p("D averages 11, the highest."))) + final("Option 3"), [("1", "6 or 7."), ("2", "9."), ("4", "Only D.")])
P.dq(13, T(13), D[13]["opts"], "MCQ", "1", "Medium", "S–B has two values.", steps(("Read", p("7 or 12."))) + final("Option 1"), [("2", "Not unique."), ("3", "Not unique."), ("4", "Wrong values.")])
P.dq(14, T(14), D[14]["opts"], "MCQ", "4", "Medium", "R 7.25; S 7.25 or 8.5.",
 steps(("Check", p("R never beats S."))) + final("Option 4"), [("1", "Possible (tied lowest)."), ("2", "Possible."), ("3", "Possible.")])
P.dq(15, T(15), D[15]["opts"], "MCQ", "2", "Medium", "Bills at 30, 15, 10, 25.",
 steps(("Bills", p("P 865, T 730, Q 720, R 630, S 530 or 605."))) + final("Option 2"), [("1", "T beats Q."), ("3", "S is lowest."), ("4", "S is lowest.")])

P.dilr_set(4, "Set 4 — A three-round college election", DIR,
 p("Rahul, Varun, Neha, Paras and Karan stood for President. In round 1, 330 students voted and the lowest scorer was eliminated. Rounds 2 and 3 had 76 and 31 votes; the winner had the most votes over rounds 2 and 3.") +
 "<ol type=\"i\"><li>Round 1: every count a perfect square; exactly one the square of a prime.</li><li>Rounds 2 and 3: every count prime.</li>"
 "<li>Round 2: nobody below 10% of votes. Round 3: exactly one below 10%.</li><li>Neha won; she topped round 2 and was 3rd in round 3, ahead only of Rahul.</li>"
 "<li>In a round all counts differ; nobody got the same count in two rounds.</li><li>Nobody exceeded 40% in round 1 or 2.</li>"
 "<li>Paras totalled 128, Varun 105; Varun topped round 3.</li></ol>",
 "DILR::LR::Puzzles",
 steps(("Round 1", p("Five squares ≤ 132 summing to 330 with one prime square: 100, 81, 64, 49, 36. 49 is 7²; 36 is lowest, so that person is out.")),
       ("Rounds 2–3", p("Four primes 8–30 summing to 76 and four primes summing to 31 fit only as round 2: 29, 19, 17, 11 and round 3: 13, 11, 5, 2.")),
       ("People", p("Varun 81 + 11 + 13 = 105, Paras 100 + 17 + 11 = 128, Neha 29 and 5, Rahul 19 and 2, Karan 36 (out). Neha and Rahul take 64 and 49 in either order."))) +
 final("Only Neha’s and Rahul’s round-1 counts are open."),
 p("Few squares and primes fit; list them first."),
 p("<b>Number-property puzzles:</b> enumerate the candidates before placing people."))
P.dq(16, T(16), [], "TITA", "36", "Medium", "The eliminated candidate.", steps(("Read", p("Karan: 36."))) + final("36"))
P.dq(17, T(17), [], "TITA", "2", "Medium", "Varun: 11 then 13.", steps(("Difference", p("2."))) + final("2"))
P.dq(18, T(18), D[18]["opts"], "MCQ", "3", "Medium", "Round 2: 29, 19, 17, 11.", steps(("Read", p("Rahul 19."))) + final("Option 3"), [("1", "11."), ("2", "17."), ("4", "Top.")])
P.dq(19, T(19), D[19]["opts"], "MCQ", "3", "Medium", "98 = 64 + 29 + 5: Neha.",
 steps(("Case", p("Neha 64, Rahul 49. Round 1 from lowest: Karan 36, Rahul 49, Neha 64."))) + final("Option 3"),
 [("1", "Lowest."), ("2", "Second lowest."), ("4", "Fixed.")])
P.dq(20, T(20), [], "TITA", "70", "Medium", "Neha ahead in round 1 too: Rahul 49.", steps(("Sum", p("49 + 19 + 2 = 70."))) + final("70"))
