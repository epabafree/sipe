# -*- coding: utf-8 -*-
# Cope Launcher PC 10 (2023): DILR (18 of 20; Q14 and Q18 left out).
import re
import charts
from charts import _t
from fmt import steps, final, trap, why, table, p
from clpc10 import P

DIR = "Answer the questions on the basis of the information given below."
D = P.Q["DILR"]
def T(n): return re.sub(r"\s(I{1,3})\. ", r"<br>\1. ", re.sub(r"\s*\n\s*", " ", D[n]["q"]))
def O(n): return [o.replace("\n", " ") for o in D[n]["opts"]]
INK, MUT, ACC = "#111827", "#6b7280", "#2563eb"


def _map():
    S = {"A": (70, 30), "B": (250, 30), "E": (300, 95), "F": (300, 185), "D": (250, 250), "C": (70, 250), "H": (20, 185), "G": (20, 95), "J": (160, 140)}
    ring = "ABEFDCHGA"
    b = ""
    for u, v in zip(ring, ring[1:]):
        b += f'<line x1="{S[u][0]}" y1="{S[u][1]}" x2="{S[v][0]}" y2="{S[v][1]}" stroke="{INK}" stroke-width="2"/>'
    for u in "ABCD":
        b += f'<line x1="{S[u][0]}" y1="{S[u][1]}" x2="{S["J"][0]}" y2="{S["J"][1]}" stroke="{ACC}" stroke-width="2"/>'
    for (u, v), t, (dx, dy) in ((("A", "B"), "16.5", (0, -7)), (("C", "D"), "16.5", (0, 16)), (("B", "E"), "9", (10, -2)), (("E", "F"), "9", (14, 4)),
                                (("F", "D"), "9", (10, 8)), (("C", "H"), "9", (-10, 8)), (("H", "G"), "9", (-14, 4)), (("G", "A"), "9", (-10, -2)),
                                (("A", "J"), "17", (6, -6)), (("B", "J"), "17", (-6, -6)), (("C", "J"), "17", (6, 12)), (("D", "J"), "17", (-6, 12))):
        x, y = (S[u][0] + S[v][0]) / 2 + dx, (S[u][1] + S[v][1]) / 2 + dy
        b += _t(x, y, t, 11)
    for n, (x, y) in S.items():
        col = "#059669" if n in "ABCD" else ("#db2777" if n == "J" else "#d97706")
        b += f'<circle cx="{x}" cy="{y}" r="7" fill="{col}"/>' + _t(x, y + 4, n, 10, col="#fff", bold=True)
    return charts.raw("sipe_CLPC10_DILR_S3", 320, 280, b,
                      "Rail map: an outer ring A–B–E–F–D–C–H–G–A and two diagonals A–J–D and B–J–C. Running times including intermediate halts: A–B and C–D 16.5 min, the six ring links through E, F, G, H 9 min each, each arm to J 17 min.")


