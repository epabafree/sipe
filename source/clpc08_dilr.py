# -*- coding: utf-8 -*-
# Cope Launcher PC 8 (2023): DILR (19 of 20; Q15 left out).
import re
from fmt import steps, final, trap, why, table, p
from clpc08 import P

DIR = "Answer the questions on the basis of the information given below."
D = P.Q["DILR"]
def T(n): return re.sub(r"\s(I{1,3})\. ", r"<br>\1. ", re.sub(r"\s*\n\s*", " ", D[n]["q"]))
def O(n): return [o.replace("\n", " ") for o in D[n]["opts"]]

P.dilr_set(1, "Set 1 — A coaching programme’s pass record", DIR,
 p("A coaching company prepares students for an admission test held each December. Every student enrolled in a year takes the test that year; those who fail get one more attempt the next year. "
   "Of first-attempt failures, 20% pass on the second attempt. In 2017, 28 students passed on their second attempt. Nobody is re-admitted.") +
 p("For each year the table gives the students who passed on the first attempt, and the cumulative number who had failed a first attempt since the programme began.") +
 table(["Year", "1st-try passes", "Fails so far"], [["2016", "750", "660"], ["2017", "930", "860"], ["2018", "1,210", "1,170"], ["2019", "1,870", "1,290"], ["2020", "3,000", "1,510"], ["2021", "5,250", "1,710"], ["2022", "9,860", "1,870"]]),
 "DILR::DI::Data_Tabulation",
 steps(("First-year fails", p("28 is 20% of 2016’s failures, so 140 failed in 2016 (the programme began earlier: 660 is cumulative).")),
       ("Yearly fails", p("Differences of the cumulative column: 2017 200, 2018 310, 2019 120, 2020 220, 2021 200, 2022 160.")),
       ("Enrolment", p("Passes + fails that year; second-attempt passes next year are 20% of these fails."))) +
 final("Enrolment = 1st-attempt passes + that year’s fails."),
 p("The cumulative column hides the yearly figures; 28 unlocks 2016."),
 p("<b>Cumulative tables:</b> difference them first."))
P.dq(1, T(1), [], "TITA", "1130", "Easy", "Passes + fails in 2017.", steps(("Sum", p("930 + 200 = 1,130."))) + final("1130"))
P.dq(2, T(2), [], "TITA", "62", "Easy", "20% of 2018’s fails.", steps(("Compute", p("0.2 × 310 = 62."))) + final("62"))
P.dq(3, T(3), O(3), "MCQ", "4", "Medium", "80% of the 2016–22 fails.",
 steps(("Fails", p("140 + 200 + 310 + 120 + 220 + 200 + 160 = 1,350.")), ("Never pass", p("80% of 1,350 = 1,080."))) + final("Option 4"),
 [("1", "That’s all first-attempt fails."), ("2", "Slip."), ("3", "Leaves out the 2022 group.")])
P.dq(4, T(4), O(4), "MCQ", "2", "Easy", "Enrolment = passes + fails.",
 steps(("2022", p("9,860 + 160 = 10,020.")), ("2021", p("5,250 + 200 = 5,450.")), ("Difference", p("4,570."))) + final("Option 2"),
 [("1", "Slip."), ("3", "Slip."), ("4", "Slip.")])
P.dq(5, T(5), O(5), "MCQ", "4", "Medium", "Fails are a tiny share late on.",
 steps(("Rates", p("(passes + 0.2 × fails) ÷ enrolment. 2019: 1,894/1,990 = 95.2%. 2020: 3,044/3,220 = 94.5%. 2021: 5,290/5,450 = 97.1%. 2022: 9,892/10,020 = 98.7%."))) + final("Option 4"),
 [("1", "95.2%."), ("2", "94.5%."), ("3", "97.1%.")])

