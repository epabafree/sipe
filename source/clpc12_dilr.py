# -*- coding: utf-8 -*-
# Cope Launcher PC 12 (2023): DILR (20 of 20).
import re
from fmt import steps, final, trap, why, table, p
from clpc12 import P

DIR = "Answer the questions on the basis of the information given below."
D = P.Q["DILR"]
def T(n): return re.sub(r"\s(Statement (?:I{1,3}|IV):|I{1,3}\.)", r"<br>\1", re.sub(r"\s*\n\s*", " ", D[n]["q"]))
def O(n): return [o.replace("\n", " ") for o in D[n]["opts"]]

P.dilr_set(1, "Set 1 — Capturing kingdoms", DIR,
 p("Six gamers A–F each start with 10,000 soldiers. Capturing a kingdom multiplies the army by its secret number; the eight kingdoms Z, X, Y, V, U, T, S, R hold 3, 5, 7, 8, 11, 17, 19 and 23 in some order, and each gamer captures each kingdom at most once.") +
 p("Final armies, in some order: 61.6 lakh, 1.32 crore, 43.7 lakh, 1.955 crore, 80.5 lakh, 56.1 lakh.") +
 "<ol type=\"i\"><li>Only E captured R; exactly two gamers captured Y.</li><li>Only B and C captured S; C did not capture U.</li>"
 "<li>S’s number is larger than Z’s; T has the largest number.</li><li>Only B and D captured Z; only A and C captured X.</li>"
 "<li>B captured the most kingdoms; F ended with the largest army.</li></ol>",
 "DILR::LR::Puzzles",
 steps(("Factor", p("Divide by 10,000: 616 = 8·7·11, 1320 = 8·3·5·11, 437 = 19·23, 1955 = 5·17·23, 805 = 5·7·23, 561 = 3·11·17.")),
       ("R, T", p("Only 19 appears in a single product, so R = 19 and E = 437. T, the largest, is 23.")),
       ("B, F", p("B has the most kingdoms: 1320 (four). F has the largest army: 1955.")),
       ("S, Z", p("S and Z each belong to B and one other gamer only; in 1320, just 8 and 3 appear in exactly one other product. S > Z, so S = 8 (C = 616) and Z = 3 (D = 561).")),
       ("X, Y, U, V", p("X (A and C only) is 7, giving A = 805. Y, in exactly two products, is 17. C didn’t take U, so U = 5 and V = 11.")),
       ("Table", table(["Gamer", "Kingdoms", "Product"], [["A", "X, U, T", "7·5·23"], ["B", "S, U, V, Z", "8·5·11·3"], ["C", "S, V, X", "8·11·7"], ["D", "V, Y, Z", "11·17·3"], ["E", "R, T", "19·23"], ["F", "T, U, Y", "23·5·17"]]))) +
 final("Z 3, U 5, X 7, S 8, V 11, Y 17, R 19, T 23."),
 p("Every army is a product of distinct secret numbers: factor first."),
 p("<b>Product-coded sets:</b> prime factorisations make the assignment rigid."))
P.dq(1, T(1), O(1), "MCQ", "2", "Easy", "F: T, U, Y.", steps(("Count", p("3."))) + final("Option 2"), [("1", "Slip."), ("3", "That’s B."), ("4", "Slip.")])
P.dq(2, T(2), O(2), "MCQ", "4", "Easy", "D: V, Y, Z; B: S, U, V, Z.", steps(("Difference", p("Y."))) + final("Option 4"), [("1", "Both have Z."), ("2", "D lacks S."), ("3", "Both have V.")])
P.dq(3, T(3), [], "TITA", "11", "Medium", "From the table.", steps(("Read", p("V = 11."))) + final("11"))
P.dq(4, T(4), O(4), "MCQ", "2", "Easy", "Count captors.", steps(("Two each", p("Z (B, D), X (A, C), Y (D, F), S (B, C). V, U, T have three."))) + final("Option 2"), [("1", "V has three."), ("3", "T has three."), ("4", "U and V have three.")])

P.dilr_set(2, "Set 2 — Grading an aptitude test", DIR,
 p("Five candidates each marked one of six grades for all 25 questions. Points: E 5, VG 4, G 3, F 2, P 1, D 0. Totals: Alex 79, Bella 58, Chris 74, David 55, Emily 42. Known counts (blank = unknown):") +
 table(["", "E", "VG", "G", "F", "P", "D"], [["Alex", "6", "9", "2", "", "", ""], ["Bella", "", "3", "1", "4", "", ""], ["Chris", "", "", "4", "6", "6", ""], ["David", "", "", "", "6", "6", "5"], ["Emily", "3", "3", "3", "", "", ""]]),
 "DILR::DI::Data_Tabulation",
 steps(("Alex", p("Known 72 from 17 questions: 8 left score 7 with F, P, D: 2f + p = 7, giving (F, P, D) = (0, 7, 1), (1, 5, 2), (2, 3, 3), (3, 1, 4).")),
       ("Bella", p("Known 23 from 8: 17 left score 35 with E, P, D: 5e + p = 35, giving (E, P, D) = (7, 0, 10), (6, 5, 6), (5, 10, 2).")),
       ("Chris", p("Known 30 from 16: 9 left score 44 with E, VG, D: only (E, VG, D) = (8, 1, 0).")),
       ("David", p("Known 18 from 17: 8 left score 37 with E, VG, G: 2e + v = 13, giving (5, 3, 0) or (6, 1, 1).")),
       ("Emily", p("Known 36 from 9: 16 left score 6 with F, P, D: (0, 6, 10), (1, 4, 11), (2, 2, 12), (3, 0, 13)."))) +
 final("Only Chris is fully fixed."),
 p("Blanks are unknown, not zero."),
 p("<b>Score-count sets:</b> two equations (count, points) per person."))
