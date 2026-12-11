# -*- coding: utf-8 -*-
# XAT 2024: Decision Making (Q29–49).
from fmt import steps, final, p
from x2024 import X

def dm(qno, ans, topic, diff, hint, reason, rows, **kw):
    X.q(qno, ans, [topic], diff, hint, steps(*reason) + final(f"Option {'ABCDE'.index(ans) + 1}"), rows, **kw)

PRIN = {
 "people": p("Prefer actions that deal with the real issue directly and keep working relationships intact; go over someone’s head or go public only when direct routes have failed."),
 "ethics": p("Weigh the harm to the person wronged against the decision-maker’s own risk; the best answer repairs the wrong at the lowest cost to everyone else."),
 "strategy": p("Use only facts given in the case. Pick the option that meets the stated goal at the lowest cost and risk."),
 "policy": p("A good policy changes behaviour at the source, applies to everyone alike, and is cheap to verify."),
}

X.group("29-31", "The missing ring", concept=PRIN["ethics"])
dm(29, "A", "Ethics", "Medium", "What would stop her? A real cost to herself.",
 [("Her situation", p("Sharda badly needs this job; she has lost two before.")),
  ("Best option", p("The likely loss of her job if Mr. Singh learns she told Vimla is the strongest reason holding her back."))],
 [("2", "Blames Vimla; not a reason to hide the truth."), ("3", "Vimla would learn she has been cleared, which matters."), ("4", "Her health is not linked to telling Vimla."),
  ("5", "A reason to tell her, not to keep quiet.")])
dm(30, "E", "Ethics", "Medium", "Vimla is losing jobs because employers think she stole.",
 [("Best option", p("Telling Vimla’s employers that the ring was found clears her name exactly where it is hurting her."))],
 [("1", "Confronting Mr. Singh doesn’t reach the employers."), ("2", "A compensation fight may not restore her jobs."), ("3", "Spreads gossip, not proof to employers."),
  ("4", "Costs Sharda her income and may not clear Vimla.")])
dm(31, "A", "Policy", "Medium", "Which policy removes the room for suspicion?",
 [("Best option", p("A daily search at the gate means nothing can leave unnoticed, so employers have little reason to suspect their workers later."))],
 [("2", "Compensates after the suspicion, doesn’t prevent it."), ("3", "Contact details don’t affect suspicion."), ("4", "Acts only once suspicion arises."),
  ("5", "Also acts after the event.")], concept=PRIN["policy"])

X.group("32-34", "A bonus and a friendship", concept=PRIN["people"])
dm(32, "A", "People_Management", "Medium", "Her hurt comes from Shalini’s remark; what makes it less personal?",
 [("Best option", p("If Shalini, though good at heart, often makes careless remarks, Nalini need not read it as a real judgement and can keep the bonus."))],
 [("2", "Shows Shalini is confrontational, not why to keep the bonus."), ("3", "Not a reason linked to the remark."), ("4", "Supports Shalini’s claim."),
  ("5", "Not about Nalini’s bonus.")])
dm(33, "E", "People_Management", "Medium", "She needs her teammates; address it with them.",
 [("Best option", p("Talking to her teammates about the change is direct and can clear up the misunderstanding."))],
 [("1", "Waiting risks a lasting rift."), ("2", "Her guess about Shalini is unproven."), ("3", "Avoids the issue."), ("4", "Dishonest and risky.")])
dm(34, "B", "People_Management", "Medium", "Shalini’s experience matters; her demand is the problem.",
 [("Situation", p("The only successful project with this client had Shalini on it, so her presence helps.")),
  ("Best option", p("Asking her to reconsider, as the project matters to both, keeps the door open without giving away the lead."))],
 [("1", "Loses her experience and escalates."), ("3", "Gives up the role Nalini was given."), ("4", "Escalates a negotiation into a complaint."), ("5", "Forced members rarely work well.")])

X.group("35-37", "Raman’s exit", concept=PRIN["people"])
dm(35, "D", "Career_Decisions", "Medium", "Can the project succeed without him for half its run?",
 [("Best option", p("His last two projects were finished by his team while he was away: proof that a project he starts can be completed without him."))],
 [("1", "Speed won’t fit six months into three."), ("2", "More people don’t solve his absence."), ("3", "A reason not to lead it."),
  ("5", "He can’t lead at weekends alongside a full-time MBA.")])
dm(36, "C", "Career_Decisions", "Easy", "Verification is an HR process.",
 [("Best option", p("HR handles employment verification routinely, without needing Suraj’s goodwill."))],
 [("1", "An apology may not get the letter."), ("2", "Asks the person who is angry with him to sign off."), ("4", "Unofficial and puts a friend in the middle."),
  ("5", "Social media is no route for official records.")])
dm(37, "B", "Career_Decisions", "Medium", "Who saw his extra work?",
 [("Best option", p("Testimonials from ex-teammates are credible, first-hand evidence."))],
 [("1", "Self-made records carry no weight."), ("3", "Public appeals damage relations further."), ("4", "Pressure, not evidence."), ("5", "A newcomer can’t vouch for past work.")])

