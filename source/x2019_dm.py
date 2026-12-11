# -*- coding: utf-8 -*-
# XAT 2019: Decision Making (Q27–47).
from fmt import steps, final, p
from xatlib import nlst
from x2019 import X

def dm(qno, ans, topic, diff, hint, reason, rows, **kw):
    X.q(qno, ans, [topic], diff, hint, steps(*reason) + final(f"Option {'ABCDE'.index(ans) + 1}"), rows, **kw)

PRIN = {
 "people": p("Prefer honest, direct actions within your role that solve the problem and keep relationships intact."),
 "strategy": p("Use only facts given in the case. Pick what meets the goal at the lowest cost and risk."),
 "ethics": p("Do not mislead customers or stakeholders; the right answer keeps faith with all sides."),
}

X.group("27-30", "An HR manager’s week", concept=PRIN["people"])
dm(27, "A", "People_Management", "Medium", "Empathise, explain, be transparent.",
 [("Best option", p("Acknowledge his feelings, stand by a fair process, and offer to share the assessment."))],
 [("2", "Passes the buck."), ("3", "Doesn’t address it."), ("4", "Dismissive."), ("5", "A threat.")])
dm(28, "E", "Operations", "Medium", "Criteria first, then systematic rating, then price.",
 [("Order", p("3: get the criteria from those who decide; 1: rate all 20 on them; 2: price as a filter. 4 (copying someone else) is weakest."))],
 [("1", "Starts with hearsay."), ("2", "Skips criteria."), ("3", "Price before rating."), ("4", "Rates before criteria.")], q=nlst(X.text(28)))
dm(29, "B", "Hiring", "Medium", "Retention comes from value fit.",
 [("Order", p("2: attract value-fit candidates and re-check them; 1: shortlist on values; 3: the old process is the fallback."))],
 [("1", "Advice before design."), ("3", "Old process had turnover."), ("4", "1 before 2."), ("5", "4 is weak.")], q=nlst(X.text(29)))
dm(30, "D", "Operations", "Medium", "Meet the head’s need without wrecking the schedule.",
 [("Order", p("2: a separate agency as a special case; 4: run sessions yourself after hours; 3: fill dropouts; 1: refusing is last."))],
 [("1", "Refusal second."), ("2", "Dropouts first is uncertain."), ("3", "Dropouts first."), ("5", "Refusal too early.")], q=nlst(X.text(30)))

X.group("31-32", "An unspent publicity budget", concept=PRIN["strategy"])
dm(31, "D", "Operations", "Medium", "Spend well, quickly, using expertise.",
 [("Best option", p("A specialist agency can do the missing study within a fortnight and spend the budget usefully."))],
 [("1", "Wasteful."), ("2", "No time or analysis."), ("3", "Gives up the budget."), ("5", "Gives up the budget.")])
dm(32, "C", "Operations", "Medium", "New things need publicity.",
 [("Best option", p("A major new scheme must be publicised: a real need to spend."))],
 [("1", "Cheaper, not needed."), ("2", "About service."), ("4", "Helps targeting, not size."), ("5", "Capacity, not need.")])

X.group("33-35", "A hospital’s mentoring plan", concept=PRIN["people"])
dm(33, "E", "People_Management", "Medium", "Ask, agree, plan.",
 [("Order", p("1: survey stakeholders; 2: build consensus; 3: an action plan with costs."))],
 [("1", "Pricing packages is off-goal."), ("2", "Skips the survey."), ("3", "Packages first."), ("4", "Packages first.")], q=nlst(X.text(33)))
dm(34, "A", "People_Management", "Medium", "What do doctors, paramedics and patients each want?",
 [("Best option", p("More income for doctors and paramedics and a better setting for patients covers all three."))],
 [("2", "Patients only."), ("3", "Misses patients."), ("4", "Misses paramedics."), ("5", "Unethical.")])
dm(35, "E", "People_Management", "Medium", "Interactive and daily.",
 [("Best option", p("Daily group discussions are interactive, cheap and peer-led."))],
 [("1", "One-way."), ("2", "Individual."), ("3", "One-way lectures."), ("4", "Top-down.")])

