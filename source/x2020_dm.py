# -*- coding: utf-8 -*-
# XAT 2020: Decision Making (Q27–47).
from fmt import steps, final, p
from xatlib import nlst
from x2020 import X

def dm(qno, ans, topic, diff, hint, reason, rows, **kw):
    X.q(qno, ans, [topic], diff, hint, steps(*reason) + final(f"Option {'ABCDE'.index(ans) + 1}"), rows, **kw)

PRIN = {
 "people": p("Prefer honest, direct actions that solve the real problem and keep relationships intact."),
 "strategy": p("Use only facts given in the case. Pick what meets the goal at the lowest cost and risk, and think about the long run."),
 "ethics": p("Do not mislead customers or regulators; a fix that hides the problem is worse than one that costs more."),
}

X.group("27-29", "Three interns", concept=PRIN["people"])
dm(27, "B", "Career_Decisions", "Easy", "Be honest early and ask for guidance.",
 [("Best option", p("Telling her mentor about the gap and asking for advice is honest and gets help quickly."))],
 [("1", "Avoids the work."), ("3", "Leans on a rival intern."), ("4", "Gives up."), ("5", "Presumptuous.")])
dm(28, "E", "People_Management", "Medium", "Respect the mentor, but still capture the other side.",
 [("Best option", p("Interviewing the chosen employees and asking them why others are unhappy gives a fuller picture without defying the mentor."))],
 [("1", "Incomplete picture."), ("2", "Defies the mentor."), ("3", "Escalates."), ("4", "Evasive.")])
dm(29, "C", "Operations", "Hard", "Which facts suggest travel is more than needed?",
 [("3, 4, 5", p("Executives gain financially from travel (3), cost isn’t checked (4), and they decide frequency themselves (5): incentives to over-travel."))],
 [("1", "1 justifies travel."), ("2", "2 is irrelevant."), ("4", "2 is irrelevant."), ("5", "1 justifies travel.")], q=nlst(X.text(29)))

X.group("30-32", "Spring water from Bori", concept=PRIN["ethics"])
dm(30, "D", "Strategy", "Medium", "Settle it through the community, not bribes.",
 [("Best option", p("Villagers who benefit from the MNC’s jobs are best placed to persuade her."))],
 [("1", "A bribe."), ("2", "Vindictive."), ("3", "Buys illegal produce."), ("5", "Rewards a weak claim.")])
dm(31, "E", "Ethics", "Medium", "Keep the ‘natural’ promise truthful.",
 [("Best option", p("Sourcing uncontaminated natural water keeps the product honest, despite the cost."))],
 [("1", "Sells contaminated water."), ("2", "Misleading."), ("3", "Changes the product."), ("4", "Drastic.")])
dm(32, "D", "Strategy", "Medium", "A sustainable fix removes the source.",
 [("Best option", p("Helping farmers move to organic farming stops the runoff at source."))],
 [("1", "Hurts farmers."), ("2", "Gives up the premium."), ("3", "Avoids the problem."), ("5", "Costly and drastic.")])

X.group("33-35", "The Small Shop", concept=PRIN["strategy"])
dm(33, "E", "Strategy", "Medium", "Why can it keep its discount?",
 [("Best option", p("Villagers come to the shop because products are available at once, not mainly for price. Its edge is availability, so it need not change its pricing; the present discount already keeps it competitive."))],
 [("1", "A slogan."), ("2", "Too small."), ("3", "Argues for a smaller discount."), ("4", "Speculative.")])
dm(34, "A", "Operations", "Medium", "Variety without stockpiling expensive items.",
 [("Best option", p("Weekly buying from a city retailer adds variety on demand without minimum orders."))],
 [("2", "Cuts variety."), ("3", "Minimum orders mean stock."), ("4", "Space isn’t the issue."), ("5", "Cuts variety.")])
dm(35, "C", "Strategy", "Medium", "Repairs are a growing business.",
 [("Best option", p("With repairs growing 3–5% a year, giving up other brands for one emerging brand is a real cost to weigh."))],
 [("1", "Detail."), ("2", "Their need, not his."), ("4", "Irrelevant."), ("5", "Short-term sweetener.")])

X.group("36-38", "Deepti’s pillow covers", concept=PRIN["people"])
dm(36, "B", "Career_Decisions", "Easy", "What is certain from writing feedback?",
 [("Best option", p("She definitely gets to vent; the other outcomes are uncertain."))],
 [("1", "Not certain."), ("3", "Not in her control."), ("4", "Not certain."), ("5", "Not certain.")])
