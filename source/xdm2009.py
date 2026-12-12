# -*- coding: utf-8 -*-
# XAT 2009: Decision Making questions (Q11–18 of the 2008–12 collection).
from xdmlib import make, dm, PEOPLE, STRAT

X = make(2009, 8)
X.group("11-14", "A music franchise in Jamshedpur", directions="Read the caselet and answer questions 11 to 14.", concept=STRAT)
dm(X, 11, "E", "Strategy", "Medium", "Equal sales don’t mean equal profit.",
   [("Why", "Costs such as rent differ between Patna and Bistupur, so the Patna margin can’t be assumed: payback can’t be pinned down, and may never come.")],
   [("1", "Assumes Patna’s margin."), ("2", "Same assumption."), ("3", "Same assumption."), ("4", "Same assumption.")])
dm(X, 12, "E", "Marketing", "Easy", "Who shopped in Bistupur?",
   [("Reason", "Executives and their families, the upper-middle-class buyers, patronised Bistupur shops.")],
   [("1", "College crowds weren’t tied to Bistupur alone."), ("2", "That is about Sakchi, not why Bistupur."), ("3", "Not stated."), ("4", "Higher rent argues against it.")])
dm(X, 13, "D", "Strategy", "Easy", "His confusion comes from impressions, not data.",
   [("Best", "Study the business drivers and potential properly before deciding.")],
   [("1", "Premature."), ("2", "The brand isn’t the issue."), ("3", "Gives up."), ("5", "Same unknowns.")])
dm(X, 14, "C", "Strategy", "Medium", "A big, long-term investment.",
   [("Criterion", "Future market growth decides whether the store pays off, and where to put it.")],
   [("1", "A constraint, not the decision criterion."), ("2", "Largely outside his control."), ("4", "Short-term."), ("5", "Short-term.")])
X.group("15-18", "A supervisor caught playing solitaire", directions="Read the caselet and answer questions 15 to 18.", concept=PEOPLE)
dm(X, 15, "C", "People_Management", "Medium", "Om did his checks his own way.",
   [("Learning", "Some roles can be done in different ways; judge the outcome, not the look of it.")],
   [("1", "Training isn’t the issue."), ("2", "Surprise checks miss the point."), ("4", "The relation played no part in the incident."), ("5", "Not supported.")])
dm(X, 16, "D", "People_Management", "Medium", "Pair the right root cause with the right reason.",
   [("Root cause", "Rabindra jumped to conclusions; he should have checked whether Om had done his duties.")],
   [("1", "Om was meticulous."), ("2", "Om accepted night shifts without asking."), ("3", "Bias isn’t shown as the cause."), ("5", "A consequence, not the root.")])
dm(X, 17, "A", "People_Management", "Hard", "Everyone knows; fix the injustice visibly.",
   [("Best", "Revoke the order and say why: firing was too severe for a minor lapse. Fair to Om and a clear signal to all.")],
   [("2", "Implies Om was at fault until he explained."), ("3", "Voiding on procedure alone dodges the substance."), ("4", "Crowd-sourcing a verdict."), ("5", "Explains, but doesn’t resolve.")])
dm(X, 18, "D", "People_Management", "Easy", "He acted on impulse.",
   [("Better", "Check whether Om had done his duties before acting.")],
   [("1", "Irrelevant."), ("2", "Passes the buck."), ("3", "Indirect."), ("5", "Production isn’t F&S’s measure.")])