P.dq(5, T(5), O(5), "MCQ", "2", "Medium", "Who has one solution?", steps(("Read", p("Chris only."))) + final("Option 2"), [("1", "Three cases."), ("3", "Two cases."), ("4", "David has two.")])
P.dq(6, T(6), [], "TITA", "1", "Medium", "Alex’s D − F.", steps(("Cases", p("1 − 0, 2 − 1, 3 − 2, 4 − 3: always 1."))) + final("1"))
P.dq(7, T(7), O(7), "MCQ", "3", "Medium", "Check each against the cases.",
 steps(("I", p("Emily D 11: possible.")), ("II", p("David (5, 3, 0) has no G: possible.")), ("III", p("Bella D is 10, 6 or 2: false.")), ("IV", p("Alex can mark 7 P: false.")), ("Count", p("2."))) + final("Option 3"),
 [("1", "III and IV fail."), ("2", "Two fail."), ("4", "I and II can hold.")])
P.dq(8, T(8), O(8), "MCQ", "4", "Easy", "Bella’s E − D.", steps(("Cases", p("7 − 10, 6 − 6, 5 − 2: magnitude 3, 0, 3."))) + final("Option 4"), [("1", "3 too."), ("2", "0 too."), ("3", "Never 4.")])

P.dilr_set(3, "Set 3 — A week of classes at four centres", DIR,
 p("From Sunday to Friday, each of four centres C1–C4 teaches each of six subjects once (one class a day). Each of six teachers teaches exactly one class at each centre, never two centres on the same day. Who can teach what:") +
 table(["Subject", "Teachers"], [["History", "Amit, Bhagat"], ["Political", "Bhagat, Charan"], ["Geography", "Charan, Dilip"], ["English", "Dilip, Eknath"], ["Economics", "Eknath, Fateh"], ["Hindi", "Fateh, Amit"]]) +
 p("Known entries (subject or teacher):") +
 table(["", "C1", "C2", "C3", "C4"], [["Sun", "Hist", "Charan", "", "Hindi"], ["Mon", "", "", "", "Charan"], ["Tue", "Bhagat", "", "Fateh", ""], ["Wed", "Geog", "Amit", "Eng", "Bhagat"], ["Thu", "", "Hist", "Dilip", "Hist"], ["Fri", "Econ", "Fateh", "", ""]]),
 "DILR::LR::Scheduling",
 steps(("Solve", p("Working centre by centre and checking that no teacher is in two places on one day leaves a single timetable (subject/teacher):") +
        table(["", "C1", "C2", "C3", "C4"], [["Sun", "Hi A", "Po C", "Hi B", "Hn F"], ["Mon", "En D", "En E", "Hn A", "Ge C"], ["Tue", "Po B", "Ge D", "Ec F", "Ec E"], ["Wed", "Ge C", "Hn A", "En E", "Po B"], ["Thu", "Hn F", "Hi B", "Ge D", "Hi A"], ["Fri", "Ec E", "Ec F", "Po C", "En D"]]) + p("Hi History, Po Political, Ge Geography, En English, Ec Economics, Hn Hindi; teachers by initial."))) +
 final("A unique timetable."),
 p("Each teacher appears once per centre: four days a week each."),
 p("<b>Timetable grids:</b> fill the centre with the most givens first."))
P.dq(9, T(9), O(9), "MCQ", "4", "Easy", "Read C4, Friday.", steps(("Read", p("English (Dilip)."))) + final("Option 4"), [("1", "Tuesday."), ("2", "Thursday."), ("3", "Monday.")])
P.dq(10, T(10), O(10), "MCQ", "3", "Medium", "Repeats in a row.", steps(("Days", p("Sun (History), Mon (English), Tue (Economics), Thu (History), Fri (Economics): 5. Only Wednesday has four different subjects."))) + final("Option 3"), [("1", "Slip."), ("2", "Slip."), ("4", "Wednesday differs.")])
P.dq(11, T(11), [], "TITA", "2", "Medium", "List each teacher’s days.",
 steps(("Days", p("Amit Sun, Mon, Wed, Thu. Bhagat Sun, Tue, Wed, Thu ✓. Charan Sun, Mon, Wed, Fri. Dilip Mon, Tue, Thu, Fri. Eknath Mon, Tue, Wed, Fri ✓. Fateh Sun, Tue, Thu, Fri.")), ("Count", p("2."))) + final("2"))
