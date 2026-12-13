# -*- coding: utf-8 -*-
# Cope Launcher PC 2 (2023): DILR (20 of 20).
from fmt import steps, final, trap, why, table, p
from clpc02 import P

DIR = "Answer the questions on the basis of the information given below."
D = P.Q["DILR"]
TAGS = [["T1", "R", "6", "4", "7", "3", "5"], ["", "S", "5", "3", "4", "5", "8"], ["T2", "R", "4", "5", "6", "4", "6"], ["", "S", "3", "4", "5", "6", "7"],
        ["T3", "R", "6", "7", "3", "5", "4"], ["", "S", "3", "4", "6", "4", "8"], ["T4", "R", "7", "4", "3", "5", "6"], ["", "S", "4", "3", "7", "6", "5"],
        ["T5", "R", "8", "5", "3", "4", "5"], ["", "S", "5", "3", "6", "7", "4"]]

# ---------------- Set 1: Tagging questions (Q1–5) ----------------
P.dilr_set(1, "Set 1 — Two people tagging test questions", DIR,
 p("Rohan (R) and Sidhu (S) tag the questions of five tests, 1 to 5, before upload. Rohan always tags QA and DI questions correctly, and Sidhu always tags Reasoning, English and GK questions correctly. Any other question either of them may tag as any of the five topics. Each test has 25 questions, with at least one question from each of the five topics.") +
 p("The number of questions each person tagged under each topic:") +
 table(["Test", "By", "QA", "DI", "Rea", "Eng", "GK"], TAGS),
 "DILR::DI::Data_Tabulation",
 steps(("What a tag tells you", p("Rohan’s QA tags include every real QA question, so real QA ≤ Rohan’s QA count; likewise DI. Sidhu’s Reasoning, English and GK counts are upper limits for those topics. Nothing else is known.")),
       ("Bounds", p("For each test: QA ≤ R’s QA, DI ≤ R’s DI, Rea ≤ S’s Rea, Eng ≤ S’s Eng, GK ≤ S’s GK, every topic ≥ 1, and the five add up to 25. A lower bound comes from the others being at their maximum.")),
       ("Example", p("Test 1: QA + DI ≤ 10, so Rea + Eng + GK ≥ 15; with Rea ≤ 4 and Eng ≤ 5, GK ≥ 6."))) +
 final("Each topic’s real count lies between a lower bound from the 25-question total and an upper bound from the reliable tagger."),
 p("Treat the reliable tagger’s count as a ceiling; the floor comes from 25 minus every other ceiling."),
 p("<b>Partly reliable data:</b> turn each reliable statement into an inequality, then squeeze."))
P.dq(1, D[1]["q"], D[1]["opts"], "MCQ", "2", "Medium", "Floor and ceiling for GK.",
 steps(("Ceiling", p("Sidhu’s GK count: 8.")), ("Floor", p("25 − (6 + 4 + 4 + 5) = 6."))) + final("Option 2"),
 [("1", "5 is below the floor."), ("3", "4 and 5 are too few; 8 is missing."), ("4", "4 and 5 are too few.")])
P.dq(2, D[2]["q"].replace("\n", " "), [], "TITA", "4", "Medium", "With English at 4, push the other ceilings.",
 steps(("Test 2", p("Rea ≤ 5, Eng = 4, GK ≤ 7: at most 16, so QA + DI ≥ 9. But QA ≤ 4 and DI ≤ 5, so QA = 4 and DI = 5."))) + final("4"))
P.dq(3, D[3]["q"], [], "TITA", "2", "Hard", "Least Reasoning = 25 − all other ceilings (at least 1).",
 steps(("Each test", p("Test 1: 25 − (6 + 4 + 5 + 8) = 2. Test 2: 25 − (4 + 5 + 6 + 7) = 3. Test 3: 25 − 25 = 0, so 1. Test 4: 25 − (7 + 4 + 6 + 5) = 3. Test 5: 25 − (8 + 5 + 7 + 4) = 1.")),
       ("Average", p("(2 + 3 + 1 + 3 + 1) ÷ 5 = 2."))) + final("2"))