P.dilr_set(1, "Set 1 — Dealer cashback", DIR,
 p("A company sells TVs (Rs. 20,000), fridges (Rs. 30,000) and ACs (Rs. 50,000). In March 2023 its five Mumbai dealers earned cashback as a percentage of gross revenue, set by the number of items sold:") +
 table(["Items sold", "Cashback"], [["up to 20", "1%"], ["21–25", "1.5%"], ["26–30", "2%"], ["31–35", "2.5%"], ["36–40", "3%"], ["41–45", "3.5%"], ["above 45", "4%"]]) +
 "<ol type=\"i\"><li>E sold 50% more items than B, who sold 50% more than A.</li>"
 "<li>C sold 25% more items than A, and as many ACs and fridges as B.</li>"
 "<li>D and E had equal gross revenue, but E got more cashback.</li>"
 "<li>D sold 20 ACs, the most of any dealer; A sold 5, the fewest.</li>"
 "<li>For B and for E, revenue from TVs, fridges and ACs is in the ratio 2 : 3 : 5.</li>"
 "<li>A’s gross revenue was Rs. 6 lakh, with twice as many TVs as ACs.</li></ol>",
 "DILR::DI::Data_Tabulation",
 steps(("A", p("5 ACs (2.5 lakh), 10 TVs (2 lakh), so fridges bring 1.5 lakh: 5 fridges. 20 items.")),
       ("B, E", p("2 : 3 : 5 revenue at 20 : 30 : 50 thousand means equal numbers of each. B 30 items (10 each, 10 lakh); E 45 (15 each, 15 lakh).")),
       ("C", p("25 items: 10 ACs, 10 fridges, 5 TVs: 9 lakh.")),
       ("D", p("15 lakh with 20 ACs leaves 5 lakh: 2x + 3y = 50 for x TVs and y fridges. Less cashback than E means at most 40 items: x + y ≤ 20, so (x, y) = (10, 10), (7, 12), (4, 14) or (1, 16).")),
       ("Table", table(["", "Items", "Rev.", "Rate", "Cash"], [["A", "20", "6", "1%", "6"], ["B", "30", "10", "2%", "20"], ["C", "25", "9", "1.5%", "13.5"], ["D", "37–40", "15", "3%", "45"], ["E", "45", "15", "3.5%", "52.5"]]) + p("Revenue in Rs. lakh; cashback in Rs. thousand."))) +
 final("Only D’s TV/fridge split stays open."),
 p("A ratio of revenues becomes a ratio of counts once you divide by price."),
 p("<b>Slab tables:</b> the rate depends on the count, so pin counts first."))
P.dq(1, T(1), O(1), "MCQ", "1", "Easy", "Rank the cashbacks.", steps(("Order", p("E 52,500 > D 45,000 > B 20,000 > C > A."))) + final("Option 1"), [("2", "Fourth."), ("3", "Second."), ("4", "First.")])
P.dq(2, T(2), [], "TITA", "38", "Medium", "Totals: TVs 40 + x, fridges 40 + y.", steps(("Split", p("y − x = 10: (4, 14).")), ("D", p("4 + 14 + 20 = 38."))) + final("38"))
P.dq(3, T(3), O(3), "MCQ", "3", "Hard", "Need Rs. 52,500.",
 steps(("10 more", p("40 items at 3% needs 17.5 lakh: 7.5 lakh from 10 items, impossible (max 5 lakh).")),
       ("11 more", p("41 items at 3.5% needs 15 lakh: 5 lakh from 11 items, e.g. 9 ACs, 1 fridge, 1 TV."))) + final("Option 3"), [("1", "Rate too low."), ("2", "Revenue can’t reach."), ("4", "Not the minimum.")])
P.dq(4, T(4), O(4), "MCQ", "3", "Hard", "Add the cheapest items (TVs).",
 steps(("19 more", p("44 items, 12.8 lakh at 3.5% = 44,800 < 45,000.")), ("20 more", p("45 items, 13 lakh at 3.5% = 45,500: too much."))) + final("Option 3"), [("1", "Not the maximum."), ("2", "Not the maximum."), ("4", "Too many.")])
P.dq(5, T(5), [], "TITA", "10", "Easy", "A’s 20 is 12.5%: total 160.", steps(("D", p("160 − 120 = 40 items: x = 10."))) + final("10"))

