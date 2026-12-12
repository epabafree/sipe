# -*- coding: utf-8 -*-
"""Figures for Larp Tracker XAT Mock 1, written into media/ when imported."""
import math
import charts
from charts import _t
INK, MUT = "#111827", "#6b7280"


def _lens():
    r = 60; cy = 90; cx = 170
    defs = ('<defs><pattern id="h1" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<line x1="0" y1="0" x2="0" y2="6" stroke="{INK}" stroke-width="1.2"/></pattern>'
            f'<clipPath id="mid"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>'
            f'<mask id="outside"><rect width="340" height="180" fill="white"/><circle cx="{cx - r}" cy="{cy}" r="{r}" fill="black"/><circle cx="{cx + r}" cy="{cy}" r="{r}" fill="black"/></mask></defs>')
    b = defs + f'<rect x="0" y="0" width="340" height="180" fill="url(#h1)" clip-path="url(#mid)" mask="url(#outside)"/>'
    for x in (cx - r, cx, cx + r):
        b += f'<circle cx="{x}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="1.8"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="2.6" fill="{INK}"/>' + _t(cx + 12, cy + 4, "C₁", 12, bold=True)
    return charts.raw("sipe_XLT01_XQA_02", 340, 180, b,
                      "Two equal circles of radius r touch at C1. A third circle of radius r is centred at C1. "
                      "The shaded regions are the two parts of the middle circle (top and bottom) that lie outside both outer circles.")


def _rect():
    W, H, x0, y0 = 240, 120, 30, 20
    A, B, C, D = (x0, y0 + H), (x0 + W, y0 + H), (x0 + W, y0), (x0, y0)
    P = (x0 + W / 3, y0 + H); Q = (x0 + W, y0 + H - H / 3); R = (x0 + W - W / 3, y0); S = (x0, y0 + H / 3)
    b = f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]} {D[0]},{D[1]}" fill="none" stroke="{INK}" stroke-width="1.8"/>'
    b += f'<polygon points="{P[0]},{P[1]} {Q[0]},{Q[1]} {R[0]},{R[1]} {S[0]},{S[1]}" fill="#e5e7eb" stroke="{INK}" stroke-width="1.6"/>'
    for n, (x, y), dx, dy in (("A", A, -10, 14), ("B", B, 10, 14), ("C", C, 10, -4), ("D", D, -10, -4), ("P", P, 0, 16), ("Q", Q, 12, 4), ("R", R, 0, -6), ("S", S, -12, 4)):
        b += _t(x + dx, y + dy, n, 13, bold=True)
    return charts.raw("sipe_XLT01_XQA_15", 300, 165, b,
                      "Rectangle ABCD, with A bottom-left, B bottom-right, C top-right, D top-left. P on AB, Q on BC, R on CD and S on DA each divide their side in the ratio 1 : 2 "
                      "(AP : PB = BQ : QC = CR : RD = DS : SA = 1 : 2). The quadrilateral PQRS is shaded.")


def _lever():
    s = 16; L = 22; x0 = 10; y = 70
    b = f'<rect x="{x0}" y="{y}" width="{L * s}" height="6" fill="#f3f4f6" stroke="{INK}"/>'
    for i in range(L + 1): b += f'<line x1="{x0 + i * s}" y1="{y}" x2="{x0 + i * s}" y2="{y + 6}" stroke="{INK}" stroke-width="0.8"/>'
    f = x0 + 4 * s
    b += f'<polygon points="{f},{y + 6} {f - 22},{y + 44} {f + 22},{y + 44}" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    b += f'<rect x="{f - 2.5 * s - 1.5 * s}" y="{y - 34}" width="{3 * s}" height="34" fill="#fff" stroke="{INK}" stroke-width="1.6"/>' + _t(f - 2.5 * s, y - 13, "X g", 12, bold=True)
    b += f'<rect x="{f + 14.5 * s - 1.5 * s}" y="{y - 34}" width="{3 * s}" height="34" fill="#fff" stroke="{INK}" stroke-width="1.6"/>' + _t(f + 14.5 * s, y - 13, "20 g", 12, bold=True)
    return charts.raw("sipe_XLT01_XQA_17", L * s + 20, 125, b,
                      "A weightless lever marked in equal steps rests on a fulcrum. A block of X grams sits on the left with its centre 2.5 steps from the fulcrum; "
                      "a 20-gram block sits on the right with its centre 14.5 steps from the fulcrum.")


LENS, RECT, LEVER = _lens(), _rect(), _lever()