P.dilr_set(2, "Set 2 — Eight students in a word game", DIR,
 p("Eight students (Jai, Keya, Laya, Maan, Neel, Omar, Piya, Ram), roll numbers 1–8, sit in a row facing north. Each guesses a different word from FUTURE, RHOMBUS, DRIZZLE, TROPHY, BREEZY, PRETTY, HEALTH, FRIEND.") +
 p("Vowels score 1, Z scores 10; the other letters B to Y score 2, 3, 4, 5, 6 in turn, repeating (B 2, C 3, D 4, F 5, G 6, H 2, …). A word’s score is the sum of its letters.") +
 "<ol type=\"i\"><li>Omar’s roll < Maan’s < both Jai’s and Ram’s. Laya < Neel < Piya. Laya’s roll is twice Maan’s, which is three times Keya’s.</li>"
 "<li>Omar scored 2 more than Maan, who scored 10 more than Piya. Jai and Neel scored the same. Laya’s score is half that of roll 5.</li>"
 "<li>Roll 7’s word has no E.</li>"
 "<li>The student between Keya and Jai has the top score. The lowest scorer sits second to the left of Neel. The 23-scorer sits immediately right of Piya. The 25-scorer sits between Keya and Laya, who is at the far left.</li></ol>",
 "DILR::LR::Puzzles",
 steps(("Scores", p("FUTURE 15, RHOMBUS 23, DRIZZLE 36, TROPHY 19, BREEZY 25, PRETTY 19, HEALTH 13, FRIEND 18.")),
       ("Rolls", p("Keya 1, Maan 3, Laya 6; then Omar 2, Neel 7, Piya 8, and Jai/Ram take 4 and 5.")),
       ("Seats", p("Left to right:") + table(["Student", "Word", "Score", "Roll"], [["Laya", "FRIEND", "18", "6"], ["Omar", "BREEZY", "25", "2"], ["Keya", "FUTURE", "15", "1"], ["Ram", "DRIZZLE", "36", "5"], ["Jai", "PRETTY", "19", "4"], ["Piya", "HEALTH", "13", "8"], ["Maan", "RHOMBUS", "23", "3"], ["Neel", "TROPHY", "19", "7"]]))) +
 final("A unique arrangement."),
 p("The roll chain (Keya × 3 = Maan, × 2 = Laya) forces Keya 1, Maan 3, Laya 6."),
 p("<b>Linked chains:</b> multiply-out relations pin roll numbers before seating."))
P.dq(6, T(6), [], "TITA", "23", "Easy", "Roll 4 is Jai.", steps(("Neighbours", p("Ram 36 and Piya 13: 23."))) + final("23"))
P.dq(7, T(7), O(7), "MCQ", "3", "Medium", "6-point letters: G, M, S, Y.",
 steps(("Count", p("RHOMBUS M, S; TROPHY Y; BREEZY Y; PRETTY Y: 5."))) + final("Option 3"), [("1", "Misses one."), ("2", "Misses two."), ("4", "Over.")])
P.dq(8, T(8), O(8), "MCQ", "2", "Medium", "Check each.",
 steps(("I", p("Omar 25; neighbours 18 and 15: correct.")), ("II", p("Keya seat 3, Maan seat 7: correct.")), ("III", p("Ram’s neighbours guessed FUTURE and PRETTY: not correct."))) + final("Option 2"),
 [("1", "II is correct."), ("3", "Both correct."), ("4", "II is correct.")])
P.dq(9, T(9), O(9), "MCQ", "4", "Easy", "Read the table.", steps(("Read", p("Keya 15, roll 1."))) + final("Option 4"),
 [("1", "Omar’s roll is 2."), ("2", "Maan’s roll is 3."), ("3", "Piya’s roll is 8.")])
P.dq(10, T(10), O(10), "MCQ", "2", "Easy", "Seats 1, 3, 5, 7 vs 2, 4, 6, 8.",
 steps(("Sums", p("18 + 15 + 19 + 23 = 75; 25 + 36 + 13 + 19 = 93: 25 : 31."))) + final("Option 2"), [("1", "Slip."), ("3", "Slip."), ("4", "Slip.")])

P.dilr_set(3, "Set 3 — Gossip routes", DIR,
 p("Five boys A–E each have a secret and share everything they know only with friends. The friend pairs are AB, AC, AD, AE, BC, BE, CD and DE (B–D and C–E are not friends).") +
 p("A gossip route is an order of all five boys in which each neighbour pair are friends. The first boy passes his secret to the second, who passes both to the third, and so on; the last passes nothing on. So the boy in position k knows k secrets."),
 "DILR::LR::Puzzles",
 steps(("Method", p("List Hamiltonian paths in the friendship graph with the required ends."))) + final("Position k knows k secrets."),
 p("Missing edges B–D and C–E prune most orders quickly."),
 p("<b>Path counting:</b> fix the ends, then try the middle three."))
