# -*- coding: utf-8 -*-
# Cope Launcher PC 11 (2023): DILR (17 of 20; Q8, Q17, Q19 left out).
import re
import charts
from charts import _t
from fmt import steps, final, trap, why, table, p
from clpc11 import P

DIR = "Answer the questions on the basis of the information given below."
D = P.Q["DILR"]
def T(n): return re.sub(r"\s(I{1,3}V?|IV)\. ", r"<br>\1. ", re.sub(r"\s*\n\s*", " ", D[n]["q"]))
def O(n): return [o.replace("\n", " ") for o in D[n]["opts"]]
INK, MUT = "#111827", "#6b7280"


def _net():
    N = {"A": (20, 150), "B": (85, 45), "C": (150, 150), "D": (190, 45), "E": (230, 105), "G": (280, 30), "F": (290, 150), "H": (350, 30)}
    E = [("A", "B", 6), ("A", "C", 7), ("B", "C", 8), ("B", "D", 9), ("C", "D", 5), ("C", "E", 8), ("C", "F", 5), ("D", "G", 9), ("E", "G", 4), ("G", "H", 6), ("F", "H", 10)]
    b = '<defs><marker id="ar11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0L10,5L0,10z" fill="#111827"/></marker></defs>'
    for u, v, w in E:
        (x1, y1), (x2, y2) = N[u], N[v]
        dx, dy = x2 - x1, y2 - y1; L = (dx * dx + dy * dy) ** .5
        sx, sy, ex, ey = x1 + dx / L * 13, y1 + dy / L * 13, x2 - dx / L * 13, y2 - dy / L * 13
        b += f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{INK}" stroke-width="1.4" marker-end="url(#ar11)"/>'
        b += _t((x1 + x2) / 2 - dy / L * 9, (y1 + y2) / 2 + dx / L * 9 + 4, str(w), 12, col="#2563eb", bold=True)
    for n, (x, y) in N.items():
        b += f'<circle cx="{x}" cy="{y}" r="12" fill="#fff" stroke="{INK}" stroke-width="1.4"/>' + _t(x, y + 4, n, 12, bold=True)
    return charts.raw("sipe_CLPC11_DILR_S4", 370, 175, b,
                      "Process network with arrows and minutes: A→B 6, A→C 7, B→C 8, B→D 9, C→D 5, C→E 8, C→F 5, D→G 9, E→G 4, G→H 6, F→H 10.")


P.dilr_set(1, "Set 1 — A test-prep batch", DIR,
 p("In January 2023 some boys and 20 girls joined a coaching batch for GRE, GMAT and CAT. 10 are working professionals (4 girls) and 14 are undergraduates (8 boys); no undergraduate works. Anyone preparing for CAT also prepares for GMAT, and anyone preparing for GMAT also prepares for GRE.") +
 "<ol type=\"i\"><li>85% of boys prepare for GRE and 70% for GMAT; every girl prepares for GRE.</li>"
 "<li>No girl prepares for CAT. Every male working professional, and 2 undergraduates, prepare for CAT.</li>"
 "<li>Some girls prepare for GRE only and some for both GRE and GMAT.</li>"
 "<li>5/7 of the boys preparing for GMAT are neither working nor undergraduates; so are 3/4 of the girls preparing for GMAT.</li>"
 "<li>Working professionals preparing for GMAT outnumber undergraduates preparing for GMAT by one; at least one female working professional prepares for GMAT.</li></ol>",
 "DILR::LR::Venn_Diagrams",
 steps(("Boys", p("0.85B and 0.7B whole, and 0.7B a multiple of 7: B is a multiple of 20. The boys’ GMAT group has 2/7 of 0.7B = B/5 working or undergraduate members, including all 6 male professionals (CAT ⇒ GMAT) and the 2 CAT undergraduates (boys, since no girl does CAT).")),
       ("B = 40?", p("Then those 8 are 6 + 2 exactly. Girls’ GMAT group g has g/4 working/undergraduate members; (v) forces g = 20, but some girls skip GMAT. Fails.")),
       ("B = 60", p("12 = 6 professionals + 6 undergraduates. With girls’ professionals w and undergraduates u in GMAT: 6 + w = 6 + u + 1 and w + u = g/4, so g = 4 (w 1, u 0) or g = 12 (w 2, u 1).")),
       ("Larger B", p("B = 80 would need 10 male undergraduates; only 8 exist."))) +
 final("60 boys; girls in GMAT 4 or 12."),
 p("Every CAT taker is inside GMAT, which pins the boys’ GMAT group."),
 p("<b>Nested-group sets:</b> use the ‘subset of’ chain to push counts down."))
P.dq(1, T(1), [], "TITA", "60", "Medium", "B multiple of 20, B/5 ≥ 8 needed.", steps(("Answer", p("Only B = 60 survives every condition."))) + final("60"))
P.dq(2, T(2), O(2), "MCQ", "4", "Medium", "u = 0 or 1.", steps(("Cases", p("g = 4 gives 0; g = 12 gives 1."))) + final("Option 4"), [("1", "Never 2."), ("2", "Only one case."), ("3", "Only one case.")])
P.dq(3, T(3), O(3), "MCQ", "2", "Medium", "Which is fixed?", steps(("I", p("0 or 1: not fixed.")), ("II", p("12 in every case."))) + final("Option 2"), [("1", "I varies."), ("3", "I varies."), ("4", "II is fixed.")])
P.dq(4, T(4), O(4), "MCQ", "2", "Medium", "Boys in GMAT 42; girls 4 or 12.", steps(("Ratios", p("4/42 = 2/21 or 12/42 = 2/7."))) + final("Option 2"), [("1", "Slip."), ("3", "Slip."), ("4", "Slip.")])
P.dq(5, T(5), O(5), "MCQ", "1", "Medium", "6 are in GMAT, hence GRE.", steps(("Bound", p("At least the 6 in GMAT; the other 2 may or may not."))) + final("Option 1"), [("2", "Too low."), ("3", "Not forced."), ("4", "8 is possible.")])

P.dilr_set(2, "Set 2 — Dartboard discounts", DIR,
 p("Every throw hits a board of five rings. Points per throw:") +
 table(["Ring (inside out)", "Points"], [["Red", "+4"], ["Blue", "+3"], ["Yellow", "0"], ["Green", "−1"], ["Black", "−2"]]) +
 p("Discount on the bill by total score x: 50 ≤ x ≤ 60 gives 5%; 60 < x ≤ 100 gives 10%; 100 < x ≤ 150 gives 15%; above 150 in 100 throws gives 50%."),
 "DILR::LR::Games_and_Tournaments",
 steps(("Method", p("Each question fixes some throws; push the rest to the extreme the question wants, then read the slab."))) +
 final("Five values: +4, +3, 0, −1, −2."),
 p("Score ranges overlap at 60: 60 still gets only 5%."),
 p("<b>Scoring sets:</b> max/min one variable at a time."))
P.dq(6, T(6), [], "TITA", "103", "Medium", "b blue, g green, g > b.",
 steps(("Score", p("3b − g ≥ 101 with g ≥ b + 1: 2b − 1 ≥ 101, b ≥ 51.")), ("Least N", p("b = 51, g = 52: score 101, N = 103."))) + final("103"))
P.dq(7, T(7), O(7), "MCQ", "3", "Medium", "Only throws 4, 8, …, 60 score.",
 steps(("Scoring throws", p("15 throws, all positive (+3 or +4); the 12th, 24th, … 60th are red: 5 × 4 = 20.")), ("Range", p("20 + 10 × 3 = 50 to 20 + 10 × 4 = 60: always 5%."))) + final("Option 3"),
 [("1", "Too high."), ("2", "60 isn’t above 60."), ("4", "At least 50.")])
P.dq(9, T(9), [], "TITA", "53", "Easy", "12 throws add at most 48.", steps(("Need", p("s + 48 > 100 with 50 ≤ s ≤ 60: s ≥ 53."))) + final("53"))
P.dq(10, T(10), O(10), "MCQ", "4", "Medium", "Four distinct values sum to at least 0.",
 steps(("Window", p("Smallest four distinct: −2, −1, 0, 3 = 0.")), ("15 throws", p("Repeat it three times (0) and end −2, −1, 0: −3."))) + final("Option 4"), [("1", "Breaks distinctness."), ("2", "Breaks distinctness."), ("3", "Breaks distinctness.")])

P.dilr_set(3, "Set 3 — Nine people at a square table", DIR,
 p("A square table has 3 equally spaced chairs per side. Nine people sit facing the centre: one side has 3 people, the others 2 (one empty chair each). Every side’s total weight is the same, and all nine weights are distinct multiples of 5 above 10 kg.") +
 "<ol type=\"i\"><li>Deepak (30 kg) is on the three-person side and faces Ekta (75 kg).</li>"
 "<li>The person on the third chair to Ekta’s right weighs 80 kg; both chairs beside that person are empty.</li>"
 "<li>Geeta (55 kg) sits on the fourth chair to the left of Abhi, who shares a side with the 80 kg person.</li>"
 "<li>Babli (85 kg, the heaviest) and Chaman share a side.</li><li>Farha and Indra share a side.</li>"
 "<li>The middle chair of the side opposite Huma’s is empty.</li></ol>",
 "DILR::LR::Puzzles",
 steps(("Opposite sides", p("Deepak’s full side faces Ekta’s side, corner to corner.")),
       ("80 kg", p("Three chairs right of Ekta is a corner of the next side; both chairs beside it are empty, so that side’s middle is empty and Ekta’s other corner is empty. This person is Huma (80 kg), and Abhi takes the far corner of Huma’s side.")),
       ("Geeta", p("Four chairs left of Abhi is the middle of Ekta’s side: Geeta. So Ekta’s side is Ekta + Geeta = 130 kg, and every side totals 130.")),
       ("Pairs", p("Abhi = 50. Either Babli and Chaman sit with Deepak (Chaman 15; Farha + Indra = 130 on the last side) or Farha and Indra do (Farha + Indra = 100; Chaman 45 beside Babli).")),
       ("Count", p("2 choices of pair beside Deepak × 2 orders of that pair × 2 orders of the other pair = 8 arrangements (turning the table doesn’t count as new)."))) +
 final("Each side sums to 130 kg."),
 p("Ekta’s side fixes the common total: 75 + 55."),
 p("<b>Square-table sets:</b> facing pairs sit on opposite sides, mirrored."))
P.dq(11, T(11), O(11), "MCQ", "1", "Medium", "Chaman 15 or 45.", steps(("Read", p("15 is listed."))) + final("Option 1"), [("2", "Not possible."), ("3", "Not possible."), ("4", "Geeta’s weight.")])
P.dq(12, T(12), O(12), "MCQ", "4", "Hard", "Ekta’s side holds only Ekta and Geeta.", steps(("Check", p("Second chair to Ekta’s left is the empty middle of the neighbouring side, so nobody sits there."))) + final("Option 4"), [("1", "Possible."), ("2", "Possible."), ("3", "Possible.")])
P.dq(13, T(13), O(13), "MCQ", "4", "Medium", "Farha + Indra = 130 or 100.",
 steps(("Values", p("Indra can be 35, 40, 60, 65 or 70 (avoiding weights already used). 45 would need a 55 or 85 partner, both taken."))) + final("Option 4"), [("1", "Possible."), ("2", "Possible."), ("3", "Possible.")])
P.dq(14, T(14), [], "TITA", "8", "Hard", "2 × 2 × 2.", steps(("Count", p("8 arrangements up to turning the table."))) + final("8"))
P.dq(15, T(15), [], "TITA", "115", "Hard", "Adjacent occupied chairs.", steps(("Max", p("When Farha and Indra sit with Deepak and Babli takes the corner next to Ekta: 85 + 75 = 160.")), ("Min", p("When Chaman (15) sits beside Deepak (30): 45.")), ("Difference", p("115."))) + final("115"))

P.dilr_set(4, "Set 4 — A production network", DIR,
 p("Making one unit of H follows the network below (minutes on each step). A product is ready only after its slowest incoming path is done.") + _net(),
 "DILR::LR::Scheduling",
 steps(("Longest path", p("A-B-C-D-G-H: 6 + 8 + 5 + 9 + 6 = 34 minutes. Others: A-B-C-F-H 29, A-B-C-E-G-H 32.")), ("Shortest", p("A-C-F-H: 22."))) +
 final("One unit takes 34 minutes."),
 p("C needs B, so the route into C is 6 + 8 = 14, not 7."),
 p("<b>Critical path:</b> the longest chain sets the time."))
P.dq(16, T(16), O(16), "MCQ", "3", "Easy", "One after another.", steps(("Time", p("25 × 34 = 850 minutes = 14 h 10 min."))) + final("Option 3"), [("1", "Slip."), ("2", "Slip."), ("4", "Slip.")])
P.dq(18, T(18), O(18), "MCQ", "1", "Medium", "Recompute the paths.",
 steps(("New", p("A-B-C-D-G-H: 6 + 8 + 5 + 9 + 8 = 36 (B-D is now 6, still not critical). A-B-C-F-H: 14 + 5 + 14 = 33.")), ("Change", p("36 vs 34: +5.9%."))) + final("Option 1"),
 [("2", "Sign."), ("3", "Slip."), ("4", "Slip.")])
P.dq(20, T(20), O(20), "MCQ", "2", "Medium", "Price stays at 1.25 × 34.",
 steps(("Profit", p("42.5 ÷ 22 = 1.932: 93.18%."))) + final("Option 2"), [("1", "Slip."), ("3", "Slip."), ("4", "Slip.")])