P.dq(4, D[4]["q"], D[4]["opts"], "MCQ", "4", "Medium", "Test 3: which floors are 1?",
 steps(("Floors", p("Ceilings 6, 7, 6, 4, 8 add to 31. QA floor 25 − 25 = 0 → 1; DI 25 − 24 = 1; Rea 25 − 25 → 1; Eng 25 − 27 → 1; GK 25 − 23 = 2.")),
       ("Count", p("Four topics can be 1; GK can’t."))) + final("Option 4"),
 [("1", "Miscount."), ("2", "Miscount."), ("3", "Miscount.")])
P.dq(5, D[5]["q"], D[5]["opts"], "MCQ", "3", "Medium", "Find the statement that isn’t always true.",
 steps(("Check", p("Test 2 QA floor 25 − 23 = 2: (1) true. Test 5 English floor 25 − 23 = 2: (2) true. Test 4 DI floor 25 − 25 → 1, so (4) true. Test 5 GK floor 25 − 26 → 1, so GK can be 1 and (3) is false."))) + final("Option 3"),
 [("1", "Always true."), ("2", "Always true."), ("4", "True: DI can be 1.")])

# ---------------- Set 2: Switch panel (Q6–10) ----------------
P.dilr_set(2, "Set 2 — Switching on appliances from a panel", DIR,
 p("Eight appliances, two each of four types (air conditioner, water heater, refrigerator, clothes dryer), are each switched on by pressing three or five buttons at once on this panel:") +
 table(["", "Col 1", "Col 2", "Col 3"], [["Row 1", "0", "1", "2"], ["Row 2", "3", "4", "5"], ["Row 3", "6", "7", "8"], ["Row 4", "9", "10", "12"]]) +
 p("The power (in watts) produced is the product of the numbers pressed; e.g. 3, 4 and 5 give 60 W.") +
 "<ol type=\"i\"><li>An air conditioner, water heater, refrigerator and clothes dryer need 1001–2000 W, 201–1000 W, 101–200 W and 50–100 W respectively.</li>"
 "<li>Each appliance needs at least one button from every column, and two buttons from exactly one row.</li>"
 "<li>The two appliances of a type use different combinations.</li><li>The buttons for a water heater are all even or all odd.</li>"
 "<li>Over all eight, every button except 0 is pressed at least twice and at most four times; 6 and 7 exactly twice, 3 exactly three times; 9 is pressed the most times, and no other button as often.</li></ol>",
 "DILR::LR::Puzzles",
 steps(("Shapes", p("Three buttons: one per column, rows 2 + 1. Five buttons: rows 2 + 1 + 1 + 1. 0 is never pressed (it gives 0 W).")),
       ("Small types first", p("Clothes dryers (50–100 W): only 2 × 6 × 7 = 84 and 3 × 4 × 8 = 96. Water heaters, all odd or all even: 6 × 10 × 12 = 720, 1 × 3 × 5 × 7 × 9 = 945, and one more that the counts rule out.")),
       ("Counts settle the rest", p("6 and 7 are used up by the dryer and heaters; 9 must reach 4 presses. Checking every combination leaves one assignment:") +
        table(["Type", "Buttons", "W"], [["AC", "1, 4, 5, 8, 9", "1440"], ["AC", "2, 3, 4, 8, 10", "1920"], ["Heater", "6, 10, 12", "720"], ["Heater", "1, 3, 5, 7, 9", "945"],
              ["Fridge", "1, 9, 12", "108"], ["Fridge", "2, 9, 10", "180"], ["Dryer", "2, 6, 7", "84"], ["Dryer", "3, 4, 8", "96"]]) +
        p("Presses: 9 four times; 1, 2, 3, 4, 8, 10 three times; 5, 6, 7, 12 twice."))) +
 final("Unique assignment above."),
 p("Start with the narrowest power ranges (dryer, then water heater) and use the press counts to cut the air-conditioner options."),
 p("<b>Product ranges:</b> list every allowed button set for the small ranges first; there are only a handful."))
