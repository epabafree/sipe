# -*- coding: utf-8 -*-
"""Figures for XAT 2025, written into media/ when imported."""
import charts
from charts import _t
INK, MUT, GRID = "#111827", "#6b7280", "#d1d5db"
FEM, MAL = "#ea580c", "#0891b2"

# ---- QA 20–22: dumbbell plots of average monthly income by city (Rs '000, 2025 prices) ----
INC = {2005: {"A": (27.5, 40), "B": (22.5, 40), "C": (25, 35), "D": (22.5, 32.5), "E": (20, 32.5),
              "F": (17.5, 32.5), "G": (30, 32.5), "H": (20, 35), "I": (20, 30), "J": (22.5, 30)},
       2015: {"A": (25, 32.5), "B": (22.5, 32.5), "C": (22.5, 30), "D": (20, 27.5), "E": (25, 32.5),
              "F": (22.5, 32.5), "G": (27.5, 32.5), "H": (25, 32.5), "I": (22.5, 32.5), "J": (22.5, 27.5)}}


def _dumbbell():
    W, left, right = 360, 34, 14
    lo, hi = 15, 42.5
    pw = W - left - right
    X = lambda v: left + pw * (v - lo) / (hi - lo)
    rowh, top0, ph_gap = 22, 26, 60
    ph = rowh * 10
    b, y0 = "", 0
    for yr in (2005, 2015):
        top = y0 + top0
        b += _t(left, y0 + 16, str(yr), 13, "start", bold=True)
        v = lo
        while v <= hi + 1e-9:
            major = abs(v * 2 % 5) < 1e-9 and abs(v % 5) < 1e-9
            b += f'<line x1="{X(v):.1f}" y1="{top}" x2="{X(v):.1f}" y2="{top + ph}" stroke="{GRID}" stroke-width="{1 if major else 0.6}"/>'
            if major: b += _t(X(v), top + ph + 14, f"{v:g}", 10, col=MUT)
            v += 2.5
        b += f'<rect x="{left}" y="{top}" width="{pw}" height="{ph}" fill="none" stroke="{INK}" stroke-width="1"/>'
        for i, c in enumerate("ABCDEFGHIJ"):
            y = top + rowh * (i + 0.5)
            f, m = INC[yr][c]
            b += _t(left - 10, y + 4, c, 11, bold=True)
            b += f'<line x1="{X(f):.1f}" y1="{y:.1f}" x2="{X(m):.1f}" y2="{y:.1f}" stroke="{INK}" stroke-width="1.6"/>'
            b += f'<circle cx="{X(f):.1f}" cy="{y:.1f}" r="4.2" fill="{FEM}"/><circle cx="{X(m):.1f}" cy="{y:.1f}" r="4.2" fill="{MAL}"/>'
        y0 = top + ph + ph_gap - top0 + 6
    H = y0 + 34
    b += _t(W / 2, H - 46, "Average monthly income (Rs ’000, in 2025 prices)", 11, col=MUT)
    b += (f'<circle cx="{W / 2 - 70}" cy="{H - 18}" r="5" fill="{FEM}"/>' + _t(W / 2 - 60, H - 14, "Female", 11, "start")
          + f'<circle cx="{W / 2 + 20}" cy="{H - 18}" r="5" fill="{MAL}"/>' + _t(W / 2 + 30, H - 14, "Male", 11, "start"))
    alt = "Two dumbbell plots, 2005 and 2015, of average monthly income in Rs thousand for cities A to J. " + " ".join(
        f"{yr}: " + "; ".join(f"{c} female {INC[yr][c][0]}, male {INC[yr][c][1]}" for c in "ABCDEFGHIJ") + "." for yr in (2005, 2015))
    return charts.raw("sipe_XAT2025_XQA_20", W, H, b, alt)


DUMBBELL = _dumbbell()


# ---- QA 23–25: road network (M–O–G straight, M–L–W west to east, L–O and W–G south to north) ----
TOWN = {"M": "Meereen", "L": "Lannisport", "W": "Winterfell", "O": "Oldtown", "G": "Gulltown"}
POS = {"M": (0, 0), "L": (80, 0), "W": (120, 0), "O": (80, 60), "G": (120, 90)}   # km, used only to draw to scale


def _roads():
    k, ox, oy = 2.2, 34, 230
    X = lambda p: ox + k * p[0]; Y = lambda p: oy - k * p[1]
    ln = lambda a, c: f'<line x1="{X(POS[a]):.1f}" y1="{Y(POS[a]):.1f}" x2="{X(POS[c]):.1f}" y2="{Y(POS[c]):.1f}" stroke="{INK}" stroke-width="2"/>'
    b = ln("M", "W") + ln("M", "G") + ln("L", "O") + ln("W", "G")
    for n, (dx, dy, anc) in {"M": (-4, 18, "start"), "L": (0, 18, "middle"), "W": (6, 18, "middle"), "O": (-8, -8, "end"), "G": (-6, -8, "end")}.items():
        b += f'<circle cx="{X(POS[n]):.1f}" cy="{Y(POS[n]):.1f}" r="3.2" fill="{INK}"/>' + _t(X(POS[n]) + dx, Y(POS[n]) + dy, TOWN[n], 12, anc, bold=True)
    sp = lambda x, y, s, anc="middle": _t(x, y, s, 11, anc, col="#b91c1c", bold=True)
    b += sp(X((40, 30)) - 14, Y((40, 30)) - 4, "100 km/h", "end")
    b += sp(X((100, 75)) - 12, Y((100, 75)) - 6, "25 km/h", "end")
    b += sp(X((40, 0)), Y((40, 0)) - 6, "120 km/h")
    b += sp(X((100, 0)), Y((100, 0)) - 6, "120 km/h")
    b += sp(X((80, 30)) + 5, Y((80, 30)) + 4, "20 km/h", "start")
    b += sp(X((120, 45)) + 5, Y((120, 45)) + 4, "120 km/h", "start")
    cx, cy = 54, 36
    b += (f'<line x1="{cx}" y1="{cy - 20}" x2="{cx}" y2="{cy + 20}" stroke="{MUT}" stroke-width="1.4"/>'
          f'<line x1="{cx - 20}" y1="{cy}" x2="{cx + 20}" y2="{cy}" stroke="{MUT}" stroke-width="1.4"/>'
          + _t(cx, cy - 24, "N", 11, col=MUT, bold=True) + _t(cx, cy + 33, "S", 11, col=MUT, bold=True)
          + _t(cx - 27, cy + 4, "W", 11, col=MUT, bold=True) + _t(cx + 27, cy + 4, "E", 11, col=MUT, bold=True))
    return charts.raw("sipe_XAT2025_XQA_23", 360, 256, b,
                      "Road network. A straight west–east road runs from Meereen through Lannisport to Winterfell, both stretches 120 km/h. "
                      "A straight road runs from Meereen north-east through Oldtown (100 km/h) to Gulltown (25 km/h). "
                      "A south–north road joins Lannisport to Oldtown at 20 km/h, and another joins Winterfell to Gulltown at 120 km/h.")


ROADS = _roads()
