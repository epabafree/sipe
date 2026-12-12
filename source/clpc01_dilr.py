# -*- coding: utf-8 -*-
# Cope Launcher PC 1 (2023): DILR (20 of 20).
from fmt import steps, final, trap, why, table, p
from clpc01 import P

DIR = "Answer the questions on the basis of the information given below."
D = P.Q["DILR"]

# ---------------- Set 1: DILR sets over five weeks (Q1–5) ----------------
WK = ["", "W1", "W2", "W3", "W4", "W5"]
P.dilr_set(1, "Set 1 — Sets written by a five-person team", DIR,
 p("The content team of Educate Limited has five people: Aabha, Bagira, Chetan, Daivya and Edhas. Over five weeks they create DILR sets; in each week every member creates 1, 2 or 3 sets.") +
 "<ol type=\"i\"><li>Over the five weeks Aabha, Bagira, Chetan, Daivya and Edhas created 13, 12, 7, 6 and 14 sets respectively.</li>"
 "<li>Nobody created more than two sets in Week 1.</li><li>Edhas was the only person who created 3 sets in Week 2.</li>"
 "<li>In every week Edhas created more sets than Daivya.</li><li>The team’s weekly total increased every week.</li>"
 "<li>The team created exactly two more sets in Week 3 than in Week 2.</li></ol>",
 "DILR::LR::Puzzles",
 steps(("Rows from the totals", p("With 1–3 a week: 14 = 2,3,3,3,3 (Edhas; Week 1 ≤ 2, so 2 then four 3s). 6 = 1,1,1,1,2 (Daivya). Edhas beats Daivya every week, so Daivya is 1 whenever Edhas is 2: Daivya’s Week 1 is 1.")),
       ("Week 2", p("Only Edhas has 3, so Aabha (13 needs at most one week below 3) has Week 1 = 2 and Week 2 = 2, then 3,3,3. Bagira (12) has a 3 nowhere in Weeks 1–2: 1,2,3,3,3.")),
       ("Weekly totals", p("Total 52 over five rising weeks with W3 = W2 + 2. Weeks 3–5 already hold 3+3+3+3 = 12 from Aabha, Bagira, Edhas, so the sums are 7, 9, 11, 12, 13.")),
       ("Chetan and Daivya", p("They share the rest of Weeks 4 and 5 (2,2 or 1,3 for Chetan; 1,2 or 2,1 for Daivya):") +
        table(WK, [["A", "2", "2", "3", "3", "3"], ["B", "1", "2", "3", "3", "3"],
                   ["C", "1", "1", "1", "2/1", "2/3"], ["D", "1", "1", "1", "1/2", "2/1"],
                   ["E", "2", "3", "3", "3", "3"], ["All", "7", "9", "11", "12", "13"]]) +
        p("A–E are Aabha to Edhas; a/b gives case 1 / case 2."))) +
 final("Weekly totals 7, 9, 11, 12, 13; only Chetan and Daivya in Weeks 4–5 are open."),
 p("Start with the person whose total leaves the fewest splits (Edhas, then Daivya); the ‘only Edhas has 3’ rule then fixes Week 2 for the rest."),
 p("<b>Sum-split puzzles:</b> list the ways each total can be split under the per-week limits before placing anything."))
P.dq(1, D[1]["q"], [], "TITA", "11", "Medium", "W3 = W2 + 2.",
 steps(("Read", p("7, 9, 11, 12, 13: Week 3 is 11."))) + final("11"))
P.dq(2, D[2]["q"], D[2]["opts"], "MCQ", "3", "Medium", "Compare the two rows.",
 steps(("Compare", p("Aabha 2,2,3,3,3; Bagira 1,2,3,3,3: equal in Weeks 2–5."))) + final("Option 3"),
 [("1", "Miscount."), ("2", "Week 1 differs."), ("4", "Miscount.")])
P.dq(3, D[3]["q"], D[3]["opts"], "MCQ", "4", "Medium", "Which cell is fixed in both cases?",
 steps(("Check", p("Bagira’s Week 1 is 1 in both cases."))) + final("Option 4"),
 [("1", "Bagira made 3 in Week 4."), ("2", "Chetan may make 3 in Week 5."), ("3", "Daivya may make 1 in Week 4.")])
P.dq(4, D[4]["q"], D[4]["opts"], "MCQ", "2", "Medium", "Chetan’s Weeks 4–5: 2,2 or 1,3.",
 steps(("Check", p("Week 5 is 2 or 3, always more than 1; Week 4 can be 1."))) + final("Option 2"),
 [("1", "Week 4 can be 1."), ("3", "Week 3 is 1."), ("4", "Week 4 can be 1.")])