dm(37, "B", "Ethics", "Medium", "Feedback reports what happened.",
 [("Best option", p("Her feedback is accurate; the seller’s troubles don’t change it."))],
 [("1", "Arbitrary."), ("3", "Firing one person doesn’t change her experience."), ("4", "Unneeded."), ("5", "Dishonest.")])
dm(38, "B", "Ethics", "Medium", "The seller still hasn’t fixed her problem.",
 [("Best option", p("If they cared about customers, they would have sent the satin covers."))],
 [("1", "Not logical."), ("3", "She did receive them."), ("4", "Too general."), ("5", "Weaker.")])

X.group("39-41", "Rakesh’s job offer", concept=PRIN["strategy"])
dm(39, "A", "Career_Decisions", "Hard", "Weigh the new job’s terms and its fit.",
 [("5, 4, 2", p("High reward or dismissal (5) is the key risk; lack of recognition at SPCIL (4) pushes him; the first post near Dhanbad (2) keeps family close."))],
 [("2", "1 applies at SPCIL too."), ("3", "1 is weak."), ("4", "3 is minor."), ("5", "2 is more relevant than 3.")], q=nlst(X.text(39)))
dm(40, "C", "Career_Decisions", "Medium", "Will G&P keep him after the project?",
 [("Best option", p("Senior staff who began on such projects are still employed (though desk-bound): G&P keeps people on."))],
 [("1", "Irrelevant."), ("2", "One case."), ("4", "About other states."), ("5", "Personal bias.")])
dm(41, "E", "Ethics", "Hard", "Which question hints most at bribes?",
 [("Order", p("3 (getting a permit fast) is the strongest; 1 (EMIs on a low salary) hints at side income; 2 (managing without cooperation) mildly; 4 is a moral puzzle, least about bribes."))],
 [("1", "4 is weakest."), ("2", "4 isn’t strongest."), ("3", "3 is strongest."), ("4", "1 isn’t strongest.")], q=nlst(X.text(41)))

X.group("42-44", "Opening a bakery branch", concept=PRIN["strategy"])
dm(42, "A", "Strategy", "Medium", "Proof of existing demand.",
 [("Best option", p("Customers already travel from Ramnagar: demand exists."))],
 [("2", "Cheap space isn’t demand."), ("3", "Old supplier links."), ("4", "Crowded market."), ("5", "One rival’s weakness.")])
dm(43, "C", "Strategy", "Hard", "Evidence for eggless demand in Ramnagar.",
 [("2, 4, 1", p("Ramnagar’s market is at least 20% eggless (2); his Ramnagar customers buy only eggless (4); eggless is 30% of his sales (1)."))],
 [("1", "5 is weak."), ("2", "3 is a risk."), ("4", "3 is a risk."), ("5", "5 is weak.")], q=nlst(X.text(43)))
dm(44, "D", "Strategy", "Hard", "What matters: customers able to bake, growth, profit.",
 [("2, 3, 5, 1, 4", p("Customers own ovens (2); oven sales rising (3); higher margins (5); US success (1); working couples (4) is weakest."))],
 [("1", "5 above 3."), ("2", "3 first."), ("3", "US first is weak."), ("5", "3 first.")], q=nlst(X.text(44)))

X.group("45-47", "King Vanamali’s forests", concept=PRIN["strategy"])
dm(45, "A", "Policy", "Medium", "Pay mountain people for the service they provide.",
 [("Best option", p("Royalty from the plains rewards mountain people for keeping the forest."))],
 [("2", "Symbolic."), ("3", "Punitive."), ("4", "Unclear."), ("5", "Indirect.")])
dm(46, "D", "Strategy", "Medium", "Earn from the forest without clearing it.",
 [("Best option", p("Premium prices and hunting permits monetise the forest sustainably."))],
 [("1", "Limits markets."), ("2", "Leaves home."), ("3", "Illegal and harmful."), ("5", "Hostile.")])
dm(47, "E", "Policy", "Hard", "Rank by sustainable prosperity.",
 [("Order", p("5 (limited rotational mining) balances best; 3 (mining with afforestation in the plains) offsets damage; 2 (rainwater harvesting) partly; 4 (no mining) gives up wealth; 1 (full mining with royalty) is least sustainable."))],
 [("1", "2 above 3."), ("2", "4 isn’t first."), ("3", "4 isn’t first."), ("4", "1 isn’t fourth.")], q=nlst(X.text(47)))
