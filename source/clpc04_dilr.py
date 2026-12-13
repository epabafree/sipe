# -*- coding: utf-8 -*-
# Cope Launcher PC 4 (2023): DILR (20 of 20).
from fmt import steps, final, trap, why, table, p
from clpc04 import P

DIR = "Answer the questions on the basis of the information given below."
D = P.Q["DILR"]
import re
def T(n): return re.sub(r"\s(I{1,3})\. ", r"<br>\1. ", D[n]["q"].replace("\n", " "))
def ST(n): return T(n)

# ---------------- Set 1: Wickets in trials (Q1–5) ----------------
P.dilr_set(1, "Set 1 — Wickets by five bowlers over ten trials", DIR,
 p("Five bowlers (Abhay, Bhanu, Manish, Nakul, Parth) took 15 wickets in all over trials 1–10. Each took at least one, no two took the same total, and every trial had at least one wicket.") +
 "<ol type=\"i\"><li>Exactly one wicket fell in each odd-numbered trial; Abhay took a wicket in an odd trial.</li>"
 "<li>Bhanu took a wicket in Trial 2 and one each in three other consecutive trials.</li>"
 "<li>Manish took more than Bhanu. Nakul took one wicket each in exactly three trials, not including Trial 2.</li>"
 "<li>The top wicket-taker took wickets in exactly four trials, including 3, 7 and 9.</li>"
 "<li>Trials 4, 8 and 10 had the same number of wickets, different from Trial 2 and from Trial 6.</li>"
 "<li>The trial with the most wickets was unique; Trial 4 had more than Trial 6.</li></ol>",
 "DILR::LR::Puzzles",
 steps(("Totals", p("Five different totals summing to 15: 1, 2, 3, 4, 5. Bhanu 4, Manish 5, Nakul 3; Abhay and Parth 1 and 2.")),
       ("Even trials", p("Odd trials give 5, so even trials give 10: T2 + T6 + 3k = 10 with T6 < k. Only k = 2 works: T4 = T8 = T10 = 2, T6 = 1, T2 = 3.")),
       ("Manish", p("5 wickets in 4 trials, three of them odd (3, 7, 9) with 1 each, so 2 in one even trial: Trial 2.")),
       ("Rest", p("Bhanu: 2, 4, 5, 6. Nakul: 4, 8, 10. Abhay has Trial 1; the leftover wickets in 8 and 10 go to Abhay and Parth:") +
        table(["", "Case 1", "Case 2", "Case 3"], [["Abhay", "1", "1, 10", "1, 8"], ["Parth", "8, 10", "8", "10"]]))) +
 final("Wickets per trial: 1, 3, 1, 2, 1, 1, 1, 2, 1, 2."),
 p("The even-trial equation fixes the per-trial counts; Manish’s ‘four trials’ forces his double in Trial 2."),
 p("<b>Count grids:</b> settle row and column totals first; individual cells follow."))
P.dq(1, T(1), D[1]["opts"], "MCQ", "1", "Medium", "T2 + T6 + 3k = 10 with T6 < k.",
 steps(("Solve", p("k = 2 forces T6 = 1."))) + final("Option 1"),
 [("2", "Would need k ≥ 3."), ("3", "Impossible."), ("4", "Only 1 works.")])
P.dq(2, T(2), D[2]["opts"], "MCQ", "4", "Medium", "Parth in Trial 8: cases 1 and 2.",
 steps(("Check", p("Trial 8’s two wickets are Nakul’s and Parth’s, so Abhay can’t have one there."))) + final("Option 4"),
 [("1", "Case 2."), ("2", "Always."), ("3", "Case 1.")])
P.dq(3, T(3), D[3]["opts"], "MCQ", "3", "Medium", "Read the even trials.",
 steps(("Read", p("3, 2, 1, 2."))) + final("Option 3"),
 [("1", "Not the solved counts."), ("2", "T2 is 3."), ("4", "T2 is 3.")])
