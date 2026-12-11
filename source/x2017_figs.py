# -*- coding: utf-8 -*-
"""Figures for XAT 2017, written into media/ when imported.
QA 69–72: a schematic redraw of the printed scatterplot matrix. The correlation values are as printed;
the point clouds are illustrative, generated to show each panel's printed shape (direction, spread, or curve)."""
import math, random
import charts
from charts import _t
INK, MUT, GRID = "#111827", "#6b7280", "#e5e7eb"

NAMES = ["extraversion", "true_arousal_plac", "true_arousal_caff", "arousal_plac", "arousal_caff", "performance_plac", "performance_caff"]
SHORT = ["extra-version", "true arousal plac", "true arousal caff", "arousal plac", "arousal caff", "perf. plac", "perf. caff"]
R = [[None, -0.53, -0.44, -0.51, -0.40, -0.29, 0.16],
     [None, None, 0.38, 0.94, 0.36, 0.61, -0.23],
     [None, None, None, 0.34, 0.93, 0.21, -0.56],
     [None, None, None, None, 0.34, 0.62, -0.21],
     [None, None, None, None, None, 0.24, -0.56],
     [None, None, None, None, None, None, -0.08]]
# shape of each lower panel (row i = y variable, column j = x variable): ("lin", r) or ("arch", spread)
SHAPE = {(5, 1): ("arch", 0.0), (6, 2): ("arch", 0.0), (5, 3): ("arch", 0.35), (6, 4): ("arch", 0.35)}
# histogram bar heights (diagonal), read from the printed panels
HIST = [[1, 3, 6, 4, 6, 3, 1], [1, 2, 4, 6, 7, 2], [2, 6, 5, 4, 2, 1, 1], [1, 2, 5, 8, 4, 1], [1, 6, 5, 5, 3, 2, 1], [1, 1, 2, 3, 6], [1, 1, 2, 3, 4, 5, 7]]


def _cloud(rng, kind, val, n=40):
    pts = []
    for _ in range(n):
        x = rng.uniform(0.08, 0.92)
        if kind == "lin":
            r = val
            y = 0.5 + r * (x - 0.5) * 0.9 + rng.gauss(0, 0.17 * math.sqrt(max(0.02, 1 - r * r)))
        else:
            y = 0.15 + 0.75 * (1 - ((x - 0.5) / 0.45) ** 2) + (rng.gauss(0, 0.12) if val else 0)
        pts.append((x, min(0.96, max(0.04, y))))
    return pts


def _pairs():
    rng = random.Random(2017)
    n, cell, L, T = 7, 48, 8, 8
    W = H = L + n * cell + 8
    b = ""
    for i in range(n):
        for j in range(n):
            x0, y0 = L + j * cell, T + i * cell
            b += f'<rect x="{x0}" y="{y0}" width="{cell}" height="{cell}" fill="#fff" stroke="{MUT}" stroke-width="0.8"/>'
            if i == j:
                hs = HIST[i]; bw = (cell - 8) / len(hs); mx = max(hs)
                for k, h in enumerate(hs):
                    hh = (cell - 18) * h / mx
                    b += f'<rect x="{x0 + 4 + k * bw:.1f}" y="{y0 + cell - 3 - hh:.1f}" width="{bw - 0.6:.1f}" height="{hh:.1f}" fill="#cbd5e1" stroke="{INK}" stroke-width="0.4"/>'
                for li, word in enumerate(SHORT[i].split(" ")):
                    b += _t(x0 + cell / 2, y0 + 9 + 8 * li, word, 7, bold=True)
            elif i < j:
                r = R[i][j]
                b += _t(x0 + cell / 2, y0 + cell / 2 + 4, f"{r:.2f}", 8 + 8 * abs(r), bold=True)
            else:
                kind, val = SHAPE.get((i, j), ("lin", R[j][i]))
                for px, py in _cloud(rng, kind, val):
                    b += f'<circle cx="{x0 + px * cell:.1f}" cy="{y0 + (1 - py) * cell:.1f}" r="1.1" fill="{INK}"/>'
    alt = ("Scatterplot matrix of seven variables (" + ", ".join(NAMES) + "), drawn schematically. Diagonal: histograms; extraversion has two peaks, "
           "arousal_plac is roughly symmetric, true_arousal_caff and arousal_caff are skewed right, performance_plac and performance_caff are skewed left (most values high). "
           "Above the diagonal, the printed correlations: " + "; ".join(f"{NAMES[i]}–{NAMES[j]} {R[i][j]:.2f}" for i in range(6) for j in range(i + 1, 7)) + ". "
           "Below the diagonal, scatterplots: true_arousal_plac against performance_plac and true_arousal_caff against performance_caff lie exactly on an inverted-U curve; "
           "arousal_plac against performance_plac and arousal_caff against performance_caff follow a looser inverted U; the rest are clouds with the printed linear trend.")
    return charts.raw("sipe_XAT2017_XQA_69", W, H, b, alt)


PAIRS = _pairs()
