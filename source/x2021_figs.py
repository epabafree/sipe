# -*- coding: utf-8 -*-
"""Figures for XAT 2021 (QA section), written into media/ when imported."""
import charts
from charts import _t
INK, MUT, GRID = "#111827", "#6b7280", "#e5e7eb"

# (height cm, weight kg, age, sex). Ages are read from bubble sizes and are approximate, as in the printed chart.
PTS = [(150, 56, 50, "F"), (150, 41, 80, "F"), (160, 58, 50, "F"), (160, 50, 65, "F"), (160, 41, 65, "F"), (160, 27, 60, "F"), (170, 56, 65, "F"), (175, 61, 80, "F"),
       (160, 69, 62, "M"), (165, 57, 62, "M"), (170, 77, 64, "M"), (170, 62, 70, "M"), (170, 58, 50, "M"), (170, 51, 66, "M"), (170, 47, 66, "M"),
       (175, 64, 62, "M"), (175, 46, 75, "M"), (180, 62, 62, "M"), (180, 52, 70, "M"), (180, 36, 70, "M")]


def _bubbles():
    W, H, L, R, T, B = 360, 330, 40, 86, 12, 40
    X = lambda h: L + (W - L - R) * (h - 147) / 36
    Y = lambda w: T + (H - T - B) * (80 - w) / 56
    rad = lambda a: 2 + (a - 45) * 0.2
    b = ""
    for w in range(30, 81, 10):
        b += f'<line x1="{L}" y1="{Y(w):.1f}" x2="{W - R}" y2="{Y(w):.1f}" stroke="{GRID}"/>' + _t(L - 5, Y(w) + 4, str(w), 10, "end", col=MUT)
    for h in range(150, 181, 5):
        b += f'<line x1="{X(h):.1f}" y1="{T}" x2="{X(h):.1f}" y2="{H - B}" stroke="{GRID}"/>' + _t(X(h), H - B + 14, str(h), 10, col=MUT)
    b += f'<rect x="{L}" y="{T}" width="{W - L - R}" height="{H - T - B}" fill="none" stroke="{MUT}"/>'
    for h, w, a, s in PTS:
        b += f'<circle cx="{X(h):.1f}" cy="{Y(w):.1f}" r="{rad(a):.1f}" fill="{"#2563eb" if s == "F" else "#ef4444"}"/>'
    b += _t((L + W - R) / 2, H - 6, "Height (cm)", 11, col=MUT)
    b += _t(12, T + (H - T - B) / 2, "Weight (kg)", 11, col=MUT, extra=f' transform="rotate(-90 12 {T + (H - T - B) / 2})"')
    lx = W - R + 14
    b += _t(lx, 30, "Gender", 11, "start", bold=True)
    b += f'<circle cx="{lx + 6}" cy="46" r="5" fill="#2563eb"/>' + _t(lx + 16, 50, "F", 11, "start")
    b += f'<circle cx="{lx + 6}" cy="64" r="5" fill="#ef4444"/>' + _t(lx + 16, 68, "M", 11, "start")
    b += _t(lx, 100, "Age", 11, "start", bold=True)
    for k, a in enumerate((50, 60, 70, 80)):
        b += f'<circle cx="{lx + 8}" cy="{120 + 24 * k}" r="{rad(a):.1f}" fill="{INK}"/>' + _t(lx + 22, 124 + 24 * k, str(a), 11, "start")
    alt = "Bubble chart of 20 patients, height (cm) against weight (kg); colour is gender and bubble size is age (approximate): " + "; ".join(
        f"{'female' if s == 'F' else 'male'} {h} cm, {w} kg, about {a} years" for h, w, a, s in PTS) + "."
    return charts.raw("sipe_XAT2021_XQA_22", W, H, b, alt)


BUBBLES = _bubbles()