X.group("36-38", "Drug testing in ‘Racket’", concept=PRIN["strategy"])
dm(36, "B", "Policy", "Medium", "Enforce the rule and remove the players’ objection.",
 [("Best option", p("Drug testing with security for players meets the standard and answers their concern."))],
 [("1", "Force breeds unrest."), ("3", "Irrelevant."), ("4", "Extreme."), ("5", "Takes sides.")])
dm(37, "C", "Policy", "Medium", "An external, practical reason.",
 [("Best option", p("The next World Cup host requires DTC: without it, the team can’t compete."))],
 [("1", "Personal bias."), ("2", "Others’ wishes."), ("4", "Personal feud."), ("5", "Authority, not reason.")])
dm(38, "E", "Policy", "Hard", "Which point is not about the security of the schedules?",
 [("Except", p("Stadium security is unrelated to DTC’s data confidentiality."))],
 [("1", "About data security."), ("2", "About data access."), ("3", "About schedule leaks."), ("4", "About personal security.")])

X.group("39-41", "Rich and poor in one school", concept=PRIN["people"])
dm(39, "E", "Policy", "Medium", "Give the affluent parents a reason they value.",
 [("Best option", p("Government rankings reward such policies: inclusion improves the school’s standing."))],
 [("1", "Gives in."), ("2", "Stigmatises."), ("3", "Process, not persuasion."), ("4", "Restates policy.")])
dm(40, "E", "Policy", "Medium", "Sensitivity and self-motivation.",
 [("Choice", p("Involve councils (1), team learning (2) and reflection (4)."))],
 [("1", "3 is supervisory."), ("2", "5 breeds competition."), ("3", "5 breeds competition."), ("4", "5 and 3.")], q=nlst(X.text(40)))
dm(41, "C", "Policy", "Easy", "Empowerment means making learning meaningful.",
 [("Best option", p("Relating learning to real life empowers students."))],
 [("1", "Not empowerment."), ("2", "Achievement, not empowerment."), ("4", "Divisive."), ("5", "Not the point.")])

X.group("42-45", "An ice-cream franchise", concept=PRIN["strategy"])
dm(42, "C", "Strategy", "Medium", "What makes the venture attractive?",
 [("Best option", p("Pricing power without losing customers means good margins despite high rent."))],
 [("1", "Weak."), ("2", "Financing only."), ("4", "Different business."), ("5", "Negative.")])
dm(43, "E", "Strategy", "Easy", "Which is positive?",
 [("Least demotivating", p("A profitable franchise in Hyderabad is encouraging."))],
 [("1", "Risk."), ("2", "Pressure."), ("3", "Cost."), ("4", "Demand risk.")])
dm(44, "E", "Strategy", "Medium", "Her reason: the college crowd.",
 [("Best option", p("She believes college-goers want the latest in ice creams."))],
 [("1", "A minus."), ("2", "Not her reason."), ("3", "Teenagers are in Jangaon."), ("4", "Not Kazipet.")])
dm(45, "B", "Strategy", "Medium", "Long-run viability.",
 [("Best option", p("A steadily growing customer base matters most."))],
 [("1", "Short-term."), ("3", "Secondary."), ("4", "One factor."), ("5", "Financing detail.")])

X.group("46-47", "A delayed car launch", concept=PRIN["ethics"])
dm(46, "E", "Strategy", "Hard", "Keep customers engaged honestly and fix supply.",
 [("Choice", p("Ads to keep interest (3), an imported-parts launch at a premium (4), and a bonus to revive the supplier plant (5)."))],
 [("1", "Sends customers away; 2 is deceptive."), ("2", "2 is deceptive."), ("3", "2 is deceptive."), ("4", "1 sends customers away.")], q=nlst(X.text(46)))
dm(47, "B", "Ethics", "Medium", "Take the deposit transparently.",
 [("Best option", p("Collect it while making clear that delivery and price follow company policy."))],
 [("1", "Arbitrary split."), ("3", "Process detail; misses the disclosure."), ("4", "Dishonest."), ("5", "Loses the customer.")])