P.dq(5, D[5]["q"].replace("\n\nI.", "<br>I.").replace("\n\nII.", "<br>II.").replace("\n", " "), D[5]["opts"], "MCQ", "2", "Medium", "Test each statement on the table.",
 steps(("I", p("The largest gap is 13 − 7 = 6, not 7: false.")),
       ("II", p("Aabha and Edhas both made 2 in Week 1, so ‘did not create the same’ is false."))) + final("Option 2"),
 [("1", "I is false too."), ("3", "II is false too."), ("4", "Both are false.")])

# ---------------- Set 2: Test dates and cycling (Q6–10) ----------------
P.dilr_set(2, "Set 2 — Tests, dates and cycling speeds", DIR,
 p("Arvind takes a six-month Machine Learning course from 1 January to 30 June of a non-leap year. One topic is covered each month, January to June, and after each topic there is a test on one of the last 7 days of that month. A final test follows after the six months. All seven tests fall on different days of the week. He cycles to each test centre; his normal speed is 18 km/h.") +
 table(["Test", "Date", "Day"], [["Test 1", "28 January", "Saturday"], ["Test 2", "–", "Friday"], ["Test 3", "29 March", "–"], ["Test 4", "–", "Monday"],
                                ["Test 5", "–", "Tuesday"], ["Test 6", "–", "–"], ["Final", "16 July", "–"]]) +
 "<ol type=\"i\"><li>For Test 1 he rides 2 m/s faster than normal and takes 5 minutes.</li><li>For Test 2 he rides at 80% of normal speed and takes 8 minutes.</li>"
 "<li>For Test 3 he rides at normal speed and takes 6 minutes.</li><li>Test 4’s centre is 50% farther than Test 3’s; he takes 15 minutes.</li>"
 "<li>Test 5’s centre is one-third farther than Test 4’s; he takes 10 minutes.</li>"
 "<li>For Test 6 he rides at 70% of normal speed for 20 minutes. For the final test he rides at normal speed for 10 minutes.</li></ol>",
 "DILR::DI::Caselets",
 steps(("Calendar", p("28 Jan is Saturday, so 1 Feb is Wednesday and 24 Feb is Friday (the only Friday in 22–28 Feb). March starts like February: 29 March is Wednesday. 1 April is Saturday, so the last Monday is 24 April. 30 April is Sunday, 1 May Monday, so 30 May is Tuesday. 1 June is Thursday, 1 July Saturday, 16 July Sunday.")),
       ("Test 6’s day", p("Saturday, Friday, Wednesday, Monday, Tuesday and Sunday are used, so Test 6 is a Thursday: 29 June.")),
       ("Distances", p("18 km/h = 5 m/s.") +
        table(["Test", "Date", "m/s", "min", "km"], [["1", "Sat 28 Jan", "7", "5", "2.1"], ["2", "Fri 24 Feb", "4", "8", "1.92"],
              ["3", "Wed 29 Mar", "5", "6", "1.8"], ["4", "Mon 24 Apr", "3", "15", "2.7"], ["5", "Tue 30 May", "6", "10", "3.6"],
              ["6", "Thu 29 Jun", "3.5", "20", "4.2"], ["Final", "Sun 16 Jul", "5", "10", "3.0"]]))) +
 final("Full table above."),
 p("Count forward from one known date in steps of 7; 28-day February keeps March’s weekdays the same as February’s."),
 p("<b>Calendar sets:</b> list the first day of every month once; every date question is then a lookup."))
P.dq(6, D[6]["q"], D[6]["opts"], "MCQ", "1", "Easy", "Last Monday of April.",
 steps(("Read", p("24 April."))) + final("Option 1"),
 [("2", "A Saturday."), ("3", "A Wednesday."), ("4", "A Friday.")])
P.dq(7, D[7]["q"], D[7]["opts"], "MCQ", "2", "Medium", "Which weekday is unused?",
 steps(("Read", p("Thursday."))) + final("Option 2"),
 [("1", "Test 3’s day."), ("3", "The final test’s day."), ("4", "Only Thursday works.")])
P.dq(8, D[8]["q"], D[8]["opts"], "MCQ", "3", "Medium", "Check each pair against the table.",
 steps(("Check", p("Test 5 at 6 m/s is right. Test 1 is 2.1 km; Thursday’s test is 4.2 km; Test 2 is on 24 February."))) + final("Option 3"),
 [("1", "2.1 km, not 2 km."), ("2", "4.2 km, not 4."), ("4", "24 February.")])
