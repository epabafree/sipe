# -*- coding: utf-8 -*-
# Cope Launcher PC 13 (2023): DILR (19 of 20; Q10 left out).
import re
from fmt import steps, final, trap, why, table, p
from clpc13 import P

DIR = "Answer the questions on the basis of the information given below."
D = P.Q["DILR"]
def T(n): return re.sub(r"\s(I{1,3}V?|IV)\. ", r"<br>\1. ", re.sub(r"\s*\n\s*", " ", D[n]["q"]))
def O(n): return [o.replace("\n", " ") for o in D[n]["opts"]]

P.dilr_set(1, "Set 1 — Admissions by test and experience", DIR,
 p("A college admitted 1,500 students: 40% girls, 60% on CAT scores, and 40% of the boys on non-CAT scores. Work experience is grouped as under 3 years, exactly 3, or over 3; every group (boys/girls × CAT/non-CAT × experience) has at least one student.") +
 "<ol type=\"i\"><li>20% of the girls have over 3 years; more girls came through CAT than non-CAT.</li>"
 "<li>Among CAT boys, under-3 : over-3 = 3 : 4.</li>"
 "<li>Among non-CAT boys, under-3 is twice exactly-3, and exactly-3 is as large as possible.</li>"
 "<li>Girls under 3 years equal boys under 3 years, separately for CAT and non-CAT.</li>"
 "<li>CAT boys with exactly 3 years equal all girls with exactly 3 years.</li></ol>",
 "DILR::DI::Caselets",
 steps(("Totals", p("Boys 900: CAT 540, non-CAT 360. Girls 600: CAT 900 − 540 = 360, non-CAT 240. Girls over 3 years: 120.")),
       ("Non-CAT boys", p("Under-3 = 2e, exactly-3 = e. Girls non-CAT under-3 is also 2e, inside 240 with at least one in each other group.")),
       ("Push e up", p("Girls’ non-CAT leaves 240 − 2e for exactly-3 and over-3, so 2e ≤ 238. Substituting everything into (v) gives 4k = 60 + 2e, so e must be even: the largest is e = 118, with k = 74. Non-CAT boys: 236 / 118 / 6.")),
       ("CAT boys", p("3k / 540 − 7k / 4k with k = 74: 222 / 22 / 296. Girls CAT under-3 = 222; girls with exactly 3 years total 22.")),
       ("Girls", p("Non-CAT 236 / g₃ / g₄ and CAT 222 / 22 − g₃ / 120 − g₄, with g₃ + g₄ = 4: (g₃, g₄) = (1, 3), (2, 2) or (3, 1)."))) +
 final("Only the girls’ exactly-3 / over-3 split stays open."),
 p("‘Maximum possible’ is the maximum consistent with every other rule, not 360/3 alone."),
 p("<b>Caselets with a max condition:</b> try the largest value and step down until all rules hold."))
P.dq(1, T(1), [], "TITA", "222", "Medium", "Equals CAT boys under 3.", steps(("Read", p("3 × 74 = 222."))) + final("222"))
P.dq(2, T(2), [], "TITA", "6", "Medium", "360 − 3 × 118.", steps(("Read", p("6."))) + final("6"))
P.dq(3, T(3), O(3), "MCQ", "4", "Medium", "120 − g₄ with g₄ = 1, 2, 3.", steps(("Values", p("119, 118 or 117: never 116."))) + final("Option 4"), [("1", "Possible."), ("2", "Possible."), ("3", "Possible.")])
P.dq(4, T(4), O(4), "MCQ", "2", "Medium", "(22 − g₃) : g₃.", steps(("Ratios", p("21 : 1, 10 : 1 (g₃ = 2), 19 : 3."))) + final("Option 2"), [("1", "Not a case."), ("3", "Not a case."), ("4", "Not a case.")])
P.dq(5, T(5), O(5), "MCQ", "3", "Medium", "Check each.", steps(("1", p("Non-CAT under 3: 472 of 600 = 78.7%: false.")), ("2", p("22, not 24: false.")), ("3", p("236 − 222 = 14: true."))) + final("Option 3"),
 [("1", "78.7%."), ("2", "It is 22."), ("4", "Only 3 holds.")])