P.dq(6, D[6]["q"], D[6]["opts"], "MCQ", "2", "Hard", "Count presses in the final table.",
 steps(("Read", p("5, 6, 7 and 12."))) + final("Option 2"),
 [("1", "2 and 3 are pressed three times."), ("3", "1, 2, 9 more than twice."), ("4", "3 and 10 three times.")])
P.dq(7, D[7]["q"], D[7]["opts"], "MCQ", "3", "Hard", "Refrigerator rows.",
 steps(("Read", p("108 W and 180 W."))) + final("Option 3"),
 [("1", "Not used."), ("2", "Not used."), ("4", "Not used.")])
P.dq(8, D[8]["q"], [], "TITA", "3", "Hard", "Which rows contain 9?",
 steps(("Read", p("An air conditioner, a water heater and both refrigerators: 3 types."))) + final("3"))
P.dq(9, D[9]["q"].replace("\n\nI.", "<br>I.").replace("\n\nII.", "<br>II."), D[9]["opts"], "MCQ", "1", "Hard", "Where does 5 appear?",
 steps(("Check", p("5 is pressed twice (I true), for an air conditioner and a water heater, not a refrigerator (II false)."))) + final("Option 1"),
 [("2", "II is false."), ("3", "II is false."), ("4", "I is true.")])
P.dq(10, D[10]["q"], D[10]["opts"], "MCQ", "3", "Medium", "Count powers under 700 W.",
 steps(("Count", p("84, 96, 108, 180: 4 appliances (the heaters need 720 and 945)."))) + final("Option 3"),
 [("1", "Counts the heaters."), ("2", "Miscount."), ("4", "The count is fixed.")])

# ---------------- Set 3: Exam hall seating (Q11–15) ----------------
P.dilr_set(3, "Set 3 — Seating and marks in an exam hall", DIR,
 p("An exam hall has 16 seats in a row facing north, numbered 1 to 16 from left to right. Twelve candidates sit: five visually impaired, three paraplegic and four deaf or dumb. Each group sits in consecutive seats. From left to right, there are two vacant seats between the first and second groups and one vacant seat between the second and third.") +
 "<ol type=\"i\"><li>Binu sits immediately right of Anu; Jiya immediately right of Ira, whose seat number is greater than Binu’s.</li>"
 "<li>Keya sits in seat 16; Gina is not next to a vacant seat.</li><li>Chand is paraplegic and sits to the left of Hira.</li>"
 "<li>Laya, not the first person in the row, is next to two vacant seats and has the same disability as Jiya; Hira’s disability is different from theirs.</li>"
 "<li>Diya, Ezra and Fara are deaf or dumb and sit consecutively in that order, after the visually impaired and paraplegic groups.</li>"
 "<li>Marks are distinct integers from 79 to 90. The visually impaired have consecutive even marks; the deaf or dumb have consecutive odd marks.</li>"
 "<li>Laya and Diya ranked 1st and 2nd; the candidates in seats 9 and 10 ranked last and second last.</li></ol>",
 "DILR::LR::Puzzles",
 steps(("Blocks", p("12 people plus 3 gaps fill 15 seats; Keya is in 16, so seat 1 is empty. The deaf or dumb group is last: Diya 13, Ezra 14, Fara 15, Keya 16; seat 12 is empty.")),
       ("Seats 2–11", p("Five and three with two gaps between. Seats 9 and 10 hold the lowest two marks, 79 and 80, so they can’t both be visually impaired (even marks only): the paraplegic group is 9–11, gaps 7–8, visually impaired 2–6.")),
       ("Names", p("Laya next to two empty seats: seat 6. Then Anu 2, Binu 3, Ira 4, Jiya 5. Chand, Gina, Hira in 9–11 with Gina not by a gap and Chand left of Hira: Chand 9, Gina 10, Hira 11.")),
       ("Marks", p("Laya 90, Diya 89. Visually impaired: 90, 88, 86, 84, 82. Deaf or dumb: 89, 87, 85, 83. Paraplegic: 79, 80, 81, with Chand 79 and Gina 80."))) +
 final("Seats: 2 Anu, 3 Binu, 4 Ira, 5 Jiya, 6 Laya, 9 Chand, 10 Gina, 11 Hira, 13 Diya, 14 Ezra, 15 Fara, 16 Keya."),
 p("The ‘last two ranks in seats 9 and 10’ clue fixes which block is where."),
 p("<b>Block seating:</b> place the groups as blocks first, then the people inside them."))
