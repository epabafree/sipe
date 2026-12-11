# -*- coding: utf-8 -*-
"""Figures for XAT 2019, written into media/ when imported."""
import math
import charts
from charts import _t
INK, MUT, GRID = "#111827", "#6b7280", "#e5e7eb"
P = lambda pts: " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)


def _trap():
    A, B, C, D = (30, 150), (300, 150), (230, 40), (110, 40)
    b = f'<polygon points="{P([A, B, C, D])}" fill="none" stroke="{INK}" stroke-width="2"/><line x1="{A[0]}" y1="{A[1]}" x2="{C[0]}" y2="{C[1]}" stroke="{INK}" stroke-width="1.6"/>'
    for n, (x, y), dx, dy in (("A", A, -6, 18), ("B", B, 8, 18), ("C", C, 6, -6), ("D", D, -10, -6)):
        b += _t(x + dx, y + dy, n, 14, bold=True)
    return charts.raw("sipe_XAT2019_XQA_60", 340, 180, b, "Trapezium ABCD with AB at the bottom parallel to the shorter top side DC, and the diagonal AC drawn.")


def _squares():
    s, c = 70.0, (170, 165)
    A, B, C, D = (c[0] - s, c[1]), (c[0], c[1] + s), (c[0] + s, c[1]), (c[0], c[1] - s)
    h = s * math.sqrt(2) * math.sqrt(3) / 2   # height of equilateral triangle on side s√2
    k = (s * math.sqrt(2) / 2 + h) / math.sqrt(2)
    E, F, G, H = (c[0] - k, c[1] + k), (c[0] + k, c[1] + k), (c[0] + k, c[1] - k), (c[0] - k, c[1] - k)
    b = f'<polygon points="{P([E, F, G, H])}" fill="none" stroke="{INK}" stroke-width="2"/><polygon points="{P([A, B, C, D])}" fill="none" stroke="{INK}" stroke-width="2"/>'
    for p1, p2, q in ((A, B, E), (B, C, F), (C, D, G), (D, A, H)):
        b += f'<polyline points="{P([p1, q, p2])}" fill="none" stroke="{INK}" stroke-width="1.4"/>'
    for n, (x, y), dx, dy in (("A", A, -14, 4), ("B", B, 0, 18), ("C", C, 14, 4), ("D", D, 0, -8), ("E", E, -12, 14), ("F", F, 12, 14), ("G", G, 12, -6), ("H", H, -12, -6)):
        b += _t(x + dx, y + dy, n, 13, bold=True)
    return charts.raw("sipe_XAT2019_XQA_61", 340, 330, b,
                      "A small square ABCD, tilted 45°, sits inside a larger square EFGH. Equilateral triangles ABE, BCF, CDG and DAH are drawn outward on the sides of ABCD, their outer vertices at the corners of EFGH.")


def _tri():
    k, O = 45, (60, 230)
    A, B = (O[0] + 3 * k, O[1]), (O[0] + 3 * k, O[1] - k)
    Pp, Q = (O[0], O[1] - 2 * k * 1.0 - 60), (O[0] + k * 0.8, O[1] - 2 * k * 1.0 - 60)
    b = f'<polygon points="{P([O, A, B])}" fill="none" stroke="{INK}" stroke-width="2"/><polygon points="{P([O, Pp, Q])}" fill="none" stroke="{INK}" stroke-width="2"/>'
    b += f'<polyline points="{A[0] - 10},{A[1]} {A[0] - 10},{A[1] - 10} {A[0]},{A[1] - 10}" fill="none" stroke="{INK}"/>'
    b += f'<polyline points="{Pp[0]},{Pp[1] + 10} {Pp[0] + 10},{Pp[1] + 10} {Pp[0] + 10},{Pp[1]}" fill="none" stroke="{INK}"/>'
    for n, (x, y), dx, dy in (("O", O, -10, 14), ("A", A, 8, 14), ("B", B, 8, -4), ("P", Pp, -10, -4), ("Q", Q, 8, -4)):
        b += _t(x + dx, y + dy, n, 13, bold=True)
    b += _t((O[0] + A[0]) / 2, O[1] + 18, "3", 12) + _t(A[0] + 12, (A[1] + B[1]) / 2 + 4, "1", 12) + _t(O[0] - 12, (O[1] + Pp[1]) / 2, "2", 12) + _t((Pp[0] + Q[0]) / 2, Pp[1] - 6, "1", 12)
    return charts.raw("sipe_XAT2019_XQA_63", 300, 260, b,
                      "Two right triangles sharing vertex O (not to scale). Triangle OAB has the right angle at A, OA = 3 and AB = 1. Triangle OPQ has the right angle at P, OP = 2 and PQ = 1. AB is parallel to OP.")


TRAP, SQUARES, TRI = _trap(), _squares(), _tri()

MAJOR = [("History", 10, "#60a5fa"), ("Economics", 12, "#f97316"), ("Chemistry", 14, "#9ca3af"), ("Mathematics", 16, "#eab308"),
         ("Physics", 18, "#3b82f6"), ("Engineering", 20, "#22c55e"), ("Others", 10, "#1e3a8a")]


def _pie():
    W, H, cx, cy, r = 360, 290, 180, 145, 105
    b, a0 = "", -90.0
    for n, v, c in MAJOR:
        a1 = a0 + 3.6 * v
        x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
        x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
        b += f'<path d="M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 0 1 {x1:.1f},{y1:.1f} Z" fill="{c}" stroke="#fff" stroke-width="2"/>'
        am = math.radians((a0 + a1) / 2)
        lx, ly = cx + (r + 16) * math.cos(am), cy + (r + 16) * math.sin(am)
        b += _t(lx, ly, n, 10, "start" if lx > cx + 5 else "end" if lx < cx - 5 else "middle", bold=True) + _t(lx, ly + 12, f"{v}%", 10, "start" if lx > cx + 5 else "end" if lx < cx - 5 else "middle", col=MUT)
        a0 = a1
    return charts.raw("sipe_XAT2019_XQA_69a", W, H, b, "Pie chart of students by major: " + ", ".join(f"{n} {v}%" for n, v, c in MAJOR) + ".")


PHYS = [("Delhi", 18), ("Mumbai", 36), ("Kolkata", 80), ("Chennai", 40), ("Hyderabad", 23), ("Others", 28)]


def _bars():
    W, H, L, R, T, B = 360, 240, 34, 8, 26, 36
    cw = (W - L - R) / 6
    Y = lambda v: T + (H - T - B) * (90 - v) / 90
    b = _t(W / 2, 16, "Location of physics majors", 12, bold=True)
    for v in range(0, 91, 10):
        b += f'<line x1="{L}" y1="{Y(v):.1f}" x2="{W - R}" y2="{Y(v):.1f}" stroke="{GRID}"/>' + _t(L - 4, Y(v) + 4, str(v), 9.5, "end", col=MUT)
    for i, (n, v) in enumerate(PHYS):
        x = L + cw * i + 10
        b += f'<rect x="{x:.1f}" y="{Y(v):.1f}" width="{cw - 20:.1f}" height="{Y(0) - Y(v):.1f}" fill="#3b82f6"/>' + _t(x + (cw - 20) / 2, Y(v) - 4, str(v), 10, bold=True)
        b += _t(x + (cw - 20) / 2, H - B + 14, n, 9.5, col=MUT)
    return charts.raw("sipe_XAT2019_XQA_69b", W, H, b, "Bar chart of physics majors by location: " + ", ".join(f"{n} {v}" for n, v in PHYS) + ".")


PIE, BARS = _pie(), _bars()
