# -*- coding: utf-8 -*-
"""Figures for XAT 2023 (QA 71–73: well-being graphs), written into media/ when imported.
Values are read off the printed graphs; they are approximate, as in the original."""
import math
import charts
from charts import _t
INK, MUT, GRID = "#111827", "#6b7280", "#e5e7eb"
ISL = ["Roviana", "Gizo", "Niijhum Dwip", "Chittagong"]
COL = ["#34d399", "#14b8a6", "#155e75", "#111827"]

# ---- Graph 1: GDP per capita vs satisfaction with life ----
NAMED = [("Afghanistan", 1500, 2.7), ("India", 7000, 3.8), ("Bangladesh", 4500, 4.5), ("Botswana", 17000, 3.5), ("Iran", 20000, 4.3),
         ("Costa Rica", 17000, 7.1), ("Japan", 42000, 5.8), ("Saudi Arabia", 55000, 6.35), ("Finland", 48000, 7.85), ("Denmark", 55000, 7.65),
         ("United States", 62000, 6.9)]
CLOUD = [(1200, 3.3), (1500, 3.6), (2000, 4.2), (2500, 4.9), (3000, 5.2), (3000, 4.0), (3500, 5.8), (4000, 4.7), (5000, 5.1), (6000, 5.9), (7000, 5.0),
         (8000, 5.4), (9000, 4.6), (10000, 5.6), (11000, 6.0), (12000, 5.3), (13000, 6.3), (14000, 5.0), (15000, 5.8), (16000, 6.1), (18000, 5.5),
         (20000, 6.5), (22000, 6.2), (24000, 6.4), (26000, 5.9), (28000, 6.6), (30000, 5.4), (32000, 6.0), (35000, 6.3), (38000, 6.9), (40000, 7.3),
         (42000, 6.7), (45000, 7.0), (48000, 7.2), (50000, 7.4), (52000, 7.0), (58000, 7.3), (66000, 7.5), (75000, 6.6), (83000, 7.0)]
ISLE = [("G", 8.3), ("R", 8.0), ("ND", 7.25), ("C", 6.35)]


def _g1():
    W, H, L, R, T, B = 360, 300, 40, 14, 22, 40
    X = lambda g: L + (W - L - R) * g / 90000
    Y = lambda s: T + (H - T - B) * (9 - s) / 7
    b = _t(W / 2, 14, "Graph 1", 12, bold=True)
    for s in range(2, 10):
        b += f'<line x1="{L}" y1="{Y(s):.1f}" x2="{W - R}" y2="{Y(s):.1f}" stroke="{GRID}"/>' + _t(L - 6, Y(s) + 4, str(s), 10, "end", col=MUT)
    for g in (0, 20000, 40000, 60000, 80000):
        b += _t(X(g), H - B + 14, f"{g:,}", 10, col=MUT)
    b += f'<rect x="{L}" y="{T}" width="{W - L - R}" height="{H - T - B}" fill="none" stroke="{INK}"/>'
    b += _t(W / 2, H - 6, "GDP per capita", 11, col=MUT)
    b += _t(W - R - 4, T + 14, "Islands: G Gizo, R Roviana,", 9, "end", col=MUT) + _t(W - R - 4, T + 26, "ND Niijhum Dwip, C Chittagong", 9, "end", col=MUT)
    b += _t(12, T + (H - T - B) / 2, "Satisfaction with life", 11, col=MUT, extra=f' transform="rotate(-90 12 {T + (H - T - B) / 2})"')
    pts = " ".join(f"{X(g):.1f},{Y(-1.23 + 0.72 * math.log(g)):.1f}" for g in range(1500, 90001, 1500))
    b += f'<polyline points="{pts}" fill="none" stroke="#ef4444" stroke-width="2"/>'
    for g, s in CLOUD:
        b += f'<circle cx="{X(g):.1f}" cy="{Y(s):.1f}" r="2.6" fill="#1e3a8a"/>'
    for n, g, s in NAMED:
        b += f'<circle cx="{X(g):.1f}" cy="{Y(s):.1f}" r="2.6" fill="#1e3a8a"/>' + _t(X(g) + 4, Y(s) + 3, n, 8.5, "start")
    for n, s in ISLE:
        b += f'<rect x="{X(0) + 3:.1f}" y="{Y(s) - 3:.1f}" width="6" height="6" fill="#0d9488"/>' + _t(X(0) + 13, Y(s) + 3, n, 9, "start", bold=True)
    return charts.raw("sipe_XAT2023_XQA_71a", W, H, b,
                      "Graph 1: scatter of countries' GDP per capita (0 to 90,000) against satisfaction with life (2 to 9). "
                      "Satisfaction rises steeply at low GDP and then flattens, following a logarithmic-looking red curve. "
                      "The four islands, at almost zero GDP, report high satisfaction: Gizo 8.3, Roviana 8.0, Niijhum Dwip 7.25, Chittagong 6.35.")


