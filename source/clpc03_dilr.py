# -*- coding: utf-8 -*-
# Cope Launcher PC 3 (2023): DILR (20 of 20).
from fmt import steps, final, trap, why, table, p
from clpc03 import P

DIR = "Answer the questions on the basis of the information given below."
D = P.Q["DILR"]
import re
def T(n): return re.sub(r"\s(I{1,3})\. ", r"<br>\1. ", D[n]["q"].replace("\n", " "))

# ---------------- Set 1: Metro line (Q1–5) ----------------
LINE = table(["Station", "Halt (min)", "Run to next (min)"], [["A", "4", "8"], ["P", "2", "6"], ["Q", "2", "5"], ["R", "3", "4"], ["S", "2", "5"],
              ["T", "3", "4"], ["U", "2", "10"], ["V", "3", "8"], ["W", "2", "6"], ["B", "4", "–"]])
P.dilr_set(1, "Set 1 — A metro line from A to B", DIR,
 p("Eight metro stations P, Q, R, S, T, U, V and W lie in that order on a line from A to B. All metros run at the same speed in both directions. The table gives each station’s halting time and the running time to the next station towards B:") + LINE,
 "DILR::LR::Puzzles",
 steps(("One way", p("Running time 56 min plus the eight middle halts 19 min: 75 min from leaving A to arriving at B (or the reverse).")),
       ("Round trip", p("75 + 4 (halt at B) + 75 + 4 (halt at A) = 158 min.")),
       ("Method", p("Write each metro’s timetable as arrive/depart times at every station, then read positions off it."))) +
 final("A one-way run takes 75 min; a full cycle 158 min."),
 p("Build cumulative times from the end the metro starts at; halts count at every station it passes through."),
 p("<b>Timetable sets:</b> turn the line into a running clock once, then each question is a lookup."))
P.dq(1, T(1), D[1]["opts"], "MCQ", "2", "Medium", "Leaves B at 5:00; a cycle is 158 min.",
 steps(("Cycle", p("Back at B and leaving again at 5:00 + 158 min = 7:38.")),
       ("Second run", p("From B: W 7:44–7:46, V 7:54–7:57, U 8:07–8:09, T 8:13–8:16, S 8:21–8:23, R 8:27–8:30, Q 8:35–8:37, P 8:43–8:45, A 8:53–8:57.")),
       ("Back towards B", p("Leaves A 8:57: P 9:05–9:07, Q 9:13–9:15, R 9:20–9:23, S 9:27–9:29. At 9:28 it is halted at S."))) + final("Option 2"),
 [("1", "It reaches S at 9:27."), ("3", "T comes later."), ("4", "Later still.")])
P.dq(2, T(2), D[2]["opts"], "MCQ", "1", "Medium", "Both leave at 9:23 from opposite ends.",
 steps(("From A", p("P 9:31–9:33, Q 9:39–9:41, R 9:46–9:49, S 9:53–9:55, arrives T 10:00.")),
       ("From B", p("W 9:29–9:31, V 9:39–9:42, U 9:52–9:54, arrives T 9:58 and halts until 10:01.")),
       ("Meet", p("The metro from A arrives at T at 10:00 while the other is still halted there."))) + final("Option 1"),
 [("2", "They are already together at 10:00."), ("3", "The metro from A is between S and T."), ("4", "Not yet at T.")])
P.dq(3, T(3), [], "TITA", "16", "Hard", "M1 reaches V at 11:34; count metros that leave V before then.",
 steps(("M1", p("Leaves P 10:48: Q 10:54–10:56, R 11:01–11:04, S 11:08–11:10, T 11:15–11:18, U 11:22–11:24, arrives V 11:34.")),
       ("Who it meets", p("Metros leave V at 10:48, 10:51, … towards A. Every one that departs before M1 arrives at V (11:34) is met on the way: 10:48 to 11:33 is 16 departures."))) + final("16"))
P.dq(4, T(4), [], "TITA", "6", "Hard", "One pass of T each half-cycle.",
 steps(("Pattern", p("Leaving T towards B at 10:00, it next passes T (towards A) at 11:14, then 12:35, 13:52, 15:13, 16:30 and 17:51; the next is after 18:50.")),
       ("Count", p("6."))) + final("6"))
