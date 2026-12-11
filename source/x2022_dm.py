# -*- coding: utf-8 -*-
# XAT 2022: Decision Making (Q27–47).
from fmt import steps, final, p
from x2022 import X

def dm(qno, ans, topic, diff, hint, reason, rows, **kw):
    X.q(qno, ans, [topic], diff, hint, steps(*reason) + final(f"Option {'ABCDE'.index(ans) + 1}"), rows, **kw)

PRIN = {
 "people": p("Prefer actions that solve the real problem, are fair to everyone affected, and keep relationships workable; avoid going public or using power to settle scores."),
 "strategy": p("Use only facts given in the case. Pick the option that meets the stated goal at the lowest cost and risk."),
 "policy": p("A good policy is applied evenly; exceptions should come through a fair process, not favours."),
}

X.group("27-29", "Dr. Raghubir’s old SUV", concept=PRIN["strategy"])
dm(27, "B", "Career_Decisions", "Medium", "What shows the SUV will remain usable?",
 [("Best option", p("Lawyers, who know the law, are buying non-compliant SUVs in his city: a strong signal that using one will stay legal for a while."))],
 [("1", "A mechanic isn’t an authority on law."), ("3", "Old SUVs may be banned anyway."), ("4", "Relying on favours is unethical."), ("5", "Other cities, other norms.")])
dm(28, "E", "Career_Decisions", "Medium", "Gentle: keep the SUV, just cut daily use.",
 [("Best option", p("Having the secretary drive him on weekdays cuts daily use without asking him to give up his prized car."))],
 [("1", "Public transport is a big change for a busy doctor."), ("2", "Retrofitting keeps daily use."), ("3", "Drastic."), ("4", "Asks him to sell it.")])
dm(29, "C", "Career_Decisions", "Hard", "What matters most for buying an EV now?",
 [("Ranking", p("Q (same look and feel, within budget) matters most to a man proud of his SUV; T (a fair trade-in) makes it easy now; P (daily commute covered) is enough; S (future highway charging) is a bonus; R (speed limit) hardly matters for a 10-minute commute."))],
 [("1", "Puts the trade-in above the car itself."), ("2", "R is least important."), ("4", "R too high."), ("5", "S is a future possibility.")], q=X.text(29).replace(" P. ", "\n\nP. ").replace(" Q. ", "\n\nQ. ").replace(" R. ", "\n\nR. ").replace(" S. ", "\n\nS. ").replace(" T. ", "\n\nT. ").replace(" The above listed", "\n\nThe above listed"))

X.group("30-32", "A school’s fee shortfall", concept=PRIN["policy"])
dm(30, "E", "Policy", "Medium", "Separate those who can pay from those who can’t.",
 [("Best option", p("Asking for proof of distress protects genuine cases and pushes those taking advantage to pay."))],
 [("1", "Harassment."), ("2", "Public panic."), ("3", "Discounts reward the delay."), ("4", "Unfair to students.")])
dm(31, "C", "Operations", "Hard", "What helps immediately and is in the school’s control?",
 [("Ranking", p("Q (withhold part of salaries) acts at once on costs; R (pay or prove distress) brings money in fast; S (pausing classes) signals urgency; P (appeals to industrialists) and T (new sections) take longer."))],
 [("1", "Leads with a slow appeal."), ("2", "New sections take time."), ("4", "Appeals first."), ("5", "Pausing classes before simpler steps.")],
 q=X.text(31).replace(" P. ", "\n\nP. ").replace(" Q. ", "\n\nQ. ").replace(" R. ", "\n\nR. ").replace(" S. ", "\n\nS. ").replace(" T. ", "\n\nT. ").replace(" Biswas is tasked", "\n\nBiswas is tasked"))
dm(32, "A", "Policy", "Medium", "Which fact makes a pay cut look like a normal response?",
 [("Best option", p("Peer schools under similar strain have cut pay: a precedent the trustees will accept."))],
 [("2", "May seem petty."), ("3", "Moral pressure, not a reason."), ("4", "Argues against."), ("5", "True of every school.")])

X.group("33-35", "Housing at a research unit", concept=PRIN["policy"])
dm(33, "D", "Policy", "Medium", "Internal moves don’t take a house from the queue.",
 [("Best option", p("Moving Harsh to 224 and giving his house to Sauf keeps the queue intact: Sauf still gets the next house."))],
 [("1", "Pushes the swap onto them."), ("2", "He already has a house."), ("3", "His move doesn’t break the policy."), ("5", "A new rule is beyond the CAO.")])
dm(34, "D", "Policy", "Medium", "Help him without breaking the queue.",
 [("Best option", p("Helping him find a city house, with free transport for a while, meets his need without unfairness to others in the queue."))],
 [("1", "Passes the buck."), ("2", "Puts the burden on others."), ("3", "Unhelpful."), ("5", "Changes rules for one case.")])
