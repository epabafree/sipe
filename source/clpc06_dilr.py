# -*- coding: utf-8 -*-
# Cope Launcher PC 6 (2023): DILR (16 of 20; the grid set, Q1–4, left out).
import re
from fmt import steps, final, trap, why, table, p
from clpc06 import P

DIR = "Answer the questions on the basis of the information given below."
D = P.Q["DILR"]
def T(n): return re.sub(r"\s(I{1,3})\. ", r"<br>\1. ", D[n]["q"].replace("\n", " "))

P.dilr_set(2, "Set 2 — Unit test scores of five friends", DIR,
 p("Angad, Bimla, Chinnoy, Dhwani and Erling took four unit tests, UT-1 to UT-4.") +
 "<ol type=\"i\"><li>Every score was 30, 60 or 90; the top score overall was 90.</li><li>Bimla’s top two scores average the same as Erling’s.</li>"
 "<li>Bimla’s single lowest score came in UT-2 and her single highest in UT-4.</li>"
 "<li>The five’s total exceeded 350 only in UT-4; apart from that, only UT-1 and UT-2 totalled 300 or more.</li>"
 "<li>Chinnoy never scored 30 and had his highest score in UT-4.</li>"
 "<li>In UT-3 exactly three scored 60; the other two were the friends with the highest and lowest aggregates.</li>"
 "<li>Chinnoy’s aggregate beat Bimla’s; Dhwani’s equalled Bimla’s; Erling had the lowest aggregate.</li></ol>",
 "DILR::LR::Puzzles",
 steps(("Bimla", p("30 in UT-2, 90 in UT-4, 60 in the others: 240. Dhwani also 240.")),
       ("Erling", p("His top two must average 75 (90 and 60), yet his total is lowest, so he has 30s elsewhere.")),
       ("Totals", p("UT-4 above 350, UT-1 and UT-2 in 300–350, UT-3 below 300 (three 60s and two others). Checking every assignment leaves 15 cases; in all of them Angad has the highest aggregate."))) +
 final("Angad always has the top aggregate; several score patterns remain open."),
 p("Bimla is fixed by (iii); the UT-3 clue ties the extremes to Angad and Erling."),
 p("<b>Score grids:</b> fix the most constrained person, then use column totals."))
P.dq(5, T(5), [], "TITA", "270", "Hard", "UT-3 is always lowest; then UT-1 or UT-2.",
 steps(("Lowest pair", p("Over all 15 cases, the two lowest test totals add up to at least 540: average 270."))) + final("270"))
P.dq(6, T(6).replace("Dhawni", "Dhwani"), [], "TITA", "2", "Hard", "Minimise the 30s.",
 steps(("Least 30s", p("The fewest possible is 4 in all; in every such case Dhwani and Erling have 2 between them."))) + final("2"))
P.dq(7, T(7), D[7]["opts"], "MCQ", "1", "Medium", "Who is the high outlier in UT-3?", steps(("Read", p("Angad in every case."))) + final("Option 1"), [("2", "Never top."), ("3", "Only Angad."), ("4", "Dhwani is 240.")])
P.dq(8, T(8), D[8]["opts"], "MCQ", "4", "Medium", "UT-4 can’t reach 450.",
 steps(("Check", p("In every case with Erling’s best in UT-4 and Dhwani’s worst in UT-1, UT-4 totals 420, so 450 is impossible."))) + final("Option 4"),
 [("1", "Case doesn’t exist."), ("2", "Case doesn’t exist."), ("3", "Case doesn’t exist.")])