# ---- Graph 2: four measures across the islands ----
SAT = [(3, 10, 9.5), (3.5, 10, 9.5), (2.5, 10, 8), (2, 10, 6)]          # range and peak
AFF = [(0.25, 1, 0.7), (0.3, 1, 0.75), (-0.05, 0.8, 0.3), (-0.05, 0.95, 0.45)]
ESM = [(-15, 95), (-10, 100), (-30, 55), (-30, 55)]
MON = [(12, 30, 37, 50, 75), (37, 50, 60, 63, 75), (25, 63, 75, 88, 100), (62, 75, 80, 88, 100)]


def _g2():
    W, L, R, ph = 360, 44, 10, 92
    cw = (W - L - R) / 4
    cx = lambda i: L + cw * (i + 0.5)
    b, y = _t(W / 2, 14, "Graph 2", 12, bold=True), 26

    def panel(title, lo, hi, ticks, draw):
        nonlocal b, y
        b += _t(L, y + 12, title, 11, "start", bold=True)
        top = y + 18
        Y = lambda v: top + ph * (hi - v) / (hi - lo)
        for t in ticks:
            b += f'<line x1="{L}" y1="{Y(t):.1f}" x2="{W - R}" y2="{Y(t):.1f}" stroke="{GRID}"/>' + _t(L - 5, Y(t) + 4, f"{t:g}", 9, "end", col=MUT)
        b += f'<rect x="{L}" y="{top}" width="{W - L - R}" height="{ph}" fill="none" stroke="{MUT}"/>'
        for i in range(4): b += draw(i, Y)
        y = top + ph + 14

    panel("A. Satisfaction with life", 0, 10, (0, 2.5, 5, 7.5, 10), lambda i, Y:
          f'<line x1="{cx(i)}" y1="{Y(SAT[i][0]):.1f}" x2="{cx(i)}" y2="{Y(SAT[i][1]):.1f}" stroke="{COL[i]}" stroke-width="3"/>'
          f'<circle cx="{cx(i)}" cy="{Y(SAT[i][2]):.1f}" r="6" fill="{COL[i]}"/>')
    panel("B. Affect balance", -0.2, 1, (0, 0.4, 0.8), lambda i, Y:
          f'<line x1="{cx(i)}" y1="{Y(AFF[i][0]):.1f}" x2="{cx(i)}" y2="{Y(AFF[i][1]):.1f}" stroke="{MUT}" stroke-width="2"/>'
          f'<circle cx="{cx(i)}" cy="{Y(AFF[i][2]):.1f}" r="5.5" fill="{COL[i]}"/>')
    panel("C. Momentary affect (ESM)", -50, 100, (-50, 0, 50, 100), lambda i, Y:
          f'<rect x="{cx(i) - 14}" y="{Y(ESM[i][1]):.1f}" width="28" height="{Y(ESM[i][0]) - Y(ESM[i][1]):.1f}" fill="{COL[i]}"/>')
    panel("D. Index of monetization", 0, 100, (0, 20, 40, 60, 80, 100), lambda i, Y:
          f'<line x1="{cx(i)}" y1="{Y(MON[i][0]):.1f}" x2="{cx(i)}" y2="{Y(MON[i][4]):.1f}" stroke="{MUT}" stroke-dasharray="3 2"/>'
          f'<rect x="{cx(i) - 18}" y="{Y(MON[i][3]):.1f}" width="36" height="{Y(MON[i][1]) - Y(MON[i][3]):.1f}" fill="{COL[i]}"/>'
          f'<line x1="{cx(i) - 18}" y1="{Y(MON[i][2]):.1f}" x2="{cx(i) + 18}" y2="{Y(MON[i][2]):.1f}" stroke="#fff" stroke-width="2"/>')
    for i, n in enumerate(ISL):
        b += _t(cx(i), y + 12, n, 9.5, bold=True)
    H = y + 22
    alt = ("Graph 2, four panels across the islands Roviana, Gizo, Niijhum Dwip and Chittagong. "
           "A, satisfaction with life (0–10), peak and range: Roviana 9.5 (3–10), Gizo 9.5 (3.5–10), Niijhum Dwip 8 (2.5–10), Chittagong 6 (2–10). "
           "B, affect balance: Roviana 0.7, Gizo 0.75, Niijhum Dwip 0.3, Chittagong 0.45. "
           "C, momentary affect ranges: Roviana −15 to 95, Gizo −10 to 100, Niijhum Dwip −30 to 55, Chittagong −30 to 55. "
           "D, index of monetization box plots (min, quartiles, median, max): Roviana 12–75 (box 30–50, median 37), Gizo 37–75 (box 50–63, median 60), "
           "Niijhum Dwip 25–100 (box 63–88, median 75), Chittagong 62–100 (box 75–88, median 80).")
    return charts.raw("sipe_XAT2023_XQA_71b", W, H, b, alt)