P.dq(4, ST(4), D[4]["opts"], "MCQ", "2", "Medium", "Trial 4 has Bhanu and Nakul.",
 steps(("I", p("Both took a wicket in Trial 4: false.")), ("II", p("In every case Abhay’s and Parth’s trials differ: true."))) + final("Option 2"),
 [("1", "I is false."), ("3", "I is false."), ("4", "II is true.")])
P.dq(5, ST(5), D[5]["opts"], "MCQ", "4", "Medium", "Look for runs of consecutive trials.",
 steps(("I", p("Manish (2, 3) and Bhanu (4, 5, 6) have consecutive trials; nobody else does: true.")),
       ("II", p("Nakul’s 4, 8, 10 aren’t consecutive: true.")), ("Answer", p("Neither is false."))) + final("Option 4"),
 [("1", "I is true."), ("2", "II is true."), ("3", "Both are true.")])

# ---------------- Set 2: Player auction (Q6–10) ----------------
P.dilr_set(2, "Set 2 — Uncapped players in an auction", DIR,
 p("Six teams each bought five players, one each from South Africa, Sri Lanka, West Indies, England and Australia, at these prices (Rs. lakh):") +
 table(["Team", "SA", "SL", "WI", "Eng", "Aus"], [["AP", "70", "70", "80", "80", "90"], ["BR", "50", "60", "60", "70", "80"], ["CS", "120", "70", "50", "80", "90"],
       ["DD", "90", "80", "110", "80", "40"], ["EL", "110", "150", "100", "140", "120"], ["FF", "40", "60", "60", "30", "80"]]) +
 "<ol type=\"i\"><li>Each team bought one or two uncapped players; the rest were capped.</li>"
 "<li>With one uncapped player, his price equals the average of the team’s top three capped prices.</li>"
 "<li>With two uncapped players, their prices add up to the team’s highest plus lowest capped price.</li></ol>",
 "DILR::DI::Data_Tabulation",
 steps(("Test each team", p("Try every single player and every pair against the two rules:") +
        table(["Team", "Possible uncapped"], [["AP", "WI; or Eng; or WI + Eng"], ["BR", "SA + Aus; SL + Eng; or WI + Eng"], ["CS", "Aus; or Eng + Aus"],
              ["DD", "SA"], ["EL", "SA + Eng; or SL + WI"], ["FF", "SL; or WI"]]))) +
 final("BR and EL must take two; DD exactly one."),
 p("Check one-player options with the top-three average, and pairs with max + min of the rest."),
 p("<b>Rule-matching tables:</b> list every option per row first; questions then mix and match."))
P.dq(6, T(6), [], "TITA", "8", "Medium", "Take the fewest per team.",
 steps(("Count", p("AP 1, BR 2, CS 1, DD 1, EL 2, FF 1: 8."))) + final("8"))
P.dq(7, ST(7), D[7]["opts"], "MCQ", "4", "Hard", "Check each statement against the options.",
 steps(("I", p("Pick AP WI, BR SA + Aus, EL SA + Eng, FF WI: no Sri Lankan.")), ("II", p("AP Eng, BR SA + Aus, EL SA + Eng, FF SL: no West Indian.")),
       ("III", p("BR’s uncapped Australian (80) or EL’s uncapped Sri Lankan (150) would be bought at that team’s highest price: true."))) + final("Option 4"),
 [("1", "III is also possible."), ("2", "II is also possible."), ("3", "I is also possible.")])
P.dq(8, T(8), [], "TITA", "160", "Hard", "Maximise and minimise each team’s uncapped total.",
 steps(("Maximum", p("AP 160, BR 130, CS 170, DD 90, EL 250, FF 60: 860.")), ("Minimum", p("AP 80, BR 130, CS 90, DD 90, EL 250, FF 60: 700.")),
       ("Difference", p("160."))) + final("160"))
P.dq(9, T(9), D[9]["opts"], "MCQ", "2", "Hard", "Which country appears most across the options?",
 steps(("England", p("AP, BR, CS and EL can each take an English uncapped player: 4. No country reaches 5."))) + final("Option 2"),
 [("1", "Not the maximum."), ("3", "No country can reach 5."), ("4", "Not the maximum.")])
