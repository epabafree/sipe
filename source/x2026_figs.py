# -*- coding: utf-8 -*-
"""Figures for XAT 2026, written into media/ when imported."""
import math
import charts
from charts import _t
INK, MUT = "#111827", "#6b7280"

# ---- QA 23–25: sunburst of employees (location > department > rank > gender); areas follow head-counts ----
TREE = [("MUMBAI", "#f2994a", [("IT", [("Mid", [("M", 22), ("F", 15)]), ("Junior", [("M", 25), ("F", "w", 10)]), ("Senior", [("M", 14), ("F", 8)])]),
                               ("Sales", [("Junior", [("M", 30), ("F", "v", 25)]), ("Senior", [("M", 12), ("F", 10)])]),
                               ("HR", [("Junior", [("M", 15), ("F", "u", 20)]), ("Mid", [("F", 18), ("M", 12)])])]),
        ("BENGALURU", "#d9919a", [("Finance", [("Mid", [("F", 22), ("M", 20)]), ("Junior", [("M", 18), ("F", "z", 15)])]),
                                  ("IT", [("Junior", [("M", 16), ("F", "y", 14)]), ("Senior", [("F", 12), ("M", 10)])]),
                                  ("Sales", [("Executive", [("M", 8), ("F", 6)])])]),
        ("HYDERABAD", "#4aa3c2", [("Finance", [("Mid", [("F", 13), ("M", 11)]), ("Senior", [("M", 9), ("F", 7)])]),
                                  ("HR", [("Junior", [("F", "x", 12), ("M", 10)]), ("Senior", [("F", 9), ("M", 6)])])])]

def _val(leaf): return leaf[-1]
def _sum(node):
    if isinstance(node[1], list): return sum(_sum(c) for c in node[1])
    return _val(node)

def _sunburst():
    W, H = 360, 372; cx, cy = 180, 194
    R = [34, 62, 96, 128, 172]
    tot = sum(sum(_sum(d) for d in loc[2]) for loc in TREE)
    b = ""
    def arc(r0, r1, a0, a1, fill):
        p = lambda r, a: (cx + r * math.sin(a), cy - r * math.cos(a))
        x0, y0 = p(r1, a0); x1, y1 = p(r1, a1); x2, y2 = p(r0, a1); x3, y3 = p(r0, a0)
        lg = 1 if a1 - a0 > math.pi else 0
        return (f'<path d="M{x0:.1f},{y0:.1f} A{r1},{r1} 0 {lg} 1 {x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f} '
                f'A{r0},{r0} 0 {lg} 0 {x3:.1f},{y3:.1f} Z" fill="{fill}" stroke="#fff" stroke-width="1.2"/>')
    SHORT = {"Executive": "Exec.", "Senior": "Sr.", "Junior": "Jr.", "Finance": "Fin."}
    def label(r, a0, a1, s, size, col=INK, radial=False, bold=False, thick=32):
        a = (a0 + a1) / 2; x, y = cx + r * math.sin(a), cy - r * math.cos(a)
        need = len(s) * size * 0.56
        if not radial and need > (a1 - a0) * r * 0.92:
            radial = True
        if radial and need > thick - 4 and s in SHORT: s = SHORT[s]
        deg = math.degrees(a)
        if radial: rot = deg - 90 if deg < 180 else deg + 90
        else: rot = deg if (deg < 90 or deg > 270) else deg - 180
        return _t(x, y + size * 0.35, s, size, col=col, bold=bold, extra=f' transform="rotate({rot:.1f} {x:.1f} {y:.1f})"')
    a = 0.0
    for loc, col, deps in TREE:
        n = sum(_sum(d) for d in deps); a1 = a + 2 * math.pi * n / tot
        b += arc(R[0], R[1], a, a1, col) + label((R[0] + R[1]) / 2, a, a1, loc, 8, bold=True)
        ad = a
        for dep, ranks in deps:
            nd = sum(_val(g) for _, gs in ranks for g in gs); ad1 = ad + 2 * math.pi * nd / tot
            b += arc(R[1], R[2], ad, ad1, col) + label((R[1] + R[2]) / 2, ad, ad1, dep, 10, thick=R[2] - R[1])
            ar = ad
            for rank, gs in ranks:
                nr = sum(_val(g) for g in gs); ar1 = ar + 2 * math.pi * nr / tot
                b += arc(R[2], R[3], ar, ar1, col) + label((R[2] + R[3]) / 2, ar, ar1, rank, 9, thick=R[3] - R[2])
                ag = ar
                for g in gs:
                    ng = _val(g); ag1 = ag + 2 * math.pi * ng / tot
                    txt = f"{g[0]}; {g[1]}" if len(g) == 3 else f"{g[0]}; {g[1]}"
                    hidden = len(g) == 3
                    b += arc(R[3], R[4], ag, ag1, col) + label((R[3] + R[4]) / 2, ag, ag1, txt, 9, col="#7a2e00" if hidden else INK, radial=True, bold=hidden)
                    ag = ag1
                ar = ar1
            ad = ad1
        a = a1
    b = _t(cx, 13, "Employee distribution", 12, bold=True) + b
    return charts.raw("sipe_XAT2026_XQA_23", W, H, b,
                      "Sunburst chart with four rings: location, department, rank and gender (M or F with a count). Mumbai: IT (Mid M22 F15; Junior M25 F w; Senior M14 F8), Sales (Junior M30 F v; Senior M12 F10), HR (Junior M15 F u; Mid F18 M12). Bengaluru: Finance (Mid F22 M20; Junior M18 F z), IT (Junior M16 F y; Senior F12 M10), Sales (Executive M8 F6). Hyderabad: Finance (Mid F13 M11; Senior M9 F7), HR (Junior F x M10; Senior F9 M6). Each slice's angle is proportional to its head-count.")