P.dilr_set(3, "Set 3 — Six people on five projects", DIR,
 p("Projects 1–5 start in that order within 20 days. Project 1 runs days 1–7; Project 5 days 14–20; every project runs on consecutive days. Team: A–F.") +
 "<ol type=\"i\"><li>Everyone works on 2 or 3 projects. Project 3 has 4 members, the others 3. D and F are on Project 1; A and B on Project 5.</li>"
 "<li>One member works only on the first two projects; another works on just two projects that start as far apart as possible.</li>"
 "<li>No project runs on day 9. All but one project last more than 5 days.</li>"
 "<li>Project 2 starts on day 3; Project 3 ends on day 12. Exactly one project starts on the day the previous one ends.</li>"
 "<li>Everyone except B and F works on at least two successive projects. B works on 3 projects, no two successive. Exactly 3 people work on 3 successive projects.</li></ol>",
 "DILR::LR::Scheduling",
 steps(("Days", p("Project 2 runs 3–8 (it must end before day 9 and last over 5 days). Project 3 starts after day 9 and ends on 12: the one short project. Project 4 must start on day 12, when 3 ends.")),
       ("People", p("B: 1, 3, 5. The max-span person works on 1 and 5 only: F. The first-two-only person: D. Then C and E on 2, 3, 4, and A on 3, 4, 5.") +
        table(["", "P1", "P2", "P3", "P4", "P5"], [["A", "", "", "✓", "✓", "✓"], ["B", "✓", "", "✓", "", "✓"], ["C", "", "✓", "✓", "✓", ""], ["D", "✓", "✓", "", "", ""], ["E", "", "✓", "✓", "✓", ""], ["F", "✓", "", "", "", "✓"]]))) +
 final("Unique assignment above."),
 p("B and F are pinned by their ‘no successive’ conditions; D and F by the two special members."),
 p("<b>Scheduling sets:</b> place the time windows, then the people with the fewest options."))
P.dq(9, T(9), D[9]["opts"], "MCQ", "2", "Medium", "Projects 1 and 2 only.", steps(("Read", p("D."))) + final("Option 2"), [("1", "2, 3, 4."), ("3", "1 and 5."), ("4", "Only D.")])
P.dq(10, T(10), D[10]["opts"], "MCQ", "3", "Easy", "Same rows.", steps(("Read", p("C and E: 2, 3, 4."))) + final("Option 3"), [("1", "Different."), ("2", "Different."), ("4", "Different.")])
P.dq(11, T(11), [], "TITA", "2", "Easy", "Count rows with two ticks.", steps(("Read", p("D and F."))) + final("2"))
P.dq(12, T(12), D[12]["opts"], "MCQ", "2", "Hard", "Count distinct days worked; overlaps count once.",
 steps(("Windows", p("P1 1–7, P2 3–8, P3 10–12, P4 12–19, P5 14–20.")),
       ("Days", p("A: 10–20 = 11 days. B: 1–7, 10–12, 14–20 = 17. E: 3–8 and 10–19 = 16. F: 14."))) + final("Option 2"),
 [("1", "Overlaps counted once: 11."), ("3", "16."), ("4", "14.")])

P.dilr_set(4, "Set 4 — Three friends’ donations", DIR,
 p("In December 2019, Akash, Boman and Chitra each had distinct whole-rupee savings. From January to March 2020 each donated a share of what remained: 10%, 20% and 50% in some order, a different share each month, and no two friends using the same share in a month. Every amount is a whole number.") +
 "<ol type=\"i\"><li>Akash’s March donation was 1/10 of what Chitra had left after March.</li><li>Boman’s March donation equalled what he had left after it.</li>"
 "<li>Chitra began with 50%.</li><li>Akash ended with Rs. 2,592.</li><li>Boman’s February donation was Rs. 90 less than 10 times the days in that month.</li></ol>",
 "DILR::DI::Caselets",
 steps(("Shares", p("Boman’s March is 50%. Chitra’s January is 50%, so Akash’s and Boman’s January are 10/20, and the Latin-square rule fixes: Akash 10, 50, 20; Boman 20, 10, 50; Chitra 50, 20, 10.")),
       ("Amounts", p("Akash: 2,592 ÷ (0.9 × 0.5 × 0.8) = 7,200. February 2020 had 29 days: Boman’s February gift 200 = 10% of his 2,000 left, so he started with 2,500. Akash’s March gift 648 makes Chitra’s final 6,480, so she started with 18,000.") +
        table(["", "Jan", "Feb", "Mar"], [["Akash", "720", "3,240", "648"], ["Boman", "500", "200", "900"], ["Chitra", "9,000", "1,800", "720"]]))) +
 final("Savings 7,200, 2,500 and 18,000."),
 p("Remember 2020 was a leap year."),
 p("<b>Successive-percentage sets:</b> multiply the keep-fractions; one final amount gives the start."))