P.dq(10, ST(10), D[10]["opts"], "MCQ", "4", "Hard", "Find a full choice avoiding each country.",
 steps(("Check", p("Sri Lanka and West Indies: shown in the previous question. England: AP WI, BR SA + Aus, CS Aus, DD SA, EL SL + WI, FF SL."))) + final("Option 4"),
 [("1", "England can be avoided too."), ("2", "Sri Lanka can be avoided too."), ("3", "West Indies can be avoided too.")])

# ---------------- Set 3: Toll gates (Q11–15) ----------------
P.dilr_set(3, "Set 3 — Trucks and goods at three toll gates", DIR,
 p("Toll gates A, B and C were observed in two slots, 8–9 AM and 10–11 AM. A gate stays shut for an hour after a breakdown.") +
 "<ol type=\"i\"><li>Over both slots, trucks through A : B : C = 2 : 3 : 1 and weight of goods = 5 : 4 : 2.</li>"
 "<li>B had the same trucks and the same weight in both slots. 250 trucks passed in 8–9 AM.</li>"
 "<li>The 20th truck at C in 8–9 AM broke down just after the gate. In 10–11 AM, 7 tonnes crossed C for every 4 trucks.</li>"
 "<li>Trucks through A in 8–9 AM were four times those through C in that slot.</li>"
 "<li>In both slots, 4 tonnes crossed B per 3 trucks. A’s and B’s weights in 8–9 AM were equal, and equal to C’s total weight over both slots.</li></ol>",
 "DILR::DI::Caselets",
 steps(("Trucks", p("C: 20 in 8–9 (then shut). A: 80. B: 150 in each slot, so totals B 300, A 200, C 100. Second slot: A 120, C 80.")),
       ("Weights", p("B: 200 t a slot, 400 t total; so A 500, C 200. A in 8–9 = 200 = C’s total. A second slot 300 t. C second slot 80 × 7/4 = 140 t, first slot 60 t.") +
        table(["Gate", "8–9 #", "8–9 t", "10–11 #", "10–11 t"], [["A", "80", "200", "120", "300"], ["B", "150", "200", "150", "200"], ["C", "20", "60", "80", "140"]]))) +
 final("600 trucks and 1,100 tonnes over the two slots."),
 p("C’s breakdown fixes its first-slot count at 20; everything else scales from there."),
 p("<b>Ratio caselets:</b> pin one actual number, then convert every ratio into counts."))
P.dq(11, T(11), [], "TITA", "3", "Medium", "Weight ÷ trucks for each gate and slot.",
 steps(("Averages", p("A 2.5 and 2.5, B 1.33, C 3 (first slot) and 1.75. Highest 3."))) + final("3"))
P.dq(12, T(12), [], "TITA", "350", "Easy", "Second-slot trucks.",
 steps(("Sum", p("120 + 150 + 80 = 350."))) + final("350"))
P.dq(13, T(13), D[13]["opts"], "MCQ", "2", "Easy", "1,100 tonnes over 600 trucks.",
 steps(("Average", p("1,100 ÷ 600 ≈ 1.83."))) + final("Option 2"),
 [("1", "Slip."), ("3", "Gate A only."), ("4", "Slip.")])
P.dq(14, T(14).replace("3/5", "⅗"), D[14]["opts"], "MCQ", "2", "Hard", "Read ‘maximum through A’ as: A took more of the extra 600 trucks than either other gate.",
 steps(("New total", p(r"Average \(\tfrac{11}{6} + \tfrac35 = \tfrac{73}{30}\) over 1,200 trucks: 2,920 t; A’s share 6/20 = 876 t.")),
       ("Fewest A trucks", p("A must take more of the extra 600 than B or C: at least 201, so 401 in all.")),
       ("Average", p("876 ÷ 401 ≈ 2.18 t: between 2 and 2.5."))) + final("Option 2"),
 [("1", "Too low."), ("3", "Would need A to take fewer of the extra trucks than the others."), ("4", "Too high.")])
