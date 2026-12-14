# -*- coding: utf-8 -*-
# Cope Launcher PC 9 (2023): DILR (19 of 20; Q2 left out).
import re
from fmt import steps, final, trap, why, table, p
from clpc09 import P

DIR = "Answer the questions on the basis of the information given below."
D = P.Q["DILR"]
def T(n): return re.sub(r"\s(I{1,3})\. ", r"<br>\1. ", re.sub(r"\s*\n\s*", " ", D[n]["q"]))
def O(n): return [o.replace("\n", " ") for o in D[n]["opts"]]

P.dilr_set(1, "Set 1 — Sharing out candies", DIR,
 p("Six students A–F get distinct numbers of candies, each from 10 to 100.") +
 "<ul><li>A: a number with exactly six divisors, not 8 more or 8 less than a multiple of 10.</li>"
 "<li>B: twice or half of A.</li><li>C: 8 more or 8 less than A.</li>"
 "<li>D: its remainder on division by 50 has exactly four divisors.</li>"
 "<li>E: 30 more than D.</li><li>F: 50 less than E.</li></ul>",
 "DILR::LR::Puzzles",
 steps(("A", p("Six-divisor numbers from 10 to 100 not ending in 2 or 8: 20, 44, 45, 50, 63, 75, 76, 99. B must be a whole number in range, which rules out 63, 75 and 99.")),
       ("A → B, C", p("A 20 (B 10 or 40), 44 (88 or 22), 45 (90), 50 (100 or 25), 76 (38); C = A ± 8.")),
       ("D, E, F", p("F = D − 20 ≥ 10 and E = D + 30 ≤ 100, so D is 30 to 70. Remainders with four divisors give D = 33, 34, 35, 38, 39, 46, 56, 58, 60, 64, 65.")),
       ("Distinct", p("Throw out any case where two students tie."))) +
 final("A ∈ {20, 44, 45, 50, 76}; D from the list above."),
 p("Check ‘distinct’ last: it quietly removes cases such as A 44 with D 64 (F would be 44)."),
 p("<b>Number-property sets:</b> list each person’s candidates first, then combine."))
P.dq(1, T(1), [], "TITA", "76", "Easy", "Largest A that leaves B in range.", steps(("Check", p("99, 75 and 63 fail for B; 76 works with B 38."))) + final("76"))
P.dq(3, T(3), O(3), "MCQ", "3", "Medium", "B max = 100 (A 50); then E max = 95.",
 steps(("Case", p("A 50, B 100, C 42 or 58, D 65, E 95, F 45.")), ("Least", p("C (42) when C = 42; F (45) when C = 58."))) + final("Option 3"),
 [("1", "A is 50, never least."), ("2", "Only in one case."), ("4", "A is never least.")])
P.dq(4, T(4), O(4), "MCQ", "3", "Medium", "Take the smallest of everything.",
 steps(("Least", p("A 20, B 10, C 12, D 33, E 63, F 13: 151 ÷ 6 = 25.17."))) + final("Option 3"),
 [("1", "Too high."), ("2", "Below the minimum."), ("4", "Not the least.")])
P.dq(5, T(5), [], "TITA", "4", "Hard", "C − F = ±2.",
 steps(("F values", p("F = D − 20: 13, 14, 15, 18, 19, 26, 36, 38, 40, 44, 45.")), ("C values", p("C = A ± 8: 12, 28, 36, 52, 37, 53, 42, 58, 68, 84. Within 2 of an F (and all six distinct): C = 12 (F 14), 28 (F 26), 36 (F 38), 42 (F 40 or 44)."))) + final("4"))

