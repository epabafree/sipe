# -*- coding: utf-8 -*-
# Cope Launcher PC 7 (2023): DILR (15 of 20; the oil-terminal set, Q6–10, left out).
import re
from fmt import steps, final, trap, why, table, p
from clpc07 import P

DIR = "Answer the questions on the basis of the information given below."
D = P.Q["DILR"]
def T(n): return re.sub(r"\s(I{1,3})\. ", r"<br>\1. ", re.sub(r"\s*\n\s*", " ", D[n]["q"]))
def O(n): return [o.replace("\n", " ") for o in D[n]["opts"]]

P.dilr_set(1, "Set 1 — Six friends pooling pocket money", DIR,
 p("Six friends carried money in 20, 50 and 100 rupee notes. Three had more than their shopping needed and three had less; the surplus was pooled and handed to those short, and everyone ended with nothing.") +
 table(["Friend", "Carried", "Surplus or deficit"], [["A", "700", "250"], ["B", "300", "120"], ["C", "800", "300"], ["D", "500", "100"], ["E", "600", "250"], ["F", "400", "180"]]) +
 "<ol type=\"i\"><li>Everyone spent at least three 100-rupee notes; exactly one spent five.</li><li>Those with a surplus spent different numbers of 50-rupee notes, from 0 to 3.</li>"
 "<li>Those with a deficit spent different numbers of 20-rupee notes, from 5 to 10.</li></ol>",
 "DILR::LR::Puzzles",
 steps(("Who is short", p("The surpluses must equal the deficits: 600 each. Either A, D, E (250 + 100 + 250) have surpluses or B, C, F do. Only the first fits the note rules.")),
       ("Spent", p("Surplus friends spend carried − surplus; deficit friends carried + deficit: A 450, D 400, E 350, B 420, C 1,100, F 580.")),
       ("Notes", p("(100s, 50s, 20s):") + table(["", "Notes"], [["A", "3, 3, 0"], ["B", "3, 0, 6"], ["C", "5, 8, 10<br>5, 10, 5"], ["D", "3, 0, 5<br>3, 2, 0<br>4, 0, 0"], ["E", "3, 1, 0"], ["F", "3, 2, 9<br>4, 0, 9"]]))) +
 final("A, B and E are fixed; C, D and F have options."),
 p("The 600-each split fixes who is short; then the note-count rules bite."),
 p("<b>Note-combination sets:</b> list the ways to make each amount with the allowed counts."))
P.dq(1, T(1), O(1), "MCQ", "1", "Easy", "Deficits: B 120, C 300, F 180.", steps(("Read", p("C."))) + final("Option 1"), [("2", "180."), ("3", "E has a surplus."), ("4", "A has a surplus.")])
P.dq(2, T(2), O(2), "MCQ", "4", "Hard", "Find one case for each.",
 steps(("I", p("3 + 3 + 5 + 4 + 3 + 4 = 22 hundreds: possible.")), ("II", p("Fifties can total 12 (e.g. 3 + 0 + 8 + 0 + 1 + 0): possible."))) + final("Option 4"),
 [("1", "II possible too."), ("2", "I possible too."), ("3", "Both possible.")])
P.dq(3, T(3), [], "TITA", "10", "Hard", "Total 20s range.", steps(("Range", p("From 6 + 5 + 9 = 20 (C 5, D 0) to 6 + 10 + 5 + 9 = 30: difference 10."))) + final("10"))
P.dq(4, T(4), [], "TITA", "3", "Medium", "Who has one option?", steps(("Count", p("A, B, E: 3."))) + final("3"))
P.dq(5, T(5), O(5), "MCQ", "4", "Hard", "Test each option for D.",
 steps(("Check", p("D can use only 100s (4 notes), can use 5 notes (3 + 2), can use 8 notes (more than A’s 6). But D’s 20s (0 or 5) can equal C’s (5): ‘always fewer’ fails."))) + final("Option 4"),
 [("1", "Possible."), ("2", "Possible."), ("3", "Possible.")])

P.dilr_set(3, "Set 3 — A three-round cooking contest", DIR,
 p("Six participants S, T, U, V, W, X each scored a different value from 1 to 6 in each of Desserts, Main Course and Starters (higher is better). Overall scores were all different.") +
 "<ol type=\"i\"><li>Each person’s Desserts + Main Course is even.</li><li>U’s Desserts score is 3 more than V’s Main Course score.</li><li>W scored 3 in Main Course and beat at least four people in Desserts.</li>"
 "<li>At least four beat X in Main Course; S beat X in Desserts.</li><li>The Desserts winner also won Starters but scored less than U in Main Course.</li>"
 "<li>The Main Course winner beat at least four people in Starters.</li><li>V’s and X’s overall scores are odd.</li><li>W’s overall is below T’s.</li></ol>",
 "DILR::LR::Puzzles",
 steps(("Main Course", p("U tops it (it beats the Desserts winner); W 3, X ≤ 2, V such that U’s Desserts = V’s Main + 3.")),
       ("Search", p("Working through parity and the clues leaves three cases:") +
        table(["", "Des","Main","Sta","Tot"],[["S","3/6","5/4","2,4/6","10,12/16"],["T","6/3","4/5","6/4","16/12"],["U","4","6","5","15"],["V","1","1","1","3"],["W","5","3","4,2/2","12,10/10"],["X","2","2","3","7"]]) + p("Before the slash: S and T as in the first two cases (S’s and W’s Starters 2 and 4 either way round); after it: the case with S and T swapped."))) +
 final("U 15, V 3, X 7 always."),
 p("Parity plus ‘U beats the Desserts winner in Main Course’ fixes the Main Course top."),
 p("<b>Score grids:</b> every row and column is a permutation; use parity to prune."))