X.group("38-40", "Prabhu’s taxi fares", concept=PRIN["strategy"])
dm(38, "B", "Strategy", "Medium", "Customers pay more for what they value.",
 [("Best option", p("His punctuality and reliability are why customers choose him; they justify a higher fare."))],
 [("1", "Applies to every rival too."), ("3", "His troubles are not the customer’s reason to pay."), ("4", "An extra service, not why people book taxis."),
  ("5", "Not a reason for private customers.")])
dm(39, "C", "Strategy", "Medium", "Revenue is still promising; only some family trips are leaving.",
 [("Best option", p("Keeping the current fares is best: his reliability still wins solo women and the plant, and rivals are tardy, so families may return."))],
 [("1", "Gives up the gains for a small dip."), ("2", "Halves revenue on many trips."), ("4", "Punishes his most loyal customers."), ("5", "Risks his biggest client.")])
dm(40, "B", "Strategy", "Medium", "Let others vouch for his service.",
 [("Best option", p("Colleagues at the plant have used Prabhu for years; their view will show Saroj what he is paying for."))],
 [("1", "Sounds defensive without proof."), ("3", "One customer’s word is weaker."), ("4", "Starts a price war he can’t win."), ("5", "Unproven attack on a rival.")])

X.group("41-43", "Vineeta’s new SUV", concept=PRIN["ethics"])
dm(41, "B", "Career_Decisions", "Medium", "Which fact speaks to the brand choice?",
 [("Best option", p("Advice from her SUV-enthusiast brother to avoid the brand is direct, informed input on whether to buy it."))],
 [("1", "About her ignorance, not the decision."), ("3", "About colour and wait time only."), ("4", "Applies to any SUV."), ("5", "A future dealer gives no current information.")])
dm(42, "D", "Ethics", "Medium", "What makes asking her unnecessary or costly?",
 [("C", p("She can bring many customers; annoying her risks that.")),
  ("E", p("He may get the amount written off anyway."))],
 [("1", "B blames the system but doesn’t stop him."), ("2", "Her brother’s knowledge doesn’t stop him."), ("3", "D doesn’t stop him."), ("5", "B is weak.")])
dm(43, "B", "Ethics", "Medium", "Was the warranty really a cost she owes?",
 [("Best option", p("If dealers often give free extended warranties on such costly SUVs, she can treat it as a normal perk."))],
 [("1", "Paying more elsewhere isn’t a reason."), ("3", "Time passing doesn’t change who benefits."), ("4", "She did benefit."), ("5", "Assumes his intent.")])

X.group("44-46", "A business school’s choices", concept=PRIN["strategy"])
dm(44, "C", "Strategy", "Medium", "Who needs whom?",
 [("Best option", p("If the alumni depend on ABC’s success for their own employability, their threat to withdraw is empty."))],
 [("1", "Shows their power, worrying the director more."), ("2", "Strengthens their hand."), ("4", "Others’ practice doesn’t remove the threat."), ("5", "Past refusals don’t remove it.")])
dm(45, "C", "Strategy", "Medium", "Rankings matter only if recruiters need persuading.",
 [("Best option", p("Alumni recruiters already see ABC as a source of talent that stays; rankings add little."))],
 [("1", "About research, not recruiting."), ("2", "Not about rankings."), ("4", "One year’s quick placement is thin evidence."), ("5", "Past failure is no reason not to apply.")])
dm(46, "D", "Policy", "Medium", "Students care about placements.",
 [("Best option", p("Linking placement eligibility to 85% attendance will make students attend."))],
 [("1", "Thank-you notes won’t move these students."), ("2", "Fines may be paid and ignored."), ("3", "Rewards faculty, not students."), ("5", "Rewards those already engaged.")])

X.group("47-49", "Blowout valves", concept=PRIN["strategy"])
dm(47, "A", "Operations", "Hard", "What makes replacing every Level 3 valve worth the premium?",
 [("A, B and D", p("Valves are prone to failure (A); one failure often makes neighbours leak (B); and only GoValve can do this difficult job well (D). Replacing all at once is then sensible."))],
 [("2", "E concerns pressure, not valve failure."), ("3", "A discount (C) doesn’t justify the clause."), ("4", "C is weak."), ("5", "C and E are weak.")])
dm(48, "E", "Ethics", "Medium", "A public reason must address the NGO’s concern: leakage.",
 [("Best option", p("GoValve already meets the strictest global leakage standards, which answers the NGO’s environmental worry directly."))],
 [("1", "Cost sounds like putting money first."), ("2", "Loyalty is no answer to an environmental appeal."), ("3", "Suggests DeepSea lags behind."), ("4", "A supply worry, not the concern raised.")])
dm(49, "C", "Operations", "Hard", "Halving valves weakens blowout control. Where would that hurt most?",
 [("Best option", p("Level 3 blowouts cause the longest and costliest repairs; fewer valves there means less ability to contain them where it matters most."))],
 [("1", "Supports flexibility."), ("2", "Supports cutting valves at Level 1."), ("4", "A point about the new valves, but doesn’t show the cost of fewer valves."), ("5", "Argues for fewer valves.")])
