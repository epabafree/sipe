# -*- coding: utf-8 -*-
"""Figures for Cope Launcher XAT Mock 2, written into media/ when imported."""
import charts

UNITS = charts.vbar("sipe_XCL02_XQA_62", ["2007", "2008", "2009", "2010", "2011"],
                    [("P", [4, 5, 8.5, 4.5, 7]), ("Q", [8, 5.5, 4.5, 7, 9]), ("R", [10, 7.5, 4, 6.5, 3.5]), ("S", [5, 9, 6, 2, 4])], 11, 1,
                    "Grouped bar chart of units sold (in hundreds) of articles P, Q, R and S, 2007 to 2011. P: 4, 5, 8.5, 4.5, 7. Q: 8, 5.5, 4.5, 7, 9. "
                    "R: 10, 7.5, 4, 6.5, 3.5. S: 5, 9, 6, 2, 4.", ylabel="Units ('00)", w=380, h=300, fmt=lambda v: f"{v:g}")
REGION = charts.pie("sipe_XCL02_XQA_73a", ["Asia 210°", "Latin America 60°", "Europe 54°", "Africa 18°", "N. America 12°", "Oceania 6°"], [210, 60, 54, 18, 12, 6],
                    "Pie chart of region of birth for foreign-born science and engineering bachelor's degree holders: Asia 210 degrees, Latin America 60, Europe 54, Africa 18, "
                    "Northern America 12, Oceania 6.", w=420, h=280, fmt=lambda v: f"{v}°" if v >= 50 else "")
ASIA = charts.pie("sipe_XCL02_XQA_73b", ["India 33%", "Korea 19%", "Other Asia 17%", "China 14%", "Philippines 11%", "Japan 6%"], [33, 19, 17, 14, 11, 6],
                  "Pie chart of country of birth for those born in Asia: India 33%, Korea 19%, all other Asian countries 17%, China 14%, the Philippines 11%, Japan 6% "
                  "(Japan's share is the remainder; it is unlabelled in the original).", w=420, h=280, fmt=lambda v: f"{v}%" if v >= 10 else "")