P.dilr_set(2, "Set 2 — Grading eleven gymnasts", DIR,
 p("Eleven gymnasts P–Z are graded A, B, C or D (2, 3, 4, 5 points) in Balance, Strength, Agility and Co-ordination; the highest average wins. Known grades (Ba, St, Ag, Co) and averages:") +
 table(["", "Ba", "St", "Ag", "Co", "Avg"], [["P", "A", "", "", "C", "3.5"], ["Q", "A", "A", "", "", "3"], ["R", "", "D", "", "B", ""], ["T", "", "", "C", "C", "3.5"], ["U", "", "A", "C", "D", ""], ["V", "", "", "", "B", ""], ["X", "", "A", "C", "A", "3"], ["Z", "", "C", "", "B", ""]]) +
 p("S, W and Y have no known grades.") +
 "<ol type=\"i\"><li>P, T, W have the same Strength grade; P, Q, V, Y, Z got D in Agility; W scored below R in Agility.</li>"
 "<li>R, X, Z have the same Balance grade; U, V, Y got D in Balance.</li>"
 "<li>Only S, W, Y got one grade in all four, and their averages differ.</li>"
 "<li>R’s average equals exactly those of U and Z.</li><li>V has three equal grades and the second-highest average.</li></ol>",
 "DILR::DI::Data_Tabulation",
 steps(("Fill", p("P’s missing Agility is 5, so Strength is 3: T and W get Strength 3, so W is all 3s and T’s Balance is 3. Y is all 5s; V is 5, 5, 5, 3. Q’s Co-ordination is 3.")),
       ("R, U, Z", p("U = 16. Z = Ba + 4 + 5 + 3 = 16 needs Ba 4, so R and X have Balance 4 too; R = 4 + 5 + Ag + 3 = 16 gives Ag 4.")),
       ("Grid", p("Points:") + table(["", "Ba", "St", "Ag", "Co", "Tot"], [["P", "2", "3", "5", "4", "14"], ["Q", "2", "2", "5", "3", "12"], ["R", "4", "5", "4", "3", "16"], ["S", "2", "2", "2", "2", "8"], ["T", "3", "3", "4", "4", "14"], ["U", "5", "2", "4", "5", "16"], ["V", "5", "5", "5", "3", "18"], ["W", "3", "3", "3", "3", "12"], ["X", "4", "2", "4", "2", "12"], ["Y", "5", "5", "5", "5", "20"], ["Z", "4", "4", "5", "3", "16"]]))) +
 final("A unique grid; averages are totals ÷ 4."),
 p("Grades are letters, scores are points: A is the lowest (2), D the highest (5)."),
 p("<b>Grid filling:</b> start where an average pins the missing cells."))
P.dq(6, T(6), O(6), "MCQ", "2", "Easy", "Totals 20 and 8.", steps(("Read", p("Y first (20), S last (8)."))) + final("Option 2"), [("1", "U is 16."), ("3", "V is second."), ("4", "V second, W not last.")])
P.dq(7, T(7), O(7), "MCQ", "4", "Medium", "Count the 5s.", steps(("Count", p("Strength 5: R, V, Y = 3. Co-ordination 5: U, Y = 2. 3 : 2."))) + final("Option 4"), [("1", "Reversed."), ("2", "Slip."), ("3", "Slip.")])
P.dq(8, T(8), O(8), "MCQ", "3", "Easy", "Column sums.", steps(("Sums", p("Balance 39, Strength 36, Agility 46, Co-ordination 37."))) + final("Option 3"), [("1", "39."), ("2", "36."), ("4", "37.")])
P.dq(9, T(9), O(9), "MCQ", "1", "Easy", "W is all B.", steps(("Read", p("3."))) + final("Option 1"), [("2", "Slip."), ("3", "Slip."), ("4", "That’s Y.")])
P.dq(10, T(10), [], "TITA", "7", "Easy", "Total ≥ 14.", steps(("Count", p("P, R, T, U, V, Y, Z: 7."))) + final("7"))

P.dilr_set(3, "Set 3 — When survey respondents took up online banking", DIR,
 p("500 men and 500 women using online banking in 2022 were surveyed: 125 of each sex in each age group 37–41, 41–45, 45–49 and 49–53. The table counts those who already used it on 1 January of each year, by their age then.") +
 p("<b>Men</b>") + table(["Age then", "2006", "2010", "2014", "2018"], [["21–25", "60", "", "", ""], ["25–29", "40", "75", "", ""], ["29–33", "35", "65", "90", ""], ["33–37", "25", "60", "80", "105"], ["37–41", "", "55", "75", "100"], ["41–45", "", "", "65", "95"], ["45–49", "", "", "", "85"]]) + p("<b>Women</b>") + table(["Age then", "2006", "2010", "2014", "2018"], [["21–25", "65", "", "", ""], ["25–29", "55", "80", "", ""], ["29–33", "45", "70", "95", ""], ["33–37", "35", "60", "90", "110"], ["37–41", "", "50", "80", "105"], ["41–45", "", "", "70", "100"], ["45–49", "", "", "", "90"]]),
 "DILR::DI::Data_Tabulation",
 steps(("Cohorts", p("Everyone ages 4 years between columns. Someone 37–41 in 2022 was 33–37 in 2018, 29–33 in 2014, 25–29 in 2010 and 21–25 in 2006.")),
       ("Non-users", p("In any year, a cohort’s non-users = 125 − its users."))) +
 final("Follow each 2022 age group back down the diagonal."),
 p("Rows are ages at the time, not 2022 ages: step back 4 years per column."),
 p("<b>Cohort tables:</b> track one group along the diagonal."))