P.dq(5, T(5), D[5]["opts"], "MCQ", "4", "Hard", "First meeting at T; then each turns at an end.",
 steps(("First", p("Leaving P and W together, they meet at T after 27 minutes.")),
       ("Second", p("M1 runs on to B and turns; M2 to A and turns. Following both timetables, they next meet about 1 h 47 min after the start, between S and T."))) + final("Option 4"),
 [("1", "Too far towards A."), ("2", "That side of T is wrong."), ("3", "That was the first meeting.")])

# ---------------- Set 2: Olympiad ranks (Q6–10) ----------------
P.dilr_set(2, "Set 2 — Four students in three Olympiads", DIR,
 p("Kushal, Lakhan, Mangal and Nihal took three Olympiads (NSO, IMO, IZO) and each finished within the top 6 national ranks in each. Ranks run 1 (best) to 6. No student had the same rank in two exams, and no two students shared a rank in an exam.") +
 "<ol type=\"i\"><li>Lakhan did worse than Mangal only in NSO.</li><li>Nihal’s best was rank 2 in IMO; in the other two he was last of the four. Each of the others got rank 1 in exactly one exam.</li>"
 "<li>Lakhan got rank 1 in an exam in which Kushal was behind Mangal.</li><li>In NSO, Lakhan was ranked immediately behind Kushal.</li><li>Kushal’s average rank was 2 and Nihal’s was 4.</li></ol>",
 "DILR::LR::Puzzles",
 steps(("NSO", p("Lakhan beats Mangal in IMO and IZO, so Mangal’s one rank 1 must be in NSO.")),
       ("Kushal", p("Average 2 means ranks 1, 2, 3. IMO’s 2 is Nihal’s, so Kushal’s NSO is 2 (Lakhan 3) or 3 (Lakhan 4). In the second case Lakhan’s rank 1 can’t fall where Kushal trails Mangal, so Kushal is 2, 1, 3.")),
       ("Rest", p("Lakhan 1 in IZO, Mangal 2 there. Nihal 4 and 6 in NSO and IZO (either way). IMO: Lakhan 4 or 5, Mangal 5 or 6, Lakhan ahead.") +
        table(["", "NSO", "IMO", "IZO"], [["Kushal", "2", "1", "3"], ["Lakhan", "3", "4/5", "1"], ["Mangal", "1", "5/6", "2"], ["Nihal", "4/6", "2", "6/4"]]))) +
 final("Only Lakhan’s and Mangal’s IMO ranks and Nihal’s NSO/IZO order stay open."),
 p("Condition (i) places Mangal’s rank 1 at once; Kushal’s sum of 6 then forces 1, 2, 3."),
 p("<b>Rank grids:</b> each row and each column takes distinct values; use sums to fix rows."))
P.dq(6, T(6), D[6]["opts"], "MCQ", "2", "Medium", "Lakhan’s IMO is 4 or 5.",
 steps(("Read", p("4 is possible."))) + final("Option 2"),
 [("1", "6 would put him behind Mangal."), ("3", "Nihal’s rank."), ("4", "Not possible.")])
P.dq(7, T(7), D[7]["opts"], "MCQ", "1", "Medium", "Total each student’s prize.",
 steps(("Prizes", p("Kushal 3,000 + 5,000 + 2,000 = 10,000; Lakhan 2,000 + 5,000 = 7,000; Mangal 5,000 + 3,000 = 8,000; Nihal 3,000."))) + final("Option 1"),
 [("2", "Correct."), ("3", "Correct."), ("4", "Correct.")])
P.dq(8, T(8), D[8]["opts"], "MCQ", "4", "Medium", "Sums for Lakhan and Mangal.",
 steps(("Sums", p("Lakhan 3 + (4 or 5) + 1 = 8 or 9; Mangal 1 + (5 or 6) + 2 = 8 or 9, with Lakhan’s IMO rank always better.")),
       ("Check", p("I: Lakhan 5, Mangal 6 gives 9 and 9. III: a tie happens. II: Mangal is never better."))) + final("Option 4"),
 [("1", "III can be true too."), ("2", "II is never true."), ("3", "II is never true.")])