# ---- Graph 3: thirteen activities per island (radar) ----
AX = ["basic needs", "life", "harmony", "pleasant activity", "nature", "subsistence", "fishing", "economic", "work", "family", "social", "individual", "religion"]
RAD = {"Roviana":      [1, 1, 1.5, 4.5, 1, 1.5, 2, 1, 1, 1.5, 1.5, 1, 1],
       "Gizo":         [1, 1, 1.5, 3.5, 1.5, 1.5, 2, 1.5, 1, 1.5, 1.5, 1, 1],
       "Niijhum Dwip": [1.5, 1, 1, 1, 1, 1, 1.5, 1.5, 1.5, 3, 3.5, 1, 1],
       "Chittagong":   [1.5, 1, 1, 1.5, 1, 1, 1, 2, 1.5, 4, 3, 1, 1]}


def _g3():
    W, rr, ph = 360, 70, 215
    b = _t(W / 2, 14, "Graph 3", 12, bold=True)
    for k, n in enumerate(ISL):
        cx, cy = W / 2, 24 + ph * k + ph / 2 + 4
        ang = lambda j: -math.pi / 2 + 2 * math.pi * j / 13
        pt = lambda j, v: (cx + rr * v / 5 * math.cos(ang(j)), cy + rr * v / 5 * math.sin(ang(j)))
        b += _t(14, cy - ph / 2 + 18, n, 12, "start", bold=True)
        for ring in range(1, 6):
            b += '<polygon points="' + " ".join("%.1f,%.1f" % pt(j, ring) for j in range(13)) + f'" fill="none" stroke="{GRID}"/>'
        for j, a in enumerate(AX):
            x, y = pt(j, 5)
            b += f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{GRID}"/>'
            lx, ly = pt(j, 6.1)
            anc = "middle" if abs(lx - cx) < 8 else ("start" if lx > cx else "end")
            b += _t(lx, ly + 3, a, 9, anc, col=MUT)
        b += '<polygon points="' + " ".join("%.1f,%.1f" % pt(j, v) for j, v in enumerate(RAD[n])) + f'" fill="{COL[k]}" fill-opacity="0.85" stroke="{COL[k]}"/>'
    H = 24 + ph * 4 + 8
    alt = "Graph 3, radar charts of thirteen activities (scale 0–5) per island. " + " ".join(
        f"{n}: " + ", ".join(f"{a} {v:g}" for a, v in zip(AX, RAD[n])) + "." for n in ISL)
    return charts.raw("sipe_XAT2023_XQA_71c", W, H, b, alt)


G1, G2, G3 = _g1(), _g2(), _g3()

# ---- DM 33–35: activity network ----
def _net():
    W, H = 360, 170
    pos = {"A": (24, 85), "B": (96, 30), "D": (160, 30), "F": (224, 30), "G": (288, 30), "C": (128, 140), "E": (192, 140), "H": (256, 140), "I": (336, 85)}
    b = '<defs><marker id="ar" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#111827"/></marker></defs>'
    s = 14
    def edge(a, c):
        (x1, y1), (x2, y2) = pos[a], pos[c]
        d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
        tx = s / max(abs(ux), abs(uy))
        return f'<line x1="{x1 + ux * tx:.1f}" y1="{y1 + uy * tx:.1f}" x2="{x2 - ux * tx:.1f}" y2="{y2 - uy * tx:.1f}" stroke="{INK}" stroke-width="1.5" marker-end="url(#ar)"/>'
    for a, c in [("A", "B"), ("B", "D"), ("D", "F"), ("F", "G"), ("G", "I"), ("A", "C"), ("C", "E"), ("E", "H"), ("H", "I")]:
        b += edge(a, c)
    for n, (x, y) in pos.items():
        b += f'<rect x="{x - s}" y="{y - s}" width="{2 * s}" height="{2 * s}" fill="#fff" stroke="{INK}" stroke-width="1.5"/>' + _t(x, y + 5, n, 13, bold=True)
    return charts.raw("sipe_XAT2023_DM_33", W, H, b,
                      "Activity network: A comes first. Then two chains run in parallel: B → D → F → G, and C → E → H. Both chains must finish before I, the last activity.")


NET = _net()