P.dilr_set(2, "Set 2 — Six friends and six rides", DIR,
 p("Abha, Hema, Jaya, Kiara, Pari and Veda (grades 5 to 10) each spend exactly six one-ride tokens on six rides; no one rides the same ride more than three times. Each ride’s token total is different and below 10.") +
 "<ol type=\"i\"><li>Abha (grade 5) spent two tokens on Tilt-a-twirl and none on Bumper cars or Insanity. The grade-7 girl rode everything except Bumper cars.</li>"
 "<li>Abha, Pari and Veda each spent one token on the Carousel. Jaya rode only Bumper cars and Insanity.</li>"
 "<li>Pari rode all six; Veda all but Bumper cars. The grade-8 girl rode the fewest possible rides.</li>"
 "<li>Hema (not grade 9) spent the same on every ride she took, none on Insanity. Kiara spent a different number on each ride she took.</li>"
 "<li>Scrambler had the most riders; Insanity the most tokens. No ride had all six riders.</li>"
 "<li>Rotor got more tokens than Tilt-a-twirl.</li><li>Scrambler, Bumper cars and Insanity average eight tokens.</li>"
 "<li>The grade-6 girl rode only Scrambler, Bumper cars and Insanity, with 2 fewer tokens on Scrambler than on Insanity.</li></ol>",
 "DILR::LR::Puzzles",
 steps(("Fixed people", p("Jaya: 3 + 3 on Bumper and Insanity. Grade 6 is Kiara (only she can take exactly those three with distinct counts): Scrambler 1, Bumper 2, Insanity 3. Veda is grade 7; Jaya, with two rides, is grade 8.")),
       ("Search", p("Filling Abha, Hema, Pari and Veda under the totals rules leaves one table (tokens):") +
        table(["", "Ca", "Ro", "Sc", "Ti", "Bu", "In"], [["Abha", "1", "1", "2", "2", "0", "0"], ["Hema", "0", "2", "2", "0", "2", "0"], ["Jaya", "0", "0", "0", "0", "3", "3"], ["Kiara", "0", "0", "1", "0", "2", "3"], ["Pari", "1", "1", "1", "1", "1", "1"], ["Veda", "1", "1", "1", "1", "0", "2"], ["Total", "3", "5", "7", "4", "8", "9"]]) + p("Ca Carousel, Ro Rotor, Sc Scrambler, Ti Tilt-a-twirl, Bu Bumper cars, In Insanity.")),
       ("Grades", p("Hema isn’t 9, so Hema 10 and Pari 9."))) +
 final("A unique token table."),
 p("Riders and tokens are different counts: Scrambler leads one, Insanity the other."),
 p("<b>Allocation grids:</b> fix the people with forced patterns first."))
P.dq(6, T(6), [], "TITA", "3", "Easy", "Kiara’s pattern.", steps(("Read", p("3."))) + final("3"))
P.dq(7, T(7), [], "TITA", "3", "Easy", "Totals 8 and 5.", steps(("Difference", p("3."))) + final("3"))
P.dq(8, T(8), O(8), "MCQ", "2", "Easy", "Hema isn’t 9.", steps(("Read", p("Pari is grade 9."))) + final("Option 2"), [("1", "Hema."), ("3", "Jaya."), ("4", "Veda.")])
P.dq(9, T(9), O(9), "MCQ", "4", "Easy", "5 + 7 + 4.", steps(("Sum", p("16."))) + final("Option 4"), [("1", "Slip."), ("2", "Slip."), ("3", "Slip.")])

P.dilr_set(3, "Set 3 — Six state budgets", DIR,
 p("Six states split their budgets among six sectors. Each sector allocation is one of 25, 30, 35, 40, 45 or 50 (Rs. ’000 crore). Known shares of each state’s budget:") +
 '<ul><li>A: Da 17.5, El 20, He 15, In 20, Ro 15 (Ag missing)</li><li>B: Ag 20, El 12.5, He 20, In 12.5, Ro 12.5 (Da missing)</li><li>C: Ag 15, Da 12.5, He 12.5, In 20, Ro 15 (El missing)</li><li>D: Da 15, El 12.5, He 20, In 12.5, Ro 15 (Ag missing)</li><li>E: Ag 22.5, Da 12.5, El 20, He 17.5, Ro 12.5 (In missing)</li><li>F: Ag 12.5, Da 20, El 15, He 20, In 15 (Ro missing)</li></ul>' + p("Percent of each budget; blanks are the missing share. Ag Agriculture, Da Dairy, El Electricity, He Health, In Industry, Ro Roads."),
 "DILR::DI::Data_Tabulation",
 steps(("Missing", p("A Agri 12.5, B Dairy 22.5, C Elec 25, D Agri 25, E Ind 15, F Roads 17.5.")),
       ("Budget size", p("The 12.5% share must be at least 25 and the 25% share at most 50: every budget is 200 (’000 crore).")),
       ("Allocations", '<ul><li>A: Ag 25, Da 35, El 40, He 30, In 40, Ro 30</li><li>B: Ag 40, Da 45, El 25, He 40, In 25, Ro 25</li><li>C: Ag 30, Da 25, El 50, He 25, In 40, Ro 30</li><li>D: Ag 50, Da 30, El 25, He 40, In 25, Ro 30</li><li>E: Ag 45, Da 25, El 40, He 35, In 30, Ro 25</li><li>F: Ag 25, Da 40, El 30, He 40, In 30, Ro 35</li></ul>' + p("Sector totals: Ag 215, Da 200, El 210, He 210, In 190, Ro 175."))) +
 final("Each state: 200."),
 p("The allowed values are what fix each budget."),
 p("<b>Percentage tables with a value list:</b> the extremes pin the total."))