P.dq(9, T(9), D[9]["opts"], "MCQ", "3", "Easy", "Top two per exam.",
 steps(("Pairs", p("NSO: Mangal and Kushal. IMO: Kushal and Nihal. IZO: Lakhan and Mangal. Mangal’s partners: Kushal and Lakhan."))) + final("Option 3"),
 [("1", "Misses Lakhan."), ("2", "Misses Kushal."), ("4", "Nihal never pairs with Mangal.")])
P.dq(10, T(10), D[10]["opts"], "MCQ", "3", "Medium", "List every possible sum.",
 steps(("Sums", p("Kushal 6; Lakhan 8 or 9; Mangal 8 or 9; Nihal 12. 10 never occurs."))) + final("Option 3"),
 [("1", "Possible."), ("2", "Possible."), ("4", "Nihal’s sum.")])

# ---------------- Set 3: Grade recovery (Q11–15) ----------------
P.dilr_set(3, "Set 3 — A grade recovery programme", DIR,
 p("250 freshmen took Calculus I. Students with grades B, C, D or F in the first mid-semester exam could join a grade recovery programme (GRP).") +
 table(["Grade", "A", "B", "C", "D", "F"], [["Before", "25", "30", "60", "80", "55"], ["In GRP", "0", "27", "x", "78", "53"], ["After", "27", "71", "44", "53", "17"]]) +
 p("Of the GRP participants, 35% improved to grade C or better; the rest either didn’t improve or didn’t reach C. No grade went down. 38 students who started with D or F and didn’t improve withdrew; nobody else withdrew. One student each from D and B jumped to grade A."),
 "DILR::DI::Data_Tabulation",
 steps(("Withdrawals", p("250 − 212 (the ‘after’ total) = 38, as stated.")),
       ("Into B", p("B keeps its 29 (one went to A), so 71 − 29 = 42 students moved up into B.")),
       ("Into C", p("C after = 60 − (C → B) + (D → C) + (F → C) = 44, so C → B = 16 + (D → C) + (F → C).")),
       ("x", p("Improved to C or better = 2 + 42 + (D → C) + (F → C) = 0.35(158 + x). The counts only fit when x = 42: then 70 improved, D → C + F → C = 26, C → B = 42 (every C participant), and nobody from D or F reached B."))) +
 final("x = 42; all 42 C participants moved to B; D and F improvers went only to C (or F to D)."),
 p("The C row and the 35% equation lock together; trying values of x shows only 42 fits."),
 p("<b>Flow tables:</b> write each ‘after’ count as stay + inflow − outflow."))
P.dq(11, T(11), [], "TITA", "42", "Hard", "35% of participants is a whole number.",
 steps(("Solve", p("Only x = 42 makes every count consistent: 200 participants, 70 improved."))) + final("42"))
P.dq(12, T(12), D[12]["opts"], "MCQ", "3", "Easy", "B can only improve to A.",
 steps(("Count", p("27 took part; one moved to A; 26 didn’t improve."))) + final("Option 3"),
 [("1", "Miscount."), ("2", "Forgets the one who reached A."), ("4", "It is fixed.")])
P.dq(13, T(13), D[13]["opts"], "MCQ", "3", "Hard", "F → C at most 26.",
 steps(("F participants", p("53 = (F → C) + (F → D) + 15 who stayed F + F withdrawals. With F → C = 26 and F → D = 0, F withdrawals = 12."))) + final("Option 3"),
 [("1", "Not the maximum."), ("2", "Not the maximum."), ("4", "Too many.")])
P.dq(14, T(14), [], "TITA", "20", "Hard", "Maximise D-stayers; Y is fixed.",
 steps(("Y", p("Didn’t take part: A 25, B 3, C 60 − 42 = 18: Y = 46.")),
       ("X", p("F stayers 15; D stayers in GRP at most 51 (when no F student moved to D).")), ("Difference", p("66 − 46 = 20."))) + final("20"))
P.dq(15, T(15), D[15]["opts"], "MCQ", "4", "Hard", "Withdrawals 38 in ratio 8 : 11: D 16, F 22.",
 steps(("F", p("53 − 15 − 22 = 16 F students improved, all to C or D (none to B).")),
       ("Check", p("‘15 from F to B’ is impossible: no F student reached B."))) + final("Option 4"),
 [("1", "Possible: D improvers range from 11 to 27."), ("2", "Always true."), ("3", "Possible.")])

