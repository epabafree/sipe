# -*- coding: utf-8 -*-
# XAT 2012: Decision Making questions (Q41–65 of the 2008–12 collection).
import re
from fmt import table
from xdmlib import make, dm, PEOPLE, STRAT, nlst, p

X = make(2012, 25)
def rom(t):
    t = re.sub(r"\s*\n\n\s*", " ", t)
    t = re.sub(r"\s(?=(?:I|II|III|IV|V)\.\s)", "\n\n", t)
    return re.sub(r"\s(?=(?:Which of|The option that))", "\n\n", t)

X.group("41-42", "A letter about committee officers", directions="Read the letter and answer questions 41 and 42.", concept=STRAT)
dm(X, 41, "D", "Logical_Reasoning", "Medium", "The rule covers officers.",
   [("Flaw", "Rao and Ajit are only nominated, not yet officers, so no rule is broken yet.")],
   [("1", "They may be ordinary members there."), ("2", "Irrelevant."), ("3", "Irrelevant."), ("5", "Irrelevant.")])
dm(X, 42, "E", "Logical_Reasoning", "Medium", "Once confirmed, they share two committees.",
   [("Exhaustive", "One leaves the Cultural Committee and the other the Disciplinary Committee: both clashes resolved fairly.")],
   [("1", "Irrelevant."), ("2", "Too drastic."), ("3", "Leaves the Disciplinary clash."), ("4", "Same.")])
X.group("43-45", "A car launched in China first", directions="Read the case and answer questions 43 to 45.", concept=STRAT)
dm(X, 43, "D", "Logical_Reasoning", "Hard", "30% share was 200% above expectation, not a 200% sales rise.",
   [("Neither", "I misreads the 200% and can’t pin the lost share on Baft and Hebe; II has no basis in the case.")],
   [("1", "Misreads the data."), ("2", "Unsupported."), ("3", "Neither holds."), ("5", "Neither holds.")])
dm(X, 44, "B", "Marketing", "Easy", "Keep the customer now.",
   [("Best", "Offer another PAC model with a substantial discount and gifts: keeps the sale and the goodwill.")],
   [("1", "Waiting angers them."), ("3", "Not the customer’s concern."), ("4", "Doesn’t help customers."), ("5", "Long-term, not now.")])
dm(X, 45, "C", "Ethics", "Medium", "Cash flow, but honestly.",
   [("Best", "Take the full deposit after making clear delivery depends on company policy: maximises cash and stays fair.")],
   [("1", "Deceptive."), ("2", "Less cash."), ("4", "No cash."), ("5", "Not his cash flow.")])

TRAVEL = table(["Leg", "Door to door"], [
    ["AI 9810 out", "04:00 → 11:15"], ["AI 810 out", "11:25 → 18:40"], ["IT 3348 out", "15:20 → 22:35"],
    ["12801 out", "06:35 → 05:25 +1"], ["12443 out", "15:45 → 11:10 +1"],
    ["AI 9809 back", "03:20 → 10:35"], ["AI 809 back", "08:30 → 15:45"], ["IT 3347 back", "14:40 → 21:55"],
    ["12444 back", "16:45 → 10:45 +1"], ["12802 back", "21:45 → 20:15 +1"]])
X.group("46-49", "Getting to Delhi and back", directions="Read the case and answer questions 46 to 49.",
   setsol="<p>Door-to-door timings, using the 3-hour drive to Ranchi, the 1-hour check-in, the drives in Delhi and 5 minutes lost at each station:</p>" + TRAVEL,
   concept=p("Turn every option into door-to-door times first; then compare total time away or waiting."))
dm(X, 46, "B", "Operations", "Hard", "Six hours of work, then the first workable return.",
   [("Times", "AI 9810 + 12802: out 04:00 day 1, work 11:15–17:15, catch the 22:20 train, home 20:15 day 2: 40 h 15 min, the least."),
    ("Others", "AI 9810 + IT 3347: 41 h 55 min. IT 3348 + AI 9809: 43 h 15 min. AI 9810 + 12444: 54 h 45 min. 12443 + 12444: 67 h.")],
   [("1", "1 h 40 min longer."), ("3", "Longer."), ("4", "Much longer."), ("5", "Misses the 17:20 train on day 1.")])
dm(X, 47, "D", "Operations", "Hard", "Work must sit inside 09:00–17:00, so it runs 09:00–15:00 on a working day.",
   [("Times", "AI 810 + AI 9809: out 11:25 day 1, work 09:00–15:00 day 2, fly 05:50 day 3, home 10:35: 47 h 10 min."),
    ("Others", "IT 3348 + IT 3347 would need leaving the client at 14:40, before the six hours end, so she flies back a day later: 54 h 35 min. AI 9810 + AI 9809: 54 h 35 min. 12801 + 12802: 61 h 40 min. 12443 + 12444: 67 h.")],
   [("1", "67 h."), ("2", "61 h 40 min."), ("3", "54 h 35 min."), ("5", "Leaving at 14:40 cuts the work short; done properly it takes 54 h 35 min.")])
