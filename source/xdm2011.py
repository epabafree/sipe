# -*- coding: utf-8 -*-
# XAT 2011: Decision Making questions (Q29–40 of the 2008–12 collection).
import re
from xdmlib import make, dm, PEOPLE, STRAT

X = make(2011, 12)
def rom(t):
    t = re.sub(r"\s*\n\n\s*", " ", t)
    t = re.sub(r"\s(?=(?:i|ii|iii|iv|v|I|II|III|IV|V)\.\s)", "\n\n", t)
    return re.sub(r"\s(?=(?:Which of|The option that))", "\n\n", t)

dm(X, 29, "C", "Strategy", "Hard", "Which statements shift blame away from top executives?",
   [("Strong", "i (unions backed by the ruling party), iii (funding hit by recession) and iv (fuel supply is the government’s job) all point to causes outside the executives’ control. v is also strong, but no option offers it without ii.")],
   [("1", "ii blames their own mid-level managers: that hurts the executives’ case."), ("2", "Misses iv."), ("4", "Includes ii."), ("5", "Includes ii.")], q=rom(X.text(29)))
X.group("30-31", "A second try at a telecom merger", directions="Read the case and answer questions 30 and 31.", concept=STRAT)
dm(X, 30, "E", "Strategy", "Medium", "Circumstances have changed; judge the deal on today’s merits.",
   [("Lines of thought", "iv: drop the old grudge if the price is right for shareholders. v: LMN is weaker; waiting may get a cheaper deal.")],
   [("1", "i is a grudge."), ("2", "ii is about personal glory."), ("3", "ii again."), ("4", "i is a grudge.")], q=rom(X.text(30)))
dm(X, 31, "E", "Strategy", "Medium", "What makes the merged firm risky?",
   [("Strongest", "Expensive debt to buy a company with the same problems, with no visible edge over competitors.")],
   [("1", "Affects everyone."), ("2", "True of any firm."), ("3", "Unclear."), ("4", "Personal, not financial.")])
X.group("32-35", "Contract labour unrest at a textile mill", directions="Read the case and answer questions 32 to 35.", concept=PEOPLE)
dm(X, 32, "D", "People_Management", "Medium", "Calm the workers, keep the investigation, act on wrongdoers.",
   [("Best", "III (talk directly to contract workers, explain, expose the exploiting contractors) and IV (act against guilty guards).")],
   [("1", "Stopping the probe abandons the exploited."), ("2", "Same."), ("3", "Raising wages ignores competition."), ("5", "V ignores competition.")], q=rom(X.text(32)))
dm(X, 33, "C", "People_Management", "Medium", "Keep the regular-worker union strong without splitting labour.",
   [("Best", "Represent contract workers’ interests without full membership: stops a rival union forming.")],
   [("1", "Washes hands."), ("2", "Members may resist equal status."), ("4", "Splits labour."), ("5", "Betrays workers.")])
dm(X, 34, "D", "Policy", "Medium", "A national-level, lasting fix.",
   [("Best", "A committee to reform labour law and curb exploitation of contract workers.")],
   [("1", "Firm-level and arbitrary."), ("2", "Punitive, not policy."), ("3", "Firm-level."), ("5", "Partisan.")])
dm(X, 35, "E", "People_Management", "Medium", "The immediate priority: the larger group at risk.",
   [("Priority", "Contract workers demanding security and parity: the whole group whose anger feeds the disorder.")],
   [("1", "Only a few workers."), ("2", "Secondary."), ("3", "Secondary."), ("4", "Secondary.")])
X.group("36-39", "Ticket offers in Gagan", directions="Read the information and answer questions 36 to 39.", concept=STRAT)
dm(X, 36, "B", "Marketing", "Hard", "Which offer’s free tickets are least likely to go to waste?",
   [("Popular", "Cozy_travel lets the passenger name be changed, so free tickets can be passed to anyone who can use them.")],
   [("1", "‘Twice the flights’ isn’t the edge."), ("3", "Limited dates and one airline."), ("4", "Cash back is capped."), ("5", "Its tickets must be used by 28 February.")])
dm(X, 37, "C", "Marketing", "Hard", "Cool_yatra wins on usable dates; beat it there.",
   [("Best", "Give Cozy_travel one free ticket on GagaAir or similar with no date restrictions: removes the main drawback.")],
   [("1", "Doesn’t fix date limits."), ("2", "Marginal."), ("4", "Copies the leader."), ("5", "Loses transferability, its edge.")])
dm(X, 38, "D", "Marketing", "Hard", "He’ll know his interview date only about two weeks ahead.",
   [("Fit", "Cozy_travel needs requests 21 days ahead and Ek Ke Sath Ek starts in mid-January; Cool_yatra lets him book now and use the free ticket for the interview trip.")],
   [("1", "Dates don’t fit."), ("2", "21-day notice fails."), ("3", "Same."), ("5", "Same.")])
dm(X, 39, "C", "Marketing", "Hard", "Travel 28 January, return 12 February.",
   [("Best", "Cozy_travel: one free ticket covers a leg and the second can be passed on; Ek Ke Sath Ek’s dates don’t fit, cash back saves only Gs 400 a ticket.")],
   [("1", "Dates don’t fit."), ("2", "Smaller saving."), ("4", "One free ticket only, not transferable."), ("5", "No saving.")])
dm(X, 40, "D", "Strategy", "Hard", "Rebut ‘adverse conditions’, then expose the sales story.",
   [("Order", "c (rivals posted record profits, so the economy isn’t the excuse), then b (sales volume rose), then e (it rose because of unprofitable pricing).")],
   [("1", "Starts weak."), ("2", "a is opinion."), ("3", "c must lead."), ("5", "c must lead.")])
