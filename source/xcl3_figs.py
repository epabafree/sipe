# -*- coding: utf-8 -*-
"""Figures for Cope Launcher XAT Mock 3, written into media/ when imported."""
import math
import charts
from charts import _t
INK = "#111827"


def _paths():
    c = (150, 150); s = 10                      # 1 cm = 10 px
    b = ""
    for r in (12, 6, 3):
        b += f'<circle cx="{c[0]}" cy="{c[1]}" r="{r * s}" fill="none" stroke="{INK}" stroke-width="1.8"/>'
    b += f'<line x1="{c[0] - 130}" y1="{c[1]}" x2="{c[0] + 130}" y2="{c[1]}" stroke="{INK}" stroke-width="1.2"/>'
    b += f'<line x1="{c[0]}" y1="{c[1] - 130}" x2="{c[0]}" y2="{c[1] + 130}" stroke="{INK}" stroke-width="1.2"/>'
    a = math.radians(225)
    b += f'<line x1="{c[0]}" y1="{c[1]}" x2="{c[0] + 130 * math.cos(a):.1f}" y2="{c[1] - 130 * math.sin(a):.1f}" stroke="{INK}" stroke-width="1.2"/>'
    b += f'<polyline points="{c[0]},{c[1] - 10} {c[0] + 10},{c[1] - 10} {c[0] + 10},{c[1]}" fill="none" stroke="{INK}"/>'
    b += _t(c[0] - 46, c[1] + 18, "45°", 11)
    pt = lambda r, deg: (c[0] + r * s * math.cos(math.radians(deg)), c[1] - r * s * math.sin(math.radians(deg)))
    for name, r, deg, dx, dy in (("A", 12, 90, 9, -4), ("B", 6, 90, 9, -4), ("G", 12, 180, -10, -6), ("D", 6, 180, -8, -6), ("C", 3, 180, -8, -6),
                                 ("O", 3, 0, 9, -6), ("H", 3, 270, 9, 14), ("E", 6, 225, 10, 6), ("F", 12, 225, -10, 12)):
        x, y = pt(r, deg)
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.8" fill="{INK}"/>' + _t(x + dx, y + dy, name, 13, bold=True)
    return charts.raw("sipe_XCL03_XQA_76", 300, 300, b,
                      "Three concentric circles of radii 12, 6 and 3 cm with a horizontal and a vertical diameter, and a radius drawn 45 degrees below the left horizontal. "
                      "A and B are at the top of the outer and middle circles. G, D and C are on the left horizontal on the outer, middle and inner circles. "
                      "O is on the right of the inner circle and H at its bottom. E and F are where the 45-degree radius meets the middle and outer circles.")


PATHS = _paths()