# ---------------- Set 4: Bill passing (Q16–20) ----------------
P.dilr_set(4, "Set 4 — Passing bills in an accounts office", DIR,
 p("Employees A, B and C (C the most senior, then B, then A) pass bills. Each new bill arrives at A; an employee can pass a bill, keep it pending to pass the next day, or forward it to the next senior. The previous week ended with nothing unpassed.") +
 table(["Day", "Passed", "Kept", "Top one"], [["Mon", "3", "17", "3"], ["Tue", "21", "4", "10"], ["Wed", "8", "1", "4"], ["Thu", "4", "1", "3"], ["Fri", "4", "0", "2"]]) +
 p("Kept = bills kept pending and passed the next day; Top one = most bills passed by a single employee that day.") + "<ol type=\"i\"><li>Only C passed bills on Monday. From Tuesday all three passed at least one bill each day, except C on Thursday (he had none).</li>"
 "<li>C passed 10 bills in all, 2 on Friday; B passed four fewer than A.</li><li>On Monday A kept 8 and B kept 5 bills pending.</li>"
 "<li>C kept bills pending only on Monday.</li><li>From Tuesday to Friday, A passed at least one of his previous day’s pending bills each day.</li>"
 "<li>The fresh bills A passed on Tuesday equal the bills he kept pending for Wednesday.</li></ol>",
 "DILR::DI::Data_Tabulation",
 steps(("Totals", p("40 passed in all; C 10, so A + B = 30 with A − B = 4: A 17, B 13. Monday pending: C 17 − 8 − 5 = 4.")),
       ("C", p("Tuesday he clears his 4 pending (and no fresh); Wednesday 1; Thursday 0; Friday 2.")),
       ("A and B", p("Most-by-one and the A − B gap force:") +
        table(["", "Tue", "Wed", "Thu", "Fri"], [["A", "10", "3", "3", "1"], ["B", "7", "4", "1", "1"], ["C", "4", "1", "0", "2"]])),
       ("Pending", p("A clears his 8 on Tuesday plus 2 fresh, so keeps 2 for Wednesday; B keeps the other 2. Wednesday: A passes 2 old + 1 fresh, keeps 1; Thursday: 1 old + 2 fresh, keeps 1; Friday: that 1."))) +
 final("New bills: Mon 20, Tue 8, Wed 5, Thu 4, Fri 3."),
 p("Start from C, the employee with the fewest choices, then use A − B = 4 against each day’s maximum."),
 p("<b>Process flows:</b> new bills = passed fresh + newly pending; check each day’s inflow against outflow."))
P.dq(16, T(16), [], "TITA", "5", "Hard", "Fresh passes + new pending on Wednesday.",
 steps(("Wednesday", p("A passed 1 fresh and kept 1; B passed 2 fresh; C passed 1: 5 new bills."))) + final("5"))
P.dq(17, T(17), D[17]["opts"], "MCQ", "2", "Hard", "B’s fresh passes each day.",
 steps(("Count", p("Tuesday 2, Wednesday 2, Thursday 1, Friday 1: 6."))) + final("Option 2"),
 [("1", "Miscount."), ("3", "Counts a pending bill."), ("4", "Miscount.")])
P.dq(18, T(18), [], "TITA", "1", "Hard", "B passed 1 bill on Thursday and had nothing pending.",
 steps(("Read", p("A forwarded 1 bill to B on Thursday."))) + final("1"))
P.dq(19, T(19), D[19]["opts"], "MCQ", "4", "Hard", "Check Friday for III.",
 steps(("I", p("A only passed his pending bill on Friday, so all 3 new bills went up: true.")), ("II", p("True: B kept 2.")),
       ("III", p("Friday: A passed 1, C passed 2: false."))) + final("Option 4"),
 [("1", "III is false."), ("2", "III is false; I is true."), ("3", "II is true too.")])
P.dq(20, T(20), D[20]["opts"], "MCQ", "2", "Medium", "A passed 3 on Wednesday: 2 were pending.",
 steps(("Read", p("3 − 2 = 1 fresh bill."))) + final("Option 2"),
 [("1", "He passed one fresh."), ("3", "Only two were pending."), ("4", "All three can’t be fresh.")])