dm(X, 48, "E", "Operations", "Hard", "She can leave only after 16:00 on 8 January.",
   [("Times", "AI 9810 on the 9th (out 04:00), work 11:15–17:15, AI 9809 on the 10th, home 10:35: 30 h 35 min."),
    ("Others", "12443 leaves at 15:45, so only on the 9th: with AI 9809 42 h 50 min, with 12444 67 h. Train 12801 doesn’t run from Delhi.")],
   [("1", "67 h."), ("2", "42 h 50 min."), ("3", "12801 doesn’t run back."), ("4", "12801 doesn’t run back.")])
dm(X, 49, "D", "Operations", "Medium", "Waiting = time between finishing work and leaving for the return.",
   [("Waits", "AI 810 + AI 9809: done 00:40, leave 03:20: 2 h 40 min, the least. 12801 + IT 3347: 3 h 15 min; IT 3348 + AI 809: 3 h 55 min; AI 9810 + 12802: 4 h 30 min; 12443 + 12802: 4 h 35 min.")],
   [("1", "3 h 15 min."), ("2", "4 h 35 min."), ("3", "4 h 30 min."), ("5", "3 h 55 min.")])
X.group("50-55", "An ERP rush at a business advisory group", directions="Read the case and answer questions 50 to 55.", concept=PEOPLE)
dm(X, 50, "E", "Change_Management", "Medium", "The old timers carry the coordination; involve them.",
   [("Better", "Put the idea to BAG and ask them to check feasibility before committing.")],
   [("1", "A deadline without buy-in."), ("2", "Advice isn’t the gap."), ("3", "Excludes the old timers who do the work."), ("5", "D cuts needed help.")])
dm(X, 51, "E", "Change_Management", "Easy", "What set it off?", [("Immediate cause", "Shiv’s unilateral decisions: deadline, weekend work, threats.")],
   [("1", "Background, not immediate."), ("2", "No evidence."), ("3", "Not the issue."), ("4", "No infighting shown.")])
dm(X, 52, "D", "Change_Management", "Hard", "Deliver the ERP without breaking routine work.",
   [("Best", "Plan work routines around the project and hire extra hands for ad-hoc work and the ERP load.")],
   [("1", "Quits."), ("2", "Firing deepens the revolt."), ("3", "Splits the group."), ("5", "Weekend outings in a crisis.")])
dm(X, 53, "B", "Change_Management", "Medium", "Which problem has no basis in the case?",
   [("Not hinted", "That younger members can’t work with older ones; the friction is with Shiv’s decisions, not between colleagues.")],
   [("1", "Hinted: fresh MBAs for new ideas."), ("3", "Hinted: 6 months for 14."), ("4", "Stated."), ("5", "Shown.")])
dm(X, 54, "A", "Change_Management", "Easy", "Experienced team, new leader.",
   [("Best", "Ask the members for their views and ideas: uses their experience and earns trust.")],
   [("2", "Wastes experience."), ("3", "Distance."), ("4", "Sets groups against each other."), ("5", "Divide and rule.")])
dm(X, 55, "E", "Change_Management", "Medium", "What did the case show an ERP team needs?",
   [("Inference", "People who know the operations well plus people who know current ERP technology.")],
   [("1", "BAG had that mix and still struggled."), ("2", "Unsupported."), ("3", "Unsupported."), ("4", "Problem-solvers isn’t the point.")])

DRIVERS = table(["Name", "Educ.", "Exp.", "₹/mo"], [
    ["Sunder", "PG", "7 y", "18,000"], ["Mani", "IX", "1 y", "8,000"], ["Chintan", "Grad.", "20 y", "20,000"],
    ["Bal Singh", "Literate", "20+ y", "15,000"], ["Chethan", "XII", "10 y", "12,000"]])
ctx = X.G["56-58"]["text"]
i = ctx.find("Name Age Educational"); j = ctx.find("Dev is primarily looking")
REMARKS = ("<b>Sunder</b>: ex-employers highly satisfied, but he switches jobs every six months and won’t commit beyond six months.\n\n"
           "<b>Mani</b>: claims over a year’s experience without certificates; got a ₹2,000 raise last month for good performance as a driver.\n\n"
           "<b>Chintan</b>: a driver only for the last year, after losing his stenographer’s job; forced into driving.\n\n"
           "<b>Bal Singh</b>: Ram Singh’s cousin; stood in for Ram whenever he was on leave; now drives for Dev’s in-laws; strongly recommended by Ram; knowledge and contacts in the firm as good as Ram’s.\n\n"
           "<b>Chethan</b>: temporary driver with Dev’s main competitor for three years; the competitor offers him to Dev temporarily; willing to stay long-term for a ₹500 annual raise, reasonable by market standards.")