dm(35, "E", "Operations", "Medium", "Fix the noise.",
 [("Best option", p("Soundproof windows remove the cause of the discomfort."))],
 [("1", "Pays for, but doesn’t fix, the noise."), ("2", "Defeats campus housing."), ("3", "Unrelated."), ("4", "Hurts production.")])

X.group("36-38", "A bridge to Korkai island", concept=PRIN["people"])
dm(36, "E", "Strategy", "Medium", "Effective support comes from the village’s own authority.",
 [("Best option", p("A Panchayat resolution, which he can push as a member, carries formal weight."))],
 [("1", "Self-interested and extreme."), ("2", "Unverified claim."), ("3", "Hurts villagers."), ("4", "An NGO has less standing than the Panchayat.")])
dm(37, "E", "Strategy", "Medium", "Win the public on the project’s merits.",
 [("Best option", p("Publicising the benefits builds support and protects her pro-development image."))],
 [("1", "Looks like buying support."), ("2", "Compromise may dilute the project."), ("3", "Moves the project."), ("4", "Personal attacks backfire.")])
dm(38, "C", "Career_Decisions", "Medium", "Show her own merit.",
 [("Best option", p("Showcasing her own achievements speaks to her identity without commenting on her father."))],
 [("1", "Unfocused."), ("2", "Takes sides publicly."), ("4", "Hides, not shows, identity."), ("5", "Ties her to his cause.")])

X.group("39-41", "Dileep’s dosa stall", concept=PRIN["strategy"])
dm(39, "E", "Strategy", "Medium", "His selling point is low prices.",
 [("Best option", p("If the cheapest dish in the food court is ₹200, the place serves a pricier crowd: a poor fit for his ₹25–40 dosas."))],
 [("1", "A minor loss of hours."), ("2", "A plus."), ("3", "A plus."), ("4", "A plus.")])
dm(40, "D", "Strategy", "Medium", "Keep the core customers and attract new ones.",
 [("Best option", p("Restoring old prices brings back staff, and higher-priced varieties appeal to visitors."))],
 [("1", "Discrimination by customer type."), ("2", "Ignores visitors."), ("3", "Drives staff away."), ("5", "Not his specialty.")])
dm(41, "E", "Strategy", "Medium", "Move staff demand out of the stall without losing it.",
 [("Best option", p("Discounted phone orders delivered to the staff room keep staff sales while freeing the stall for visitors."))],
 [("1", "Penalises loyal customers."), ("2", "Not his call."), ("3", "Doesn’t fix the image."), ("4", "Needs management approval and splits his effort.")])

X.group("42-44", "A professor’s probation", concept=PRIN["policy"])
dm(42, "A", "People_Management", "Medium", "Fair to her, clear to others.",
 [("Best option", p("Appreciating her outreach while stating that research and teaching decide confirmation is fair and sends the message."))],
 [("2", "Premature: a year remains."), ("3", "Punitive."), ("4", "Overreaching."), ("5", "Unfair.")])
dm(43, "D", "Policy", "Medium", "Keep the rule, give her a fair chance.",
 [("Best option", p("Extending probation with a clear consequence upholds the standard without losing her immediately."))],
 [("1", "Confirms despite the rule."), ("2", "A contract dodges the rule."), ("3", "Breaks the rule."), ("5", "Pushes her out.")])
dm(44, "C", "Policy", "Medium", "No policy change, but a clear message to her.",
 [("Best option", p("Telling her the institute wants to keep her, while research decides confirmation, is honest and keeps the policy."))],
 [("1", "Shaming."), ("2", "Confirms anyway."), ("4", "Retaliation."), ("5", "Confirms anyway.")])

X.group("45-47", "A team assignment", concept=PRIN["policy"])
dm(45, "C", "People_Management", "Medium", "Teams were a privilege; they handle their own issues.",
 [("Best option", p("The team chose to collaborate; covering for a member is their job, and others met the deadline."))],
 [("1", "Breaks up the team’s work."), ("2", "Penalises the whole team."), ("4", "Unfair burden."), ("5", "Too late to disband.")])
dm(46, "E", "Policy", "Medium", "Individuals chose to work alone.",
 [("Best option", p("Grade the same assignment the same way: working alone was a choice."))],
 [("1", "Punishes teams."), ("2", "Penalises teams."), ("3", "Rewards a choice."), ("4", "Wastes everyone’s effort.")])
dm(47, "E", "Ethics", "Hard", "Submissions are by team; each team signed off.",
 [("Best option", p("Both teams submitted copied work as a team, so the stated penalty applies to both teams."))],
 [("1", "Lets copying go."), ("2", "The teams own their submissions."), ("3", "Confession doesn’t erase copying."), ("4", "Aashi shared too.")])