P.dq(12, T(12), O(12), "MCQ", "3", "Easy", "Check the grid.", steps(("I", p("C3 Friday: Charan ✓.")), ("II", p("Dilip does teach Geography at C2 on Tuesday: false.")), ("III", p("C4 Wednesday: Political by Bhagat ✓."))) + final("Option 3"),
 [("1", "II is false."), ("2", "II is false."), ("4", "II is false.")])

P.dilr_set(4, "Set 4 — A coded addition", DIR,
 p("Each letter A–J stands for a different digit 0–9:") +
 '<p class="quote" style="font-family:monospace;white-space:pre">  A D A H B C\n+ A H C C A D\n= D A J E G E</p>',
 "DILR::LR::Puzzles",
 steps(("Lead", p("The sum has six digits, so 2A plus any carry is D, a single digit.")),
       ("Solve", p("Working the columns gives A = 3, D = 7, H = 6 and two sums:") +
        p("373682 + 362237 = 735919 (B 8, C 2, E 9, G 1, J 5)") + p("373691 + 361137 = 734828 (B 9, C 1, E 8, G 2, J 4)") +
        p("F and I don’t appear; they take the two digits left over (0 and 4, or 0 and 5) either way round: four codings in all."))) +
 final("A 3, D 7, H 6 fixed."),
 p("The sum has six digits, so A + A plus any carry stays below 10."),
 p("<b>Cryptarithms:</b> start from the leading column and the carries."))
P.dq(13, T(13), [], "TITA", "6", "Medium", "Fixed.", steps(("Read", p("H = 6."))) + final("6"))
P.dq(14, T(14), O(14), "MCQ", "4", "Medium", "E is 8 or 9.", steps(("Sum", p("17."))) + final("Option 4"), [("1", "Slip."), ("2", "Slip."), ("3", "Slip.")])
P.dq(15, T(15), O(15), "MCQ", "3", "Medium", "F takes a leftover digit.", steps(("Values", p("0, 4 or 5: 3."))) + final("Option 3"), [("1", "More than one."), ("2", "Three."), ("4", "Only three.")])
P.dq(16, T(16), [], "TITA", "2", "Medium", "Odd in every solution.", steps(("Read", p("A 3 and D 7: 2."))) + final("2"))

P.dilr_set(5, "Set 5 — Formal shoes as a share of output", DIR,
 p("Three companies make only formal and casual shoes. Formal shoes as a percentage of each company’s output:") +
 table(["", "2020", "2021", "2022"], [["Azur", "20%", "60%", "50%"], ["Brez", "30%", "50%", "40%"], ["Czir", "60%", "30%", "70%"]]),
 "DILR::DI::Graphs_and_Charts",
 steps(("Method", p("Casual share = 100% − formal. Link years through whatever count the question holds fixed."))) +
 final("Work in shares, then scale."),
 p("Percentages give no sizes until a question ties two counts together."),
 p("<b>Share charts:</b> convert to counts only through a given link."))
P.dq(17, T(17), O(17), "MCQ", "3", "Medium", "0.6·T₂₁ = 0.8·T₂₀ = 0.5·T₂₂.", steps(("Ratio", p("T₂₀ : T₂₁ : T₂₂ = 15 : 20 : 24.")), ("Check", p("480 : 640 needs 768, not 780."))) + final("Option 3"), [("1", "15 : 20 : 24."), ("2", "15 : 20 : 24."), ("4", "15 : 20 : 24.")])
P.dq(18, T(18), [], "TITA", "3000", "Medium", "Brez 2020: casual 70% = 2100.", steps(("Formal", p("Brez total 3000, formal 900.")), ("Totals", p("Azur 900/0.2 = 4500, Czir 900/0.6 = 1500.")), ("Average", p("9000 ÷ 3 = 3000."))) + final("3000"))
P.dq(19, T(19), O(19), "MCQ", "2", "Medium", "2021: formal 1500.", steps(("Formal", p("1200, 1500, 1800 at 30%, 50%, 40%: totals 4000, 3000, 4500.")), ("Casual", p("2800, 1500, 2700 = 28 : 15 : 27."))) + final("Option 2"), [("1", "Slip."), ("3", "Slip."), ("4", "Slip.")])
P.dq(20, T(20), O(20), "MCQ", "1", "Medium", "Formal f each year.",
 steps(("I", p("Casual 2020 = f·4/6, 2021 = f·7/3: 3.5 times, a 250% rise ✓.")), ("II", p("Total falls from f/0.6 to f/0.7: 14.3%, not more than 15%.")), ("III", p("Total = f(5/3 + 10/3 + 10/7) = 45f/7; 2500 needs f = 388.9, not whole."))) + final("Option 1"),
 [("2", "II is false."), ("3", "II is false."), ("4", "Both false.")])