P.dilr_set(2, "Set 2 — Three debate teams", DIR,
 p("Boys Hari, Irfan, Jagesh, Kartik and girls Abha, Bala, Chitra, Deepa form teams Matrix, Denominators and Integreat of 2 or 3 each.") +
 "<ul><li>Each team has at least one girl, at least two writers and at least one speaker.</li>"
 "<li>Writers: Hari, Irfan, Jagesh, Bala, Deepa, Chitra. Speakers: Kartik, Jagesh, Abha, Chitra.</li>"
 "<li>Jagesh is in Matrix. Integreat has exactly one girl, not Chitra. Hari and Irfan are apart.</li></ul>",
 "DILR::LR::Puzzles",
 steps(("Integreat", p("Its girl is Abha, Bala or Deepa. Abha isn’t a writer, so with her Integreat would need two boy writers (Hari and Irfan can’t be together, and Jagesh is in Matrix): impossible. So the girl is Bala or Deepa, and the speaker must be Kartik.")),
       ("Third member", p("Integreat = Kartik, Bala/Deepa, and Hari or Irfan (the second writer).")),
       ("Others", p("Matrix (with Jagesh) and Denominators share the rest. 16 arrangements in all."))) +
 final("Integreat is always Kartik + Bala/Deepa + Hari/Irfan."),
 p("A team’s needs (girl, two writers, speaker) rule out Abha in Integreat at once."),
 p("<b>Grouping puzzles:</b> start with the most constrained group."))
P.dq(6, T(6), O(6), "MCQ", "3", "Easy", "Abha isn’t a writer.", steps(("Read", p("Abha never."))) + final("Option 3"), [("1", "Kartik is always there."), ("2", "Deepa can be."), ("4", "Deepa can be.")])
P.dq(7, T(7), O(7), "MCQ", "3", "Medium", "Then Bala is Integreat’s girl.", steps(("Read", p("Kartik and Bala are together in Integreat."))) + final("Option 3"), [("1", "Not always."), ("2", "Not always."), ("4", "Not always.")])
P.dq(8, T(8), O(8), "MCQ", "4", "Medium", "List the cases.", steps(("Cases", p("Matrix A, H, J; Denominators B, C; Integreat D, I, K: 3, 2, 3. Or Matrix B, J; Denominators A, C, H; Integreat D, I, K: 2, 3, 3."))) + final("Option 4"), [("1", "Only one."), ("2", "Only one."), ("3", "Integreat has 3.")])
P.dq(9, T(9), O(9), "MCQ", "3", "Medium", "Matrix = Jagesh + one girl.", steps(("Matrix", p("Its girl must be a writer (Bala, Chitra or Deepa) to reach two writers. Abha can’t be in Matrix."))) + final("Option 3"),
 [("1", "Chitra and Jagesh: possible."), ("2", "A, C, H: possible."), ("4", "Possible.")])
P.dq(10, T(10), [], "TITA", "2", "Medium", "Hari with Jagesh in Matrix.", steps(("Cases", p("Matrix A, H, J with Denominators B, C or C, D; Integreat takes the rest with Irfan and Kartik: 2."))) + final("2"))

P.dilr_set(3, "Set 3 — A city rail network", DIR,
 p("The map shows the stations and running times between the lettered stations, counting the halts at the small stations in between.") + _map() +
 p("Halts: 4 minutes at J, 3 at A, B, C, D, 2 at E, F, G, H. Trains run round the ring A-B-E-F-D-C-H-G-A in both directions and on A-J-D and B-J-C both ways. On each route trains leave the starting station every 10 minutes from 7:00 AM to 10:00 PM; ring trains start at A. Arriving as a train leaves still catches it."),
 "DILR::LR::Scheduling",
 steps(("Ring", p("Every ring link through E, F, G or H is 9 minutes; A–B and C–D are 16.5.")), ("Diagonals", p("Each arm to J is 17 minutes; through J add 4."))) +
 final("Add running times and halts at the lettered stations passed."),
 p("A route time counts halts only at intermediate lettered stations."),
 p("<b>Timetable sets:</b> write each leg as run + halt."))
P.dq(11, T(11), O(11), "MCQ", "1", "Hard", "She reaches F at 8:04.",
 steps(("Train", p("The 7:00 anticlockwise train from A reaches F after 9 + 2 + 9 + 2 + 9 + 3 + 16.5 + 3 + 9 = 62.5 minutes (8:02:30) and leaves at 8:04:30.")),
       ("Ride", p("F → E → B → A: 9 + 2 + 9 + 3 + 16.5 = 39.5: 8:44, plus 3 minutes’ walk: 8:47.")), ("Answer", p("13 minutes early."))) + final("Option 1"),
 [("2", "Slip."), ("3", "Slip."), ("4", "Slip.")])