P.dq(13, T(13), D[13]["opts"], "MCQ", "1", "Medium", "As a share of his savings.", steps(("Ratio", p("200 ÷ 2,500 = 8%."))) + final("Option 1"), [("2", "Slip."), ("3", "10% of the remainder, not savings."), ("4", "Slip.")])
P.dq(14, T(14), D[14]["opts"], "MCQ", "3", "Medium", "Add Chitra’s row.", steps(("Sum", p("9,000 + 1,800 + 720 = 11,520."))) + final("Option 3"), [("1", "Slip."), ("2", "Slip."), ("4", "Slip.")])
P.dq(15, T(15), [], "TITA", "5580", "Medium", "Akash after January: 6,480.", steps(("Difference", p("6,480 − 900 = 5,580."))) + final("5580"))
P.dq(16, T(16), D[16]["opts"], "MCQ", "2", "Easy", "Monthly totals.", steps(("Totals", p("10,220, 5,240, 2,268: January > February > March."))) + final("Option 2"), [("1", "Feb beats Mar."), ("3", "Jan is top."), ("4", "Determined.")])

P.dilr_set(5, "Set 5 — Seven weightlifters", DIR,
 p("A–G each take a different weekday off (Monday to Sunday), have different heights (165, 169, 170, 172, 174, 176, 179 cm) and weights (60, 64, 65, 68, 70, 72, 75 kg).") +
 "<ol type=\"i\"><li>The Monday and Friday weightlifters differ by 1 kg.</li><li>A is 169 cm and off on Thursday. F is 179 cm.</li>"
 "<li>C weighs 68 kg and is off after Thursday; exactly two people are off between C and D.</li>"
 "<li>G is 174 cm and 2 kg lighter than D, who is off the day after B.</li>"
 "<li>E is off the day before the 170 cm person, who is the lightest. The 165 cm person is off on Monday.</li></ol>",
 "DILR::LR::Puzzles",
 steps(("Days", p("C is Fri–Sun with D three days away. D right after B forces: Mon E, Tue B, Wed D, Thu A, Fri F, Sat C, Sun G.")),
       ("Heights, weights", p("B is 170 cm and 60 kg; E is 165 cm. Monday (E) and Friday (F) differ by 1: 64 and 65. G = D − 2: 70 and 72. A 75. C and D share 172 and 176.") +
        table(["", "Day", "cm", "kg"], [["E", "Mon", "165", "64/65"], ["B", "Tue", "170", "60"], ["D", "Wed", "172/176", "72"], ["A", "Thu", "169", "75"], ["F", "Fri", "179", "65/64"], ["C", "Sat", "176/172", "68"], ["G", "Sun", "174", "70"]]))) +
 final("Days fixed; only E/F weights and C/D heights swap."),
 p("C and D’s three-day gap with D right after B leaves one layout."),
 p("<b>Multi-attribute puzzles:</b> settle the order first, then attributes tied to positions."))
P.dq(17, T(17), D[17]["opts"], "MCQ", "4", "Medium", "F 64 or 65; 172 cm is C (68) or D (72).", steps(("Max", p("72 − 64 = 8."))) + final("Option 4"), [("1", "Not max."), ("2", "Not max."), ("3", "Not max.")])
P.dq(18, T(18), D[18]["opts"], "MCQ", "1", "Easy", "Read Friday.", steps(("Read", p("F."))) + final("Option 1"), [("2", "Monday."), ("3", "Sunday."), ("4", "Saturday.")])
P.dq(19, T(19), [], "TITA", "3", "Medium", "D is 72 kg; make D 172 cm.", steps(("Count", p("Taller than 172 and lighter than 72: G (174, 70), F (179), C (176, 68): 3."))) + final("3"))
P.dq(20, T(20), D[20]["opts"], "MCQ", "3", "Easy", "E is off on Monday; G weighs 70.", steps(("Check", p("Both false."))) + final("Option 3"), [("1", "I is false."), ("2", "II is false."), ("4", "Both false.")])
