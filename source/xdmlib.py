# -*- coding: utf-8 -*-
"""Shared helpers for XAT Decision Making 2008–12 (one module per year: xdm2008.py … xdm2012.py)."""
from fmt import steps, final, p
from xatlib import Xat, nlst

SCHEME = {"right": 1, "wrong": -0.25, "noNeg": [], "freeSkips": None, "name": "XAT-style", "exam": "XAT Decision Making pacing",
          "rule": "<b>+1</b> for a correct answer and <b>−0.25</b> for a wrong one; an unanswered question scores 0"}
PEOPLE = p("Prefer actions that address the real cause, are fair and proportionate, use the proper channel and keep people on board; drop extreme, punitive, evasive or one-sided options.")
STRAT = p("Use only facts in the case. The best option serves the stated objective at the lowest cost and risk, and doesn’t lean on outside assumptions.")


def make(year, n):
    s = dict(SCHEME, mins={"DM": max(8, round(n * 1.5))})
    return Xat(3300 + year % 100, f"xdm{year}.json", key=f"XDM{year % 100:02d}", scheme=s)


def fin(a, v=""): return final(f"Option {'ABCDE'.index(a) + 1}" + (f": {v}" if v else ""))


def dm(X, qno, ans, topic, diff, hint, reason, rows, **kw):
    """reason: list of (title, text); rows: [(option number, why it is weaker)] for the four wrong options."""
    X.q(qno, ans, [f"DM::{topic}"], diff, hint, steps(*[(t, p(x)) for t, x in reason]) + fin(ans), rows, **kw)


__all__ = ["make", "dm", "fin", "PEOPLE", "STRAT", "nlst", "p", "steps"]
