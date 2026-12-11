# -*- coding: utf-8 -*-
"""Figures for XAT 2024, written into media/ when imported."""
import charts
from charts import _t
INK, MUT = "#111827", "#6b7280"


def _circles():
    # B at the origin, A(0, 18), C(24, 0); circles of radius 4 centred at (4, 4) and (12, 4)
    k, ox, oy = 11, 56, 240
    P = lambda x, y: (ox + k * x, oy - k * y)
    (ax, ay), (bx, by), (cx, cy) = P(0, 18), P(0, 0), P(24, 0)
    b = f'<polygon points="{ax},{ay} {bx},{by} {cx},{cy}" fill="none" stroke="{INK}" stroke-width="2"/>'
    for x in (4, 12):
        px, py = P(x, 4)
        b += f'<circle cx="{px}" cy="{py}" r="{4 * k}" fill="#d1d5db" stroke="{INK}" stroke-width="1.6"/>'
    b += _t(ax - 10, ay + 4, "A", 14, "end", bold=True) + _t(bx - 10, by + 16, "B", 14, "end", bold=True) + _t(cx + 6, cy + 16, "C", 14, "start", bold=True)
    b += _t(ox - 8, oy - 9 * k, "18 cm", 12, "end") + _t(ox + 12 * k, oy + 20, "24 cm", 12)
    b += f'<polyline points="{bx},{by - 12} {bx + 12},{by - 12} {bx + 12},{by}" fill="none" stroke="{INK}" stroke-width="1"/>'
    return charts.raw("sipe_XAT2024_XQA_14", 360, 270, b,
                      "Right triangle ABC with the right angle at B, AB = 18 cm vertical and BC = 24 cm horizontal. "
                      "Two equal circles sit on BC: one touches AB and BC, the other touches AC and BC, and the two circles touch each other.")


CIRCLES = _circles()