P.dq(11, D[11]["q"], D[11]["opts"], "MCQ", "4", "Medium", "Who is visually impaired?",
 steps(("Read", p("Anu, Binu, Ira, Jiya, Laya: Binu, Ira, Laya all qualify."))) + final("Option 4"),
 [("1", "Ezra is deaf or dumb."), ("2", "Hira is paraplegic."), ("3", "Fara is deaf or dumb.")])
P.dq(12, D[12]["q"], D[12]["opts"], "MCQ", "3", "Hard", "Fara has an odd mark from 83–87; Chand has 79.",
 steps(("Differences", p("Fara 87, 85 or 83, minus 79: 8, 6 or 4. Never 5."))) + final("Option 3"),
 [("1", "Possible."), ("2", "Possible."), ("4", "Possible.")])
P.dq(13, D[13]["q"], D[13]["opts"], "MCQ", "3", "Medium", "Count seats between.",
 steps(("Count", p("Jiya 5, Diya 13: 7 seats between. Binu–Laya 2, Anu–Ira 1, Fara–Keya 0."))) + final("Option 3"),
 [("1", "2 seats."), ("2", "1 seat."), ("4", "Adjacent.")])
P.dq(14, D[14]["q"], D[14]["opts"], "MCQ", "2", "Medium", "Empty seats: 1, 7, 8, 12.",
 steps(("Read", p("Seat 4 (Ira) is occupied."))) + final("Option 2"),
 [("1", "Empty."), ("3", "Empty."), ("4", "Empty.")])
P.dq(15, D[15]["q"], D[15]["opts"], "MCQ", "1", "Hard", "Rank by mark: 90 is 1st … 79 is 12th.",
 steps(("Ranks", p("7th = 84 (visually impaired), 10th = 81 (paraplegic)."))) + final("Option 1"),
 [("2", "10th is paraplegic."), ("3", "7th is visually impaired."), ("4", "Neither.")])