P.dq(11, T(11), O(11), "MCQ", "4", "Easy", "Who allocated 50?", steps(("Read", p("C (Electricity) and D (Agriculture)."))) + final("Option 4"), [("1", "A’s max is 40."), ("2", "D too."), ("3", "C too.")])
P.dq(12, T(12), O(12), "MCQ", "1", "Easy", "Count 30s per column.", steps(("Roads", p("A, C, D: three. Industry has two; Agriculture and Health one."))) + final("Option 1"), [("2", "E, F only."), ("3", "C only."), ("4", "A only.")])
P.dq(13, T(13), O(13), "MCQ", "3", "Easy", "45 − 40.", steps(("Read", p("5."))) + final("Option 3"), [("1", "Slip."), ("2", "Slip."), ("4", "Slip.")])
P.dq(14, T(14), O(14), "MCQ", "4", "Easy", "Column sums.", steps(("Read", p("Agriculture 215 is highest."))) + final("Option 4"), [("1", "210."), ("2", "190."), ("3", "210.")])
P.dq(15, T(15), [], "TITA", "20", "Easy", "210 vs 175.", steps(("Change", p("35 ÷ 175 = 20% more."))) + final("20"))

P.dilr_set(4, "Set 4 — Saree stalls at an exhibition", DIR,
 p("Six states had stalls; each saree type was sold by exactly one stall. Sarees sold by each state, and by each type, on Days 1–4:") +
 table(["State", "D1", "D2", "D3", "D4"], [["A", "3", "2", "1", "1"], ["B", "2", "1", "2", "0"], ["C", "3", "1", "0", "3"], ["D", "3", "0", "3", "3"], ["E", "2", "2", "2", "0"], ["F", "1", "3", "1", "2"]]) +
 p("Sarees sold by type (Days 1–4): Banarasi 3-0-1-0; Bomkai 1-1-1-2; Chanderi 0-2-0-0; Chikankari 1-0-0-0; Gadwal 2-0-3-0; Kanjivaram 2-2-2-0; Kota 1-0-0-3; Mangalagiri 0-0-0-1; Muga 0-1-0-0; Paithani 0-2-0-1; Pochampally 2-1-0-2; Uppada 2-0-2-0."),
 "DILR::DI::Data_Tabulation",
 steps(("Method", p("Each state’s row is the sum of its sarees’ rows.")),
       ("Result", p("A: Banarasi, Paithani. B: Muga, Uppada. C: Chikankari, Mangalagiri, Pochampally. D: Gadwal, Kota. E: Kanjivaram. F: Bomkai, Chanderi."))) +
 final("A unique split."),
 p("Start with rows that only one saree can fill (E = Kanjivaram)."),
 p("<b>Vector-sum matching:</b> match whole rows, not single days."))
P.dq(16, T(16), [], "TITA", "4", "Easy", "Count two-saree states.", steps(("Read", p("A, B, D, F: 4."))) + final("4"))
P.dq(17, T(17), O(17), "MCQ", "3", "Easy", "One saree.", steps(("Read", p("E."))) + final("Option 3"), [("1", "Two."), ("2", "Three."), ("4", "Two.")])
P.dq(18, T(18), O(18), "MCQ", "4", "Easy", "Find Mangalagiri.", steps(("Read", p("C."))) + final("Option 4"), [("1", "No."), ("2", "No."), ("3", "No.")])
P.dq(19, T(19), O(19), "MCQ", "1", "Easy", "Check each.", steps(("Read", p("I true, II false (C has three), III false (Uppada is B’s), IV true."))) + final("Option 1"),
 [("2", "III false."), ("3", "II false."), ("4", "II false.")])
P.dq(20, T(20), O(20), "MCQ", "3", "Easy", "Find Chanderi.", steps(("Read", p("F."))) + final("Option 3"), [("1", "No."), ("2", "No."), ("4", "Only F.")])