P.dq(11, T(11), O(11), "MCQ", "4", "Medium", "A _ _ _ E.",
 steps(("Routes", p("C must be in the middle (B–D isn’t an edge): A-B-C-D-E or A-D-C-B-E.")), ("Third to hear", p("Position 4: D or B."))) + final("Option 4"),
 [("1", "C is second to hear."), ("2", "Only one route."), ("3", "Only one route.")])
P.dq(12, T(12), [], "TITA", "3", "Medium", "B’s neighbour: A or C. E’s: A or D.",
 steps(("Routes", p("B-A-C-D-E, B-C-A-D-E, B-C-D-A-E: 3."))) + final("3"))
P.dq(13, T(13), O(13), "MCQ", "4", "Medium", "D’s neighbour: C or E.",
 steps(("Routes", p("D-C-B-E-A (C knows 2) and D-E-B-C-A (C knows 4)."))) + final("Option 4"),
 [("1", "C never starts."), ("2", "One route only."), ("3", "Not possible.")])
P.dq(14, T(14), O(14), "MCQ", "2", "Hard", "F starts; A is second.",
 steps(("Routes", p("Friends now AC, AE, BC, BE, CD, DE, AF. From A: A-C-B-E-D, A-C-D-E-B, A-E-B-C-D, A-E-D-C-B.")), ("D knows", p("6 or 4: sum 10."))) + final("Option 2"),
 [("1", "Slip."), ("3", "Slip."), ("4", "Slip.")])

P.dilr_set(4, "Set 4 — Painting a cube in three layers", DIR,
 p("216 unit cubes are painted Green all over. They are grouped into 2 × 2 × 2 cubes whose outer faces are painted Yellow; these are put together into a 6 × 6 × 6 cube whose outer faces are painted Red; then everything is taken apart. The last colour painted on a face is its only colour."),
 "DILR::LR::Puzzles",
 steps(("Each unit cube", p("In its 2 × 2 × 2 block, every unit cube has exactly 3 faces outward (Yellow) and 3 inward (Green).")),
       ("Red", p("Some of the outward faces lie on the big cube’s surface and turn Red: corners of the big cube 3, edges 2, face cubes 1."))) +
 final("Green 3; Yellow + Red share the other 3."),
 p("Every unit cube is a corner of its 2 × 2 × 2 block."),
 p("<b>Layered painting:</b> track faces from the innermost grouping outwards."))
P.dq(16, T(16), O(16), "MCQ", "2", "Easy", "Red faces = big cube’s surface.",
 steps(("Ratio", p("6 × 36 = 216 of 1,296 faces: 16.67%."))) + final("Option 2"), [("1", "Slip."), ("3", "Slip."), ("4", "Slip.")])
P.dq(17, T(17), [], "TITA", "144", "Medium", "Any cube with 1 or 2 Red faces has all three colours.",
 steps(("Count", p("Green is always there; all three colours needs 1 or 2 Red faces. The 64 cubes of the inner 4 × 4 × 4 have no Red; the 8 corners have 3 Red (no Yellow). 216 − 64 − 8 = 144."))) + final("144"))
P.dq(18, T(18), [], "TITA", "96", "Medium", "Exactly one Red face.",
 steps(("Count", p("Unit cubes with one face on the big cube’s surface: in each 6 × 6 face, the 4 × 4 cells not on an edge = 16, × 6 = 96."))) + final("96"))
P.dq(19, T(19), O(19), "MCQ", "3", "Medium", "One face of the unpainted pair always faces inward.",
 steps(("Why", p("In a 2 × 2 × 2 block, along each axis one face of a unit cube is outside and one inside. So exactly one of the two unpainted faces is never repainted: 216."))) + final("Option 3"),
 [("1", "Slip."), ("2", "Slip."), ("4", "Slip.")])
P.dq(20, T(20), O(20), "MCQ", "3", "Hard", "Centres of 3 × 3 × 3 blocks stay Green.",
 steps(("Blocks", p("Each 3 × 3 × 3 block sits at a corner of the big cube: three of its faces end up Red, the other three Yellow.")),
       ("One colour", p("Only each block’s centre cube stays all Green: 8.")),
       ("Two colours", p("Label a block’s cells 0–2 with 0 on the Red sides. Cubes whose outer faces are all Red have every coordinate in {0, 1} but are not (1, 1, 1): 7. Likewise 7 with only Yellow. 14 × 8 = 112.")),
       ("Ratio", p("8 : 112 = 1 : 14."))) + final("Option 3"),
 [("1", "Slip."), ("2", "Slip."), ("4", "Slip.")])
