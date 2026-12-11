# -*- coding: utf-8 -*-
"""Figures for XAT 2022, written into media/ when imported."""
import charts
from charts import _t
INK, MUT, GRID = "#111827", "#6b7280", "#e5e7eb"

# ---- QA 56–58: enrolment of five universities ----
YEARS = list(range(2014, 2022))
UNIV = {"Univ 1": [3.2, 3.2, 3.3, 3.4, 3.5, 3.7, 3.7, 3.9], "Univ 2": [1.8, 2.6, 3.1, 3.8, 4.3, 5.1, 5.5, 6.2],
        "Univ 3": [0.5, 0.8, 0.8, 0.8, 0.6, 0.7, 0.7, 0.4], "Univ 4": [4, 4.7, 4.3, 4.4, 5.6, 5.8, 5, 4.2],
        "Univ 5": [6.5, 6.4, 6.1, 5.8, 5.3, 4.8, 4.1, 3.2]}
UCOL = {"Univ 1": "#60a5fa", "Univ 2": "#f97316", "Univ 3": "#16a34a", "Univ 4": "#eab308", "Univ 5": "#1d4ed8"}


def _univ():
    W, H, L, R, T, B = 360, 380, 34, 10, 14, 76
    X = lambda i: L + (W - L - R) * (i + 0.5) / 8
    Y = lambda v: T + (H - T - B) * (7 - v) / 7
    b = ""
    for v in range(0, 8):
        b += f'<line x1="{L}" y1="{Y(v):.1f}" x2="{W - R}" y2="{Y(v):.1f}" stroke="{GRID}"/>' + _t(L - 5, Y(v) + 4, str(v), 10, "end", col=MUT)
    for i, y in enumerate(YEARS):
        b += _t(X(i), H - B + 14, str(y)[2:].join(["’", ""]), 10, col=MUT)
    b += _t(10, T + (H - T - B) / 2, "Students enrolled (’000)", 10, col=MUT, extra=f' transform="rotate(-90 10 {T + (H - T - B) / 2})"')
    for n, v in UNIV.items():
        b += '<polyline points="' + " ".join(f"{X(i):.1f},{Y(x):.1f}" for i, x in enumerate(v)) + f'" fill="none" stroke="{UCOL[n]}" stroke-width="2"/>'
        for i, x in enumerate(v):
            b += f'<circle cx="{X(i):.1f}" cy="{Y(x):.1f}" r="2.8" fill="{UCOL[n]}"/>'
            dy = -6 if n in ("Univ 4", "Univ 5", "Univ 3") else 12
            if n == "Univ 1" and i in (2, 3): dy = -6
            dx = 0
            if n == "Univ 2" and 3 <= i <= 6: dx, dy = 13, 10
            if (n, i) in (("Univ 4", 6), ("Univ 5", 5)): dy = 13
            b += _t(X(i) + dx, Y(x) + dy, f"{x:g}", 8.5, col=UCOL[n] if n != "Univ 4" else "#a16207", bold=True)
    for k, n in enumerate(UNIV):
        x0 = 20 + (k % 3) * 115; y0 = H - 40 + (k // 3) * 18
        b += f'<line x1="{x0}" y1="{y0}" x2="{x0 + 18}" y2="{y0}" stroke="{UCOL[n]}" stroke-width="3"/>' + _t(x0 + 24, y0 + 4, n, 10.5, "start")
    alt = "Line chart of enrolment (thousands) from 2014 to 2021. " + " ".join(f"{n}: " + ", ".join(f"{x:g}" for x in v) + "." for n, v in UNIV.items())
    return charts.raw("sipe_XAT2022_XQA_56", W, H, b, alt)


UNIVC = _univ()

# ---- QA 59–61: frequency of broken pencils ----
FREQ = [(5, 1), (6, 2), (7, 4), (9, 3), (11, 1), (15, 2), (19, 1), (20, 3), (29, 1), (31, 1), (33, 1)]


def _pencils():
    W, H, L, R, T, B = 360, 240, 34, 12, 16, 44
    X = lambda v: L + (W - L - R) * (v - 4) / 31
    Y = lambda c: T + (H - T - B) * (5 - c) / 5
    b = ""
    for c in range(0, 6):
        b += f'<line x1="{L}" y1="{Y(c):.1f}" x2="{W - R}" y2="{Y(c):.1f}" stroke="{GRID}"/>' + _t(L - 5, Y(c) + 4, str(c), 10, "end", col=MUT)
    for v in range(5, 36, 5):
        b += _t(X(v), H - B + 14, str(v), 10, col=MUT)
    for v, c in FREQ:
        b += f'<rect x="{X(v) - 3:.1f}" y="{Y(c):.1f}" width="6" height="{Y(0) - Y(c):.1f}" fill="#3b82f6"/>' + _t(X(v), Y(c) - 4, str(c), 10, bold=True)
    b += _t(W / 2, H - 8, "Number of broken pencils", 11, col=MUT)
    b += _t(10, T + (H - T - B) / 2, "Number of boxes", 10, col=MUT, extra=f' transform="rotate(-90 10 {T + (H - T - B) / 2})"')
    return charts.raw("sipe_XAT2022_XQA_59", W, H, b, "Frequency of broken pencils across 20 boxes: " +
                      ", ".join(f"{v} broken in {c} box{'es' if c > 1 else ''}" for v, c in FREQ) + ".")


PENCILS = _pencils()

# ---- QA 66–68: candlestick chart (open, close, high, low) ----
CANDLE = [(2365, 2395, 2415, 2360), (2395, 2424, 2433, 2382), (2404, 2434, 2440, 2390), (2434, 2399, 2455, 2392), (2400, 2391, 2414, 2375),
          (2382, 2340, 2399, 2336), (2348, 2312, 2367, 2304), (2324, 2297, 2328, 2265), (2297, 2276, 2328, 2250), (2278, 2292, 2330, 2255)]


def _candles():
    W, H, L, R, T, B = 360, 300, 46, 10, 12, 30
    X = lambda i: L + (W - L - R) * (i + 0.5) / 10
    Y = lambda v: T + (H - T - B) * (2460 - v) / 220
    b = ""
    for v in range(2240, 2461, 20):
        b += f'<line x1="{L}" y1="{Y(v):.1f}" x2="{W - R}" y2="{Y(v):.1f}" stroke="{GRID}"/>' + _t(L - 5, Y(v) + 4, str(v), 9.5, "end", col=MUT)
    for i, (o, c, h, l) in enumerate(CANDLE):
        x = X(i)
        b += f'<line x1="{x:.1f}" y1="{Y(h):.1f}" x2="{x:.1f}" y2="{Y(l):.1f}" stroke="{INK}" stroke-width="1.3"/>'
        top, bot = max(o, c), min(o, c)
        b += f'<rect x="{x - 9:.1f}" y="{Y(top):.1f}" width="18" height="{Y(bot) - Y(top):.1f}" fill="{"#fff" if c > o else INK}" stroke="{INK}" stroke-width="1.3"/>'
        b += _t(x, H - 12, f"D{i + 1}", 10, col=MUT)
    b += _t(12, T + (H - T - B) / 2, "Stock price", 10, col=MUT, extra=f' transform="rotate(-90 12 {T + (H - T - B) / 2})"')
    alt = "Candlestick chart for days 1 to 10 (open, close, high, low): " + "; ".join(
        f"Day {i + 1} {'white' if c > o else 'black'}: open {o}, close {c}, high {h}, low {l}" for i, (o, c, h, l) in enumerate(CANDLE)) + ". Values are read off the printed chart."
    return charts.raw("sipe_XAT2022_XQA_66", W, H, b, alt)


CANDLES = _candles()