# ---------------- Set 4: Job applications (Q16–20) ----------------
P.dilr_set(4, "Set 4 — Applications by city and department", DIR,
 p("A, B and C started a company and advertised jobs in three departments: IT, HR and Finance. Applicants came mostly from Delhi, Mumbai, Bangalore and Hyderabad, and a few from other cities. Every department had at least one applicant from each city. The table gives each city’s share of applicants and the number shortlisted; the rest were rejected.") +
 table(["City", "Applied", "Shortlisted"], [["Delhi", "25%", "8"], ["Mumbai", "30%", "6"], ["Bangalore", "15%", "2"], ["Hyderabad", "20%", "4"], ["Others", "10%", "2"]]) +
 "<ol type=\"i\"><li>More than 60% of Delhi’s applicants and more than 50% of Mumbai’s applied for IT.</li>"
 "<li>For Delhi, Mumbai and Bangalore, a city’s three department counts are all different, and in each department the three cities’ counts are all different.</li>"
 "<li>Bangalore’s HR applicants equal Hyderabad’s IT applicants; Bangalore’s IT applicants equal Hyderabad’s applicants in one of the other two departments.</li>"
 "<li>All of Bangalore’s shortlisted candidates are from HR, and they equal Bangalore’s HR applicants. In all, 19 people applied for IT.</li></ol>",
 "DILR::DI::Data_Tabulation",
 steps(("Total", p("The shares need a multiple of 20; with 8 shortlisted from Delhi, Delhi needs at least 8 applicants, so 40: Delhi 10, Mumbai 12, Bangalore 6, Hyderabad 8, others 4.")),
       ("Delhi, Mumbai, Bangalore", p("Bangalore HR = 2 shortlisted. Delhi IT ≥ 7 with distinct counts: (7, 1, 2) or (7, 2, 1). Bangalore: 1, 2, 3 in some order with HR 2. Mumbai IT ≥ 7, but 7 clashes with Delhi in the IT column, and 9 forces Mumbai’s other two to be 1 and 2, clashing in a column, so Mumbai is (8, 3, 1) with Delhi (7, 1, 2) and Bangalore (1, 2, 3).")),
       ("Hyderabad and others", p("Hyderabad IT = Bangalore HR = 2; Bangalore IT = 1 is one of Hyderabad’s others: (2, 1, 5) or (2, 5, 1). IT total 19 leaves others IT = 1, so others are (1, 1, 2) or (1, 2, 1).") +
        table(["City", "IT", "HR", "Fin"], [["Delhi", "7", "1", "2"], ["Mumbai", "8", "3", "1"], ["Bangalore", "1", "2", "3"], ["Hyderabad", "2", "1 / 5", "5 / 1"], ["Others", "1", "1 / 2", "2 / 1"]]))) +
 final("40 applicants; only Hyderabad and others have two possibilities."),
 p("The column-distinct rule kills Mumbai’s 7 and 9 options; everything else follows."),
 p("<b>Distinct-value grids:</b> check rows and columns together; one shared value is enough to rule a case out."))
P.dq(16, D[16]["q"], [], "TITA", "40", "Medium", "Multiple of 20 with Delhi ≥ 8.",
 steps(("Total", p("20 would give Delhi 5 applicants but 8 shortlisted; 40 works."))) + final("40"))
P.dq(17, D[17]["q"], [], "TITA", "13", "Hard", "Take the larger HR in each open row.",
 steps(("Sum", p("1 + 3 + 2 + 5 + 2 = 13."))) + final("13"))
P.dq(18, D[18]["q"], D[18]["opts"], "MCQ", "2", "Medium", "Delhi IT + Mumbai IT over 40.",
 steps(("Compute", p("(7 + 8) ÷ 40 = 37.5%."))) + final("Option 2"),
 [("1", "16 ÷ 40."), ("3", "12 ÷ 40."), ("4", "10 ÷ 40.")])
P.dq(19, D[19]["q"], D[19]["opts"], "MCQ", "4", "Hard", "Test the ‘every city’ claim on Bangalore.",
 steps(("Check", p("Bangalore’s shortlist is all HR, so its IT and Finance shortlists are both 0: IT can’t beat Finance in every city."))) + final("Option 4"),
 [("1", "Delhi alone has 8 shortlisted but only 3 HR + Finance applicants, so at least 5 are IT."), ("2", "Possible when Hyderabad has 5 Finance applicants."), ("3", "Possible.")])
P.dq(20, D[20]["q"].replace("\n", " "), [], "TITA", "7", "Hard", "Make Finance as big as possible, then pile the rest into HR.",
 steps(("Finance", p("At most 2 + 1 + 0 + 4 + 2 = 9 shortlisted in Finance (Hyderabad needs its 5-Finance case).")),
       ("HR", p("Hyderabad and others then fill their shortlists with Finance, so HR is at most Delhi 1 + Mumbai 3 + Bangalore 2 = 6.")),
       ("IT", p("22 − 9 − 6 = 7."))) + final("7"))
