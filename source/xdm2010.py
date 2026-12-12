# -*- coding: utf-8 -*-
# XAT 2010: Decision Making questions (Q19–28 of the 2008–12 collection).
from xdmlib import make, dm, PEOPLE, STRAT, nlst

X = make(2010, 10)
X.group("19-22", "Guruji’s guidance", directions="Read the case and answer questions 19 to 22.", concept=STRAT)
dm(X, 19, "C", "Ethics", "Easy", "He wants both business and a clean environment.",
   [("Best", "Do business while ensuring no environmental damage: resolves the dilemma instead of dropping one side.")],
   [("1", "A slogan."), ("2", "Gives up his goal of contributing through enterprise."), ("4", "Waits on the government."), ("5", "Evasive.")])
dm(X, 20, "D", "Policy", "Medium", "Balance development, environment and efficiency.",
   [("Best", "Eco-tourism through public-private partnership with NGOs: checks and balances plus synergy between government and entrepreneurs.")],
   [("1", "Locals want development."), ("2", "Ignores the environment."), ("3", "Government alone risks inefficiency."), ("5", "Only part of a policy.")])
dm(X, 21, "B", "Policy", "Medium", "Penalise harm, reward good, for everyone.",
   [("Best", "A cess on all polluters, citizens and industry, plus rewards for afforestation: both stick and carrot.")],
   [("1", "Taxes all businesses, polluting or not."), ("3", "Ties duty to profit, not to harm."), ("4", "Ignores the environment."), ("5", "Only a carrot.")])
dm(X, 22, "D", "Policy", "Hard", "A quick win: counter the unemployment charge with facts.",
   [("Best", "Point to the jobs created by the clean-up drive that the opposition left out: rebuts the charge directly without mud-slinging.")],
   [("1", "Personal attack."), ("2", "Doesn’t answer the unemployment charge."), ("3", "Accusatory, and fails if unemployment rose."), ("5", "No evidence.")])
X.group("23-25", "Turbulence for Indian airlines", directions="Read the passage and answer questions 23 to 25.", concept=STRAT)
dm(X, 23, "A", "Strategy", "Easy", "What does the passage actually blame?",
   [("Reasons", "Rising ATF prices and a falling passenger load.")],
   [("2", "Service quality isn’t mentioned."), ("3", "Service quality isn’t mentioned."), ("4", "Staff travel to Dubai isn’t a cause."), ("5", "Includes both.")], q=nlst(X.text(23)))
dm(X, 24, "D", "Strategy", "Medium", "Air India loses about Rs 10 crore a day.",
   [("Air India", "10 × 366 days (2008 is a leap year) = Rs 3,660 crore."), ("Rest", "10,000 − 3,000 − 3,660 = Rs 3,340 crore.")],
   [("1", "The passage gives Air India’s daily loss."), ("2", "Uses 365 days and other slips."), ("3", "Wrong subtraction."), ("5", "D fits.")])
dm(X, 25, "B", "Strategy", "Medium", "Would lower fares raise load enough?",
   [("Verdict", "We don’t know how fares would change demand or costs: the data can’t decide it.")],
   [("1", "Unsupported."), ("3", "Unsupported."), ("4", "Unsupported."), ("5", "B fits.")])
X.group("26-28", "Drug testing in racket", directions="Read the case and answer questions 26 to 28.", concept=STRAT)
dm(X, 26, "B", "Policy", "Medium", "Good image + lasting impact.",
   [("Best", "Meet the players’ security worries, then enforce drug testing: clean sport and public support both follow.")],
   [("1", "Coercive; the club can resist."), ("3", "Partisan."), ("4", "Irrelevant."), ("5", "Absurd.")])
dm(X, 27, "B", "Policy", "Medium", "What would force his hand?",
   [("Rationale", "The next World Cup is in a DTC country: without compliance the team can’t play, which no politician can afford.")],
   [("1", "Political game, not a reason."), ("3", "Not his aim."), ("4", "Power isn’t a reason."), ("5", "Weaker than losing the World Cup.")])
dm(X, 28, "D", "Policy", "Hard", "EXCEPT: which point is unrelated to schedule privacy?",
   [("Except", "Stadium security has nothing to do with disclosing whereabouts in advance; every other point bears on that risk.")],
   [("1", "Relevant."), ("2", "Relevant."), ("3", "Relevant: data theft."), ("5", "Relevant: unvetted officers.")])