P.dq(9, D[9]["q"], [], "TITA", "4", "Easy", "Under 3 km strictly.",
 steps(("Count", p("2.1, 1.92, 1.8 and 2.7 km: 4. The final test is exactly 3 km."))) + final("4"))
P.dq(10, D[10]["q"], D[10]["opts"], "MCQ", "3", "Medium", "Max distance 4.2 km; min 1.8 km.",
 steps(("Check", p("4.2 km took 20 minutes, the longest time. It was at 3.5 m/s, not the fastest; 1.8 km was at 5 m/s in 6 minutes, neither the slowest nor the quickest."))) + final("Option 3"),
 [("1", "Fastest is 7 m/s."), ("2", "Slowest is 3 m/s."), ("4", "Quickest is 5 minutes.")])

# ---------------- Set 3: Bus fares and revenue (Q11–15) ----------------
P.dilr_set(3, "Set 3 — Six buses, seats and fares", DIR,
 p("An agency runs six buses, A1 to A6, from Delhi to Kashi Vishwanath at different times. Their capacities are 35, 40, 50, 55, 60 and 70 seats in some order, and every bus runs full. Revenue per trip = seats × fare per head.") +
 "<ol type=\"i\"><li>The fares are Rs. 350, 400, 550, 600, 700 and 800, one per bus.</li><li>A2 earns less than A3, and A1 earns more than A5.</li>"
 "<li>A2’s and A5’s fares differ by Rs. 200, and A5’s fare is half of A3’s.</li><li>All six revenues are different and above Rs. 21,000.</li>"
 "<li>A4’s revenue is not the lowest.</li><li>One bus earns Rs. 24,500, and it is not A4.</li><li>Exactly one bus earns more than Rs. 40,000.</li>"
 "<li>A6’s revenue is either the highest or the lowest.</li></ol>",
 "DILR::LR::Puzzles",
 steps(("Fares", p("Half-fare pairs: A5 = 350, A3 = 700 or A5 = 400, A3 = 800. A2 is A5 ± 200: 550 (with 350) or 600 (with 400).")),
       ("Revenues", p("24,500 can only be 35 × 700 or 70 × 350. Trying both fare pairs against the ordering clues, the single revenue above 40,000 and A6 at an extreme leaves two arrangements:") +
        p("<b>Case 1</b>") + table(["Bus", "Seats", "Fare", "Revenue"], [["A1", "35", "800", "28,000"], ["A2", "50", "550", "27,500"], ["A3", "60", "700", "42,000"],
              ["A4", "40", "600", "24,000"], ["A5", "70", "350", "24,500"], ["A6", "55", "400", "22,000"]]) +
        p("<b>Case 2</b>") + table(["Bus", "Seats", "Fare", "Revenue"], [["A1", "70", "350", "24,500"], ["A2", "40", "600", "24,000"], ["A3", "35", "800", "28,000"],
              ["A4", "50", "550", "27,500"], ["A5", "55", "400", "22,000"], ["A6", "60", "700", "42,000"]]))) +
 final("Two cases; the six revenues are the same set each time."),
 p("The 24,500 and ‘one above 40,000’ clues pin the products quickly; then use the fare pairs."),
 p("<b>Product puzzles:</b> list which seat × fare products can give the named revenues before assigning buses."))
P.dq(11, D[11]["q"], [], "TITA", "50", "Hard", "Find the 550 fare in both cases.",
 steps(("Read", p("50 × 550 in both cases."))) + final("50"))
P.dq(12, D[12]["q"], D[12]["opts"], "MCQ", "4", "Hard", "A1 in each case.",
 steps(("Read", p("28,000 in case 1, 24,500 in case 2."))) + final("Option 4"),
 [("1", "Only one case."), ("2", "Only one case."), ("3", "That is A2 or A4.")])
P.dq(13, D[13]["q"], D[13]["opts"], "MCQ", "1", "Hard", "Second lowest is 24,000.",
 steps(("Read", p("24,000 is A4 (case 1) or A2 (case 2); only A4 is offered."))) + final("Option 1"),
 [("2", "28,000 or 42,000."), ("3", "24,500 or 22,000: not second lowest in either."), ("4", "28,000 or 24,500: third lowest at best.")])
P.dq(14, D[14]["q"], [], "TITA", "168000", "Medium", "Add the six revenues.",
 steps(("Sum", p("22,000 + 24,000 + 24,500 + 27,500 + 28,000 + 42,000 = 1,68,000."))) + final("168000"))
