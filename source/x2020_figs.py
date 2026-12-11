# -*- coding: utf-8 -*-
"""Figures for XAT 2020, written into media/ when imported."""
import math
import charts
from charts import _t
INK, MUT, GRID = "#111827", "#6b7280", "#e5e7eb"


def _circle_rect():
    # circle radius 12 centred at O; chord AB (60° at O) on the right; rectangle ABCD to the right of AB (figure only, not to scale of Q)
    k, cx, cy = 7.5, 130, 130
    r = 12
    xab = cx + k * r * math.cos(math.radians(30))
    ya, yb = cy - k * 6, cy + k * 6
    w = k * 13
    b = f'<circle cx="{cx}" cy="{cy}" r="{k * r}" fill="none" stroke="{INK}" stroke-width="1.8"/>'
    b += f'<polyline points="{xab:.1f},{ya:.1f} {xab + w:.1f},{ya:.1f} {xab + w:.1f},{yb:.1f} {xab:.1f},{yb:.1f}" fill="none" stroke="{INK}" stroke-width="1.8"/>'
    b += f'<line x1="{xab:.1f}" y1="{ya:.1f}" x2="{xab:.1f}" y2="{yb:.1f}" stroke="{INK}" stroke-width="1.8"/>'
    b += _t(cx, cy + 5, "O", 14, bold=True) + _t(xab - 2, ya - 6, "A", 13, bold=True) + _t(xab - 2, yb + 16, "B", 13, bold=True)
    b += _t(xab + w + 2, ya - 6, "D", 13, bold=True) + _t(xab + w + 2, yb + 16, "C", 13, bold=True)
    return charts.raw("sipe_XAT2020_XQA_55", 360, 260, b,
                      "A circle with centre O. AB is a vertical chord on the right side of the circle. Rectangle ABCD lies to the right of AB, with D to the right of A and C to the right of B.")


CIRCLE = _circle_rect()

SHARE = {"A": (17, 53, 30), "B": (5, 60, 35), "C": (3, 72, 25), "D": (1, 79, 20), "E": (5, 75, 20), "F": (10, 48, 42), "G": (6, 71, 23), "H": (3, 78, 19), "I": (1, 69, 30)}


def _sectors():
    W, H, L, R, T, B = 360, 300, 36, 8, 12, 62
    cw = (W - L - R) / 9
    Y = lambda v: T + (H - T - B) * (100 - v) / 100
    b = ""
    for v in range(0, 101, 20):
        b += f'<line x1="{L}" y1="{Y(v):.1f}" x2="{W - R}" y2="{Y(v):.1f}" stroke="{GRID}"/>' + _t(L - 4, Y(v) + 4, f"{v}%", 9, "end", col=MUT)
    cols = ("#3b82f6", "#f97316", "#9ca3af")
    for i, (n, (a, s, ind)) in enumerate(SHARE.items()):
        x = L + cw * i + 4
        base = 0
        for val, c in zip((a, s, ind), cols):
            b += f'<rect x="{x:.1f}" y="{Y(base + val):.1f}" width="{cw - 8:.1f}" height="{Y(base) - Y(base + val):.1f}" fill="{c}"/>'
            if val >= 3: b += _t(x + (cw - 8) / 2, Y(base + val / 2) + 3.5, str(val), 8.5, col="#fff" if c != "#9ca3af" else INK, bold=True)
            base += val
        if a < 3: b += _t(x + (cw - 8) / 2, Y(0) - 3, str(a), 8, col=INK, bold=True)
        b += _t(x + (cw - 8) / 2, H - B + 14, n, 11, bold=True)
    b += _t(W / 2, H - B + 30, "Nation", 10, col=MUT)
    for k, (lab, c) in enumerate(zip(("Agriculture", "Services", "Industry"), cols)):
        x0 = 30 + k * 110
        b += f'<rect x="{x0}" y="{H - 18}" width="12" height="12" fill="{c}"/>' + _t(x0 + 17, H - 8, lab, 10.5, "start")
    alt = "Stacked bars of each nation's GDP share by sector (agriculture, services, industry, in percent): " + "; ".join(
        f"Nation {n}: {a}, {s}, {i}" for n, (a, s, i) in SHARE.items()) + "."
    return charts.raw("sipe_XAT2020_XQA_73", W, H, b, alt)


SECTORS = _sectors()