P.dq(12, T(12), O(12), "MCQ", "3", "Medium", "List the B → D routes.",
 steps(("Times", p("B-E-F-D 31; B-J-D 38; B-J-C-D and B-A-J-D 57.5; B-A-G-H-C-D 70.")), ("Differences", p("7, 26.5, 19.5, 39, 12.5, 32, … never 12."))) + final("Option 3"),
 [("1", "70 − 38."), ("2", "38 − 31."), ("4", "57.5 − 31.")])
P.dq(13, T(13), O(13), "MCQ", "4", "Easy", "A → B → E.", steps(("Time", p("16.5 + 3 + 9 = 28.5. The other routes take far longer and match no option."))) + final("Option 4"), [("1", "No route."), ("2", "No route."), ("3", "No route.")])
P.dq(15, T(15), O(15), "MCQ", "4", "Medium", "Last clockwise ring train from A at 10:00 PM.",
 steps(("At H", p("16.5 + 3 + 9 + 2 + 9 + 2 + 9 + 3 + 16.5 + 3 + 9 = 82: arrives 11:22, leaves 11:24.")), ("Leave", p("4 minutes’ walk: by 11:20."))) + final("Option 4"),
 [("1", "Too early."), ("2", "Misses the walk."), ("3", "Too early.")])

P.dilr_set(4, "Set 4 — Shirt prices by brand", DIR,
 p("Prices are multiples of 10; in each brand exactly one shirt is at the minimum and exactly one at the maximum.") +
 table(["Brand", "Min", "Max", "Avg", "Shirts"], [["A", "200", "280", "230", "16"], ["B", "400", "500", "460", "24"], ["C", "60", "80", "70", "40"], ["D", "160", "260", "200", "34"], ["E", "30", "80", "50", "28"], ["F", "100", "180", "160", "30"]]),
 "DILR::DI::Data_Tabulation",
 steps(("Totals", p("Brand total = average × count. Remove the min and max shirts; the rest lie strictly between, at multiples of 10."))) +
 final("Each question is a budget for the middle shirts."),
 p("‘Exactly one’ at min and max means the other shirts sit strictly inside."),
 p("<b>Average-range sets:</b> push shirts to an extreme to find bounds."))
P.dq(16, T(16), O(16), "MCQ", "2", "Easy", "Total value ÷ 172.", steps(("Sum", p("3,680 + 11,040 + 2,800 + 6,800 + 1,400 + 4,800 = 30,520: 177.4, about 180."))) + final("Option 2"), [("1", "Slip."), ("3", "Slip."), ("4", "Slip.")])
P.dq(17, T(17), [], "TITA", "6", "Medium", "Max shirts at 210.",
 steps(("Budget", p("14 middle shirts total 3,680 − 480 = 3,200, each 210 to 270.")), ("Most at 210", p("k at 210 needs 210k + 270(14 − k) ≥ 3,200: k ≤ 9.")), ("Count", p("5 middle shirts above 210, plus the 280 one: 6."))) + final("6"))
P.dq(19, T(19), O(19), "MCQ", "3", "Medium", "Middle 22 shirts total 10,140.",
 steps(("At 460", p("22 × 460 = 10,120: 20 to spare. Most at 460 is 21, with one at 480.")), ("Answer", p("480."))) + final("Option 3"), [("1", "Needs more above."), ("2", "Not a multiple of 10."), ("4", "Spare is only 20.")])
P.dq(20, T(20), [], "TITA", "39", "Easy", "Only 70 fits between.", steps(("Check", p("60 + 80 + 38 × 70 = 2,800 ✓: 39 shirts above 60."))) + final("39"))