P.dq(15, D[15]["q"], D[15]["opts"], "MCQ", "3", "Hard", "‘Definitely false’ = false in both cases.",
 steps(("Check", p("A4 seats 40 or 50, never more than 50: always false."))) + final("Option 3"),
 [("1", "A6 has 55 seats in case 1 but 60 in case 2."), ("2", "True in case 1."), ("4", "A1 beats at least two buses in both cases.")])

# ---------------- Set 4: Cruise boarding (Q16–20) ----------------
P.dilr_set(4, "Set 4 — Boarding and leaving a river cruise", DIR,
 p("The Ganga Vilas cruise runs from Varanasi to Dibrugarh with four halts: Patna, Vikramshila, Dhaka and Sunderbans. In each of the four weeks I–IV of February 2023, people boarded at three halts and left at exactly one. At any halt, no more than 5 people boarded or left.") +
 "<ol type=\"i\"><li>The net number boarding (boarded − left) in the four weeks forms an AP with sum 18.</li>"
 "<li>People left at Vikramshila, Patna, Dhaka and Sunderbans in Weeks I, II, III and IV respectively. The number leaving was never 1 or 5, and it equals the number boarding at the same halt in exactly one of the other three weeks.</li>"
 "<li>Only in Week II did two halts have the same number boarding, and that number was more than 1.</li>"
 "<li>In Weeks I, II and IV, 1, 5 and 3 people boarded at Sunderbans, Vikramshila and Patna respectively.</li></ol>",
 "DILR::LR::Puzzles",
 steps(("AP", p("Each week’s net is three boardings minus one leaving. Trying the APs that sum to 18 against the fixed cells and the ‘never 1 or 5’ rule leaves only 6, 5, 4, 3.")),
       ("Weeks", p("(number boarding; − marks the number leaving)") +
        table(["Wk", "Pat", "Vik", "Dha", "Sun", "Net"], [["I", "3/4", "−2", "4/3", "1", "6"], ["II", "−4", "5", "2", "2", "5"],
              ["III", "4/2", "1", "−4/−2", "3", "4"], ["IV", "3", "2", "1", "−3", "3"]]) +
        p("Pat, Vik, Dha, Sun are the four halts; a/b gives case 1 / case 2. Each number leaving matches boarding at that halt in exactly one other week: Vikramshila 2 (Week IV), Patna 4 (Week III or I), Dhaka 4 or 2 (Week I or II), Sunderbans 3 (Week III)."))) +
 final("Two cases; they differ only in Patna and Dhaka in Weeks I and III."),
 p("Week II’s pair and the fixed cells in Weeks I, II and IV do most of the work; the AP fixes each week’s total."),
 p("<b>Flow tables:</b> write boarding as + and leaving as −, so each week’s net is a row sum."))
P.dq(16, D[16]["q"], D[16]["opts"], "MCQ", "1", "Hard", "Week I at Vikramshila.",
 steps(("Read", p("2 in both cases."))) + final("Option 1"),
 [("2", "Not possible."), ("3", "Not possible."), ("4", "Only 2 works.")])
P.dq(17, D[17]["q"], [], "TITA", "3", "Hard", "Find every +1.",
 steps(("Read", p("+1 appears at Sunderbans (I), Vikramshila (III) and Dhaka (IV): 3 halts."))) + final("3"))
P.dq(18, D[18]["q"], [], "TITA", "3", "Medium", "Sunderbans over four weeks.",
 steps(("Sum", p("1 + 2 + 3 − 3 = 3."))) + final("3"))
P.dq(19, D[19]["q"], D[19]["opts"], "MCQ", "4", "Hard", "Compare the leaving numbers in both cases.",
 steps(("Check", p("Case 1: Patna 4 and Dhaka 4. Case 2: Patna 4 alone. The answer changes."))) + final("Option 4"),
 [("1", "Only in case 2."), ("2", "Only in case 1."), ("3", "Vikramshila is 2.")])
P.dq(20, D[20]["q"].replace("\n", " "), D[20]["opts"], "MCQ", "4", "Hard", "Which week has four different numbers in a run?",
 steps(("Check", p("Week I: 1, 2, 3, 4 (in either case). Week II repeats 2; Week IV repeats 3; Week III repeats in both cases."))) + final("Option 4"),
 [("1", "3 appears twice."), ("2", "A repeat in both cases."), ("3", "2 appears twice.")])