X.group("56-58", "Choosing a driver", context=ctx[:i].strip() + "\n\n" + DRIVERS + "\n\n" + REMARKS + "\n\n" + ctx[j:].strip(),
        directions="Read the case and answer questions 56 to 58.", concept=STRAT)
dm(X, 56, "C", "People_Management", "Medium", "Stable, trustworthy, experienced, a Ram replacement.",
   [("Dev’s choice", "Bal Singh: long experience, Ram’s trusted stand-in, same contacts, and not young.")],
   [("1", "Offered by a competitor: trust risk."), ("2", "A reluctant, recent driver."), ("4", "Young and unproven."), ("5", "Leaves every six months.")])
dm(X, 57, "A", "People_Management", "Hard", "Check each party’s own preferences only.",
   [("I", "Dev: most Bal Singh; least Chethan (a competitor’s man, so untrustworthy). Conforms."),
    ("II", "The family’s least preferred would be young Mani, not Chintan."), ("III", "The HR manager would least want Bal Singh but has no reason to most want Chethan over others.")],
   [("2", "II fails."), ("3", "II fails."), ("4", "II and III fail."), ("5", "II and III fail.")], q=rom(X.text(57)))
dm(X, 58, "C", "People_Management", "Medium", "Senior staff resented Ram’s informal influence.",
   [("Rejected", "Bal Singh, who would bring the same influence back.")],
   [("1", "No such clash."), ("2", "No clash with seniors."), ("4", "No clash with seniors."), ("5", "No clash with seniors.")])
X.group("59-60", "An elocution competition on a weekend", directions="Read the case and answer questions 59 and 60.", concept=PEOPLE)
dm(X, 59, "B", "People_Management", "Easy", "Seen as fair to teachers who give up a weekend.",
   [("Best", "Compensate those who volunteer.")],
   [("1", "Adds more weekend work."), ("3", "Slow and indirect."), ("4", "Rigged committee."), ("5", "Autocratic.")])
dm(X, 60, "B", "People_Management", "Medium", "What benefits the school most?",
   [("Recommend", "II (an open discussion to surface problems and solutions) and IV (compensation for the extra day).")],
   [("1", "I is an attack."), ("3", "I and III don’t help."), ("4", "I is an attack."), ("5", "I is an attack.")], q=rom(X.text(60)))
X.group("61-63", "Morals and ethics among contractors", directions="Read the case and answer questions 61 to 63.",
        concept=p("Use the case’s own definitions: morals = society’s code for individual survival; ethics = an individual’s code for society’s survival, with ‘society’ as each person draws it."))
dm(X, 61, "E", "Ethics", "Hard", "Naresh’s ‘society’ is himself, his family and his workers.",
   [("By the case’s definition", "Paying bribes keeps that society going, so by his own code he is totally ethical.")],
   [("1", "Judges by outside standards."), ("2", "Same."), ("3", "Not supported."), ("4", "He fully follows his code.")],
   q=X.text(61) + "\n\nWhich of the following can be concluded?")
dm(X, 62, "C", "Ethics", "Hard", "Judge each man by his own code, as the case defines ethics.",
   [("Naresh", "His ‘society’ is himself, his family and his workers. Defending his bids to stay in government work protects them, whatever it says about private clients or the supervisor: ethical by his code."),
    ("Srikumar", "His code is to help fellow contractors and stand together against outside threats; backing Naresh fits it: ethical.")],
   [("1", "Uses an outside standard."), ("2", "Naresh also acts for his own ‘society’."), ("4", "Srikumar can be judged: he follows his code."), ("5", "Srikumar follows his code.")])
dm(X, 63, "D", "Ethics", "Hard", "Morals = society’s code for individual survival.",
   [("Conclusion", "By keeping quiet, the contractors protected each one’s survival (no suspicion, no endless court cases), and by stopping Naresh they kept him from acting against that code: they were moral and kept him moral.")],
   [("1", "Not shown."), ("2", "Reverses the definitions."), ("3", "Not shown."), ("5", "Not shown.")])
X.group("64-65", "Changing how salaries are set", directions="Read the case and answer questions 64 and 65.", concept=PEOPLE)
dm(X, 64, "E", "People_Management", "Medium", "Pay on three measures instead of one.",
   [("Likely", "He would have to work harder on two new measures to stay on top.")],
   [("1", "Overstates."), ("2", "Not known."), ("3", "Weaker."), ("4", "Not known.")])
dm(X, 65, "E", "People_Management", "Easy", "The firm decides by deliberation and consensus.",
   [("Justified", "It needs time to discuss and reach consensus.")],
   [("1", "Petty."), ("2", "Not supported."), ("3", "Irrelevant."), ("4", "It’s the firm that needs time.")])