P.dq(15, T(15), D[15]["opts"], "MCQ", "4", "Medium", "The fine reveals the count.",
 steps(("Fines", p("24,380 − 250 × 92 = 1,380; each fine is 23, so 60 trucks had no FASTag.")),
       ("B", p("60 × 9/20 = 27."))) + final("Option 4"),
 [("1", "Slip."), ("2", "Gate A’s share."), ("3", "Slip.")])

# ---------------- Set 4: Programmers and languages (Q16–20) ----------------
P.dilr_set(4, "Set 4 — Programmers in three language teams", DIR,
 p("Nine programmers P to X are split into JAVA, Python and GO teams of 2 to 4 each. Their experience is 2 to 10 years, all different. A clue linking a person to ‘the one with n years’ means they are different people.") +
 "<ol type=\"i\"><li>P has the least experience in his team and is not with V or S. R has an odd number of years.</li>"
 "<li>S codes in JAVA; S has three times P’s experience.</li><li>Q and the 8-year programmer share a language and are the only two in their team.</li>"
 "<li>U has the most experience of all, equal to the sum of two teammates’.</li><li>W and the 4-year programmer share a team.</li>"
 "<li>T &lt; V &lt; W in experience, and all three share a team with the 9-year programmer.</li>"
 "<li>The GO team has half as many as JAVA. JAVA averages 6 years; GO averages 5.</li></ol>",
 "DILR::LR::Puzzles",
 steps(("Sizes", p("GO is half of JAVA: 2 and 4, so Python has 3. Q’s two-person team is GO: Q + 8 years = 10, so Q has 2.")),
       ("JAVA", p("T, V, W and the 9-year programmer share a team of four, so it is JAVA, with S: S is the 9-year one. The four average 6, so T + V + W = 15 with T < V < W, and W is with the 4-year programmer: T 4, V 5, W 6. S = 3P gives P = 3.")),
       ("Python", p("P (3), R (odd: 7) and U (10 = 3 + 7). X is the 8-year GO member.") +
        table(["Team", "Members (years)"], [["JAVA", "S 9, T 4, V 5, W 6"], ["Python", "P 3, R 7, U 10"], ["GO", "Q 2, X 8"]]))) +
 final("Unique arrangement above."),
 p("Team sizes come from (iii) and (vii); the JAVA total of 24 then fixes S, T, V and W."),
 p("<b>Grouping puzzles:</b> fix group sizes first, then use averages as totals."))
P.dq(16, T(16), D[16]["opts"], "MCQ", "2", "Medium", "V is in JAVA.",
 steps(("Sum", p("9 + 4 + 5 + 6 = 24."))) + final("Option 2"),
 [("1", "Slip."), ("3", "Slip."), ("4", "Slip.")])
P.dq(17, T(17), D[17]["opts"], "MCQ", "1", "Medium", "Which pair are not teammates?",
 steps(("Check", p("R and U, S and T, V and W share teams; Q (GO) and P (Python) don’t."))) + final("Option 1"),
 [("2", "Both Python."), ("3", "Both JAVA."), ("4", "Both JAVA.")])
P.dq(18, T(18), [], "TITA", "24", "Easy", "One from each team.",
 steps(("Count", p("4 × 3 × 2 = 24."))) + final("24"))
P.dq(19, T(19), [], "TITA", "18", "Medium", "Most and least experienced from each team.",
 steps(("Max", p("9 + 10 + 8 = 27.")), ("Min", p("4 + 3 + 2 = 9.")), ("Difference", p("18."))) + final("18"))
P.dq(20, T(20), D[20]["opts"], "MCQ", "1", "Easy", "P + W + X = 3 + 6 + 8 = 17.",
 steps(("Check", p("U + V + Q = 10 + 5 + 2 = 17."))) + final("Option 1"),
 [("2", "15."), ("3", "20."), ("4", "19.")])