P.dq(11, T(11), [], "TITA", "15", "Medium", "U is fixed.", steps(("Sum", p("4 + 6 + 5 = 15."))) + final("15"))
P.dq(12, T(12), O(12), "MCQ", "4", "Medium", "T: 6 + 4 or 3 + 5.", steps(("Read", p("10 or 8."))) + final("Option 4"), [("1", "Only one case."), ("2", "Only one case."), ("3", "Not possible.")])
P.dq(13, T(13), O(13), "MCQ", "3", "Medium", "Check each.",
 steps(("1", p("Lowest overall is V’s 3: true.")), ("2", p("S’s D + M is 8 or 10; U’s is 10: not always equal, so false."))) + final("Option 3"),
 [("1", "Statement 2 is false."), ("2", "Statement 1 is true."), ("4", "Statement 1 is true.")])
P.dq(14, T(14), O(14), "MCQ", "4", "Medium", "Each can happen in some case.",
 steps(("1", p("S 3, 5, 2 (or 3, 5, 4): all different, possible.")), ("2", p("T 16 is the maximum in two cases: possible."))) + final("Option 4"),
 [("1", "Both possible."), ("2", "2 possible too."), ("3", "1 possible too.")])
P.dq(15, T(15), O(15), "MCQ", "3", "Hard", "Is U ever above T?",
 steps(("Check", p("When T is 12, U (15) is above T, but then S is 16, above U. U > T > S never happens."))) + final("Option 3"),
 [("1", "Possible: S 16, U 15, T 12, W 10."), ("2", "Possible: T 16, U 15, S 12, W 10."), ("4", "Possible: T 16, U 15, W 12, S 10.")])

P.dilr_set(4, "Set 4 — Revenue and profit of four plants", DIR,
 p("Revenue and profit (Rs. crore) of plants P1–P4, read from the company’s chart. Cost = revenue − profit; profit % = profit ÷ cost × 100.") +
 table(["Plant", "2020", "2021", "2022"], [["P1", "80, 10", "90, 20", "60, 7.5"], ["P2", "90, 15", "80, 15", "50, 2.5"], ["P3", "30, 5", "60, 10", "80, 12.5"], ["P4", "50, 7.5", "40, 5", "60, 15"]]) +
 p("(revenue, profit). In 2020 the four plants had 400 employees; each year every plant added 10% to its staff, and nobody left."),
 "DILR::DI::Graphs_and_Charts",
 steps(("Costs", p("2020: 70, 75, 25, 42.5. 2021: 70, 65, 50, 35. 2022: 52.5, 47.5, 67.5, 45.")),
       ("Profit %", p("2020: P1 14.3%, P2 20%, P3 20%, P4 17.6%."))) + final("Compute cost first; every question uses it."),
 p("Profit % is on cost, not revenue."),
 p("<b>Scatter-plot DI:</b> tabulate the points once before any question."))
P.dq(16, T(16), [], "TITA", "2", "Easy", "2021 average cost 55.", steps(("Count", p("P3 50 and P4 35: 2."))) + final("2"))
P.dq(17, T(17), O(17), "MCQ", "3", "Medium", "Profit ÷ cost, 2020.", steps(("Order", p("P2 = P3 (20%) > P4 (17.6%) > P1 (14.3%)."))) + final("Option 3"), [("1", "P4 beats P1."), ("2", "P2 = P3."), ("4", "P2 = P3.")])
P.dq(18, T(18), O(18), "MCQ", "3", "Medium", "2022 totals: revenue 250, cost 212.5.",
 steps(("2023", p("Cost 233.75, revenue 225: loss 8.75 crore."))) + final("Option 3"), [("1", "Sign."), ("2", "Slip."), ("4", "Slip.")])
P.dq(19, T(19), O(19), "MCQ", "3", "Medium", "Staff 2021: 132, 132, 88, 88.",
 steps(("Per employee", p("70/132 ≈ 0.53, 65/132 ≈ 0.49, 50/88 ≈ 0.57, 35/88 ≈ 0.40: P3."))) + final("Option 3"), [("1", "0.53."), ("2", "0.49."), ("4", "0.40.")])
P.dq(20, T(20), O(20), "MCQ", "2", "Medium", "Three-year totals.",
 steps(("I", p("P3 170 vs P4 150: 13.33% more, not 15.33%: false.")), ("II", p("P2 32.5 vs P1 37.5: 13.33% less: true."))) + final("Option 2"),
 [("1", "I is false."), ("3", "I is false."), ("4", "II is true.")])
