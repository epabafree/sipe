# -*- coding: utf-8 -*-
# XAT 2008: Decision Making questions (Q1–10 of the 2008–12 collection).
import re
from xdmlib import make, dm, PEOPLE, STRAT, nlst as _n
def nlst(t): return re.sub(r"\s(?=The option that)", "\n\n", _n(t))

X = make(2008, 10)
dm(X, 1, "A", "Ethics", "Medium", "Keep the founding value and the business both alive.",
   [("Best", "Redesign roles so women who can’t travel or stay late do work that doesn’t need it: equal representation survives and the work gets done.")],
   [("2", "Drops the reason she founded the firm."), ("3", "Ignores a real business problem."), ("4", "Discriminates outright."), ("5", "Absurdly extreme.")])
dm(X, 2, "B", "People_Management", "Easy", "Hire for strengths, train the gap.",
   [("Best", "Place him where his strengths fit and train his English: the weakness is fixable and not central to every job.")],
   [("1", "‘At all costs’ is reckless."), ("3", "Assumes those roles need no communication and rules out training."), ("4", "Loses a good candidate."), ("5", "Judges him on one fixable weakness.")])
dm(X, 3, "B", "Marketing", "Medium", "Long-term profit: grow beyond the stagnant rich segment without hurting the premium brand.",
   [("Best", "Different-quality products under different brands for the middle class and the poor reach the aspiring buyers while protecting the premium brand and margins.")],
   [("1", "Same products cheaper hurts margins and the premium image."), ("3", "Same costly products at low prices still lose money."), ("4", "Ignores stagnant sales."), ("5", "Abandons the profitable core.")])
dm(X, 4, "A", "Ethics", "Easy", "Customers will be hurt by the bug.",
   [("Most ethical", "Own up and fix the bug for everyone, even at a loss; silence would harm customers and, once discovered, destroy credibility.")],
   [("2", "Lets customers suffer first."), ("3", "Deceptive."), ("4", "Still hides the harm."), ("5", "Extreme; fixing is better than withdrawing.")])
X.group("5-10", "A punch in the president’s office", directions="Read the caselet and answer questions 5 to 10.", concept=PEOPLE)
dm(X, 5, "B", "People_Management", "Medium", "Day-shift supervisors negotiated; night-shift ones got contracts imposed.",
   [("Root cause", "Inconsistent treatment of supervisors set off Ram Lal’s grievance and everything after it.")],
   [("1", "No evidence of divide and rule."), ("3", "Not the trigger."), ("4", "He wasn’t legalistic."), ("5", "Measurement wasn’t the issue.")])
dm(X, 6, "E", "People_Management", "Hard", "Fix the gap that caused the incident first.",
   [("Order", "2 (a process for night-shift supervisors to meet him: removes the cause) > 3 (open door: wider access) > 1 (delegating to Personnel: helps but breaks his own approach) > 4 (postponing: unfair to night staff and inflames it).")],
   [("1", "4 can’t be first."), ("2", "4 can’t be first."), ("3", "4 can’t be first."), ("4", "4 can’t be first.")], q=nlst(X.text(6)))
dm(X, 7, "B", "People_Management", "Easy", "‘He could portray the management’s concern for the employees.’",
   [("Premise", "Personal involvement of the president would build goodwill.")],
   [("1", "He didn’t aim to invite bargaining."), ("3", "No collective action was brewing."), ("4", "Not suggested."), ("5", "Not suggested.")])
dm(X, 8, "B", "People_Management", "Medium", "What sits beneath both his complaints?",
   [("Cause", "Being on the night shift cut him off: no meeting before the contract, and no appointment after.")],
   [("1", "Others accepted the one-to-one process."), ("3", "He wanted the president, not the chairman."), ("4", "Family time isn’t raised."), ("5", "A, C, D don’t hold.")])
dm(X, 9, "C", "People_Management", "Medium", "Who had a real stake in wage contracts?",
   [("Departments", "Production (supervisors’ shop-floor performance), Finance (cost of the contracts) and Personnel (wage policy is their job).")],
   [("1", "Marketing is remote."), ("2", "Quality control is remote."), ("4", "Marketing and QC are remote."), ("5", "Misses Production and Finance.")], q=nlst(X.text(9)))
dm(X, 10, "D", "People_Management", "Easy", "He punched an employee.",
   [("Lacking", "Emotional stability under pressure.")],
   [("1", "That is what he showed, not what he lacked."), ("2", "He was proactive."), ("3", "Not the main gap."), ("5", "He did decide independently.")])