SUNBURST = _sunburst()


# ---- QA 19: the lamp structure ----
def _lamp():
    k, ox, oy = 240, 60, 20          # 1 m = 240 px; AB = 0.5 m
    X = lambda x: ox + k * x; Y = lambda y: oy + k * (0.75 - y)
    P = (0.25, 0.75); A = (0, 0); B = (0.5, 0); C = (0.5, 0.5); D = (0, 0.5); F = (1 / 6, 0.5); E = (1 / 3, 0.5)
    ln = lambda p, q, w=2.2: f'<line x1="{X(p[0]):.1f}" y1="{Y(p[1]):.1f}" x2="{X(q[0]):.1f}" y2="{Y(q[1]):.1f}" stroke="{INK}" stroke-width="{w}"/>'
    b = ln(A, B) + ln(B, C) + ln(C, D) + ln(D, A) + ln(P, A) + ln(P, B)
    for n, p, dx, dy in (("P", P, 0, -8), ("A", A, -10, 14), ("B", B, 10, 14), ("C", C, 12, 4), ("D", D, -12, 4), ("F", F, -4, -8), ("E", E, 6, -8)):
        b += f'<circle cx="{X(p[0]):.1f}" cy="{Y(p[1]):.1f}" r="2.6" fill="{INK}"/>' + _t(X(p[0]) + dx, Y(p[1]) + dy, n, 13, bold=True)
    b += _t(X(0.25), Y(0) + 16, "0.5 m", 11, col=MUT)
    b += _t(X(1 / 12), Y(0.5) + 15, "⅙", 11, col=MUT) + _t(X(0.25), Y(0.5) + 15, "⅙", 11, col=MUT) + _t(X(5 / 12), Y(0.5) + 15, "⅙", 11, col=MUT)
    return charts.raw("sipe_XAT2026_XQA_19", 240, 220, b,
                      "Square ABCD with AB at the bottom and CD at the top. Lines from A and B rise to a point P above the square, crossing CD at F and E, which split DC into three equal parts.")
LAMP = _lamp()


# ---- QA 15: square between two touching circles ----
def _sq():
    k, ox, oy = 14, 20, 20
    X = lambda x: ox + k * (x + 10); Y = lambda y: oy + k * (11 - y)
    b = f'<line x1="{X(-10.5):.1f}" y1="{Y(0):.1f}" x2="{X(10.5):.1f}" y2="{Y(0):.1f}" stroke="{INK}" stroke-width="1.8"/>'
    for c in (-5, 5):
        b += f'<circle cx="{X(c):.1f}" cy="{Y(5):.1f}" r="{5 * k}" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    b += f'<rect x="{X(-1):.1f}" y="{Y(2):.1f}" width="{2 * k}" height="{2 * k}" fill="#dbeafe" stroke="#2563eb" stroke-width="1.6"/>'
    for n, (x, y), dx, dy in (("Q", (-5, 0), 0, 14), ("R", (5, 0), 0, 14), ("P", (0, 5), 11, -4), ("A", (-1, 0), -6, 14), ("B", (1, 0), 6, 14), ("D", (-1, 2), -10, -2), ("C", (1, 2), 10, -2)):
        b += f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="2.3" fill="{INK}"/>' + _t(X(x) + dx, Y(y) + dy, n, 12, bold=True)
    return charts.raw("sipe_XAT2026_XQA_15", 320, 200, b,
                      "Two equal circles touching at P and resting on a common tangent line at Q and R. A small square ABCD sits on the tangent between them, its top corners D and C touching the circles.")
SQ = _sq()
