# -*- coding: utf-8 -*-
"""Figures for Cope Launcher XAT Mock 1, written into media/ when imported."""
import math
import charts
from charts import _t
INK, MUT = "#111827", "#6b7280"
CATS = ["A", "B", "C", "D", "E", "F", "G"]

PAPERS = charts.vbar("sipe_XCL01_XQA_67", CATS, [("Women", [40, 15, 12, 15, 23, 15, 10]), ("Men", [20, 25, 20, 19, 12, 14, 5])], 45, 5,
                     "Grouped bar chart of newspaper reading in 2009, percentages for women then men. A, HT only: 40, 20. B, ET only: 15, 25. C, Hindu only: 12, 20. "
                     "D, HT and ET: 15, 19. E, HT and Hindu: 23, 12. F, ET and Hindu: 15, 14. G, all three: 10, 5.",
                     ylabel="% of women / men", w=380, h=280, fmt=lambda v: f"{v}%")

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
REV = charts.line("sipe_XCL01_XQA_85a", MONTHS, [("Revenue", [352, 472, 567, 513, 403, 627])], 0, 800, 200,
                  "Line chart of revenue generated in Rs crore, January to June 2011: 352, 472, 567, 513, 403, 627.", ylabel="Rs crore", w=380, h=240)
PCT = charts.line("sipe_XCL01_XQA_85b", MONTHS, [("Profit (% of net exp.)", [10, 18, 5, 8, 24, 14]), ("Raw material (% of net exp.)", [26, 32, 18, 16, 24, 38])], 0, 40, 10,
                  "Line chart, January to June 2011, as a percentage of net expenditure. Profit: 10, 18, 5, 8, 24, 14. Expenditure on raw material: 26, 32, 18, 16, 24, 38.",
                  ylabel="% of net expenditure", w=380, h=280, fmt=lambda v: f"{v}%")

CPI = charts.line("sipe_XCL01_XQA_98", ["Jun 10", "Sep 10", "Dec 10", "Mar 11"],
                  [("FMCG", [4.7, 0, 2.2, 1.6]), ("Medical", [3.3, 0.8, 1.2, 3.4]), ("Education", [4.1, 2.4, 2.6, 3.6]), ("Real estate", [4.2, 4.5, 4.8, 5.3]), ("Recreation", [5.0, 4.3, 6.7, 2.1])],
                  0, 8, 1, "Line chart of the percentage increase in CPI at the end of each quarter of 2010–11 (June 2010, September 2010, December 2010, March 2011), values read from the original chart. "
                  "FMCG: 4.7, 0, 2.2, 1.6. Medical: 3.3, 0.8, 1.2, 3.4. Education: 4.1, 2.4, 2.6, 3.6. Real estate: 4.2, 4.5, 4.8, 5.3. Recreation: 5.0, 4.3, 6.7, 2.1.",
                  ylabel="% increase in CPI", w=380, h=330, show_values=False, fmt=lambda v: f"{v:g}")


def _circles():
    r1, r2 = 72, 18                     # radii 12 and 3, scaled ×6
    y0 = 170
    c1 = (100, y0 - r1); d = 2 * math.sqrt(r1 * r2)
    c2 = (c1[0] + d, y0 - r2)
    k = r1 / (r1 + r2); A = (c1[0] + (c2[0] - c1[0]) * k, c1[1] + (c2[1] - c1[1]) * k)
    C, D = (c1[0], y0), (c2[0], y0); B = ((C[0] + D[0]) / 2, y0)
    b = f'<line x1="10" y1="{y0}" x2="230" y2="{y0}" stroke="{INK}" stroke-width="1.6"/>'
    b += f'<circle cx="{c1[0]}" cy="{c1[1]}" r="{r1}" fill="none" stroke="{INK}" stroke-width="1.8"/><circle cx="{c2[0]:.1f}" cy="{c2[1]}" r="{r2}" fill="none" stroke="{INK}" stroke-width="1.8"/>'
    b += f'<line x1="{A[0]:.1f}" y1="{A[1]:.1f}" x2="{B[0]:.1f}" y2="{B[1]}" stroke="{INK}" stroke-width="1.6"/>'
    for (x, y) in (c1, c2, A, B, C, D): b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="{INK}"/>'
    for n, (x, y), dx, dy in (("C₁", c1, -12, -6), ("C₂", c2, 26, -10), ("A", A, -10, -8), ("B", B, 0, 18), ("C", C, 0, 18), ("D", D, 0, 18)):
        b += _t(x + dx, y + dy, n, 13, bold=True)
    return charts.raw("sipe_XCL01_XQA_80", 240, 196, b,
                      "Two circles, centres C1 (radius 12) and C2 (radius 3), touch externally at A and rest on a common straight line CD, touching it at C and D. "
                      "The common tangent at A meets CD at B, between C and D.")


CIRCLES = _circles()