P.dq(11, T(11), [], "TITA", "135", "Easy", "41–45 now: 29–33 in 2010.", steps(("Sum", p("65 + 70 = 135."))) + final("135"))
P.dq(12, T(12), [], "TITA", "220", "Easy", "Under 45 now: 21–29 in 2006.", steps(("Sum", p("60 + 65 + 40 + 55 = 220."))) + final("220"))
P.dq(13, T(13), O(13), "MCQ", "2", "Medium", "Men 45–49 now: 37–41 in 2014, 41–45 in 2018.",
 steps(("Non-users", p("125 − 75 = 50; 125 − 95 = 30.")), ("Change", p("20 ÷ 50 = 40% fewer."))) + final("Option 2"), [("1", "Slip."), ("3", "Slip."), ("4", "Slip.")])
P.dq(14, T(14), O(14), "MCQ", "3", "Medium", "Women 33–37 in 2010 are 45–49 now.",
 steps(("Users", p("2018 (age 41–45): 100. 2022: all 125.")), ("Change", p("25%."))) + final("Option 3"), [("1", "Slip."), ("2", "Slip."), ("4", "Slip.")])
P.dq(15, T(15), O(15), "MCQ", "4", "Easy", "500 minus users.",
 steps(("Men", p("500 − 310 = 190.")), ("Women", p("500 − 335 = 165.")), ("Ratio", p("38 : 33."))) + final("Option 4"), [("1", "Slip."), ("2", "Slip."), ("3", "Slip.")])

P.dilr_set(4, "Set 4 — Choosing three languages", DIR,
 p("Six students (Aman, Bhagat, Chatur, Daljeet, Edhas, Falgu) each choose three of Hindi, English, French, German, Japanese and Sanskrit; every language is chosen by someone. Number choosing each:") +
 p("Hindi 4, English 5, French 2, German 2, Sanskrit 3 (Japanese not shown).") +
 "<ol type=\"i\"><li>Falgu chose Sanskrit and Japanese; Edhas did not choose English.</li>"
 "<li>Exactly one of Bhagat’s languages was not chosen by Edhas.</li>"
 "<li>Aman and Chatur share exactly two languages.</li><li>Chatur and Falgu left out the same languages.</li></ol>",
 "DILR::LR::Puzzles",
 steps(("Japanese", p("18 choices in all: 18 − 16 = 2.")), ("Falgu, Chatur", p("Same three: Sanskrit, Japanese and one more. Japanese is then used up.")),
       ("English", p("Five chose English and Edhas didn’t, so everyone else did: Falgu and Chatur are English, Japanese, Sanskrit.")),
       ("Aman", p("Japanese is used up, so Aman shares English and Sanskrit with Chatur. Sanskrit is now used up too.")),
       ("Edhas", p("Without English, Japanese or Sanskrit, Edhas takes Hindi, French and German.")),
       ("Last slots", p("Aman 1, Bhagat 2, Daljeet 2 slots; still needed: Hindi 3, French 1, German 1. Bhagat and Daljeet can hold Hindi only once each, so Aman takes Hindi, and Bhagat and Daljeet each take Hindi plus one of French/German.")),
       ("Table", table(["", "Languages"], [["Aman", "H, E, S"], ["Bhagat", "H, E, Fr/Ge"], ["Chatur", "E, J, S"], ["Daljeet", "H, E, Ge/Fr"], ["Edhas", "H, Fr, Ge"], ["Falgu", "E, J, S"]]))) +
 final("Bhagat and Daljeet split French and German."),
 p("Japanese’s count is hidden: get it from the total of 18 choices."),
 p("<b>Selection grids:</b> total choices fix any missing count."))
P.dq(16, T(16), [], "TITA", "4", "Easy", "Who is fixed?", steps(("Count", p("Aman, Chatur, Edhas, Falgu: 4."))) + final("4"))
P.dq(17, T(17), O(17), "MCQ", "4", "Easy", "Aman: H, E, S.", steps(("Read", p("Sanskrit and Hindi."))) + final("Option 4"), [("1", "No Japanese."), ("2", "Hindi too."), ("3", "Sanskrit too.")])
P.dq(18, T(18), O(18), "MCQ", "2", "Easy", "Hindi: Aman, Bhagat, Daljeet, Edhas.", steps(("Read", p("Chatur."))) + final("Option 2"), [("1", "Has Hindi."), ("3", "Has Hindi."), ("4", "Has Hindi.")])
P.dq(19, T(19), O(19), "MCQ", "3", "Easy", "Edhas plus one of Bhagat/Daljeet.", steps(("Read", p("Either pair."))) + final("Option 3"), [("1", "One case only."), ("2", "One case only."), ("4", "Edhas always has German.")])
P.dq(20, T(20), O(20), "MCQ", "3", "Easy", "Check both.", steps(("I", p("Japanese: Chatur, Falgu only: true.")), ("II", p("French: Edhas and one of Bhagat/Daljeet: true."))) + final("Option 3"), [("1", "II true too."), ("2", "I true too."), ("4", "Both true.")])
