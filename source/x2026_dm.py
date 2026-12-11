# -*- coding: utf-8 -*-
# XAT 2026: Decision Making (Q29–49).
from fmt import steps, final, p
from x2026 import X

def dm(qno, ans, topic, diff, hint, reason, rows, **kw):
    X.q(qno, ans, [topic], diff, hint, steps(*reason) + final(f"Option {'ABCDE'.index(ans) + 1}"), rows, **kw)

PRIN = {
 "people": p("Prefer actions that address the real issue directly, at the lowest level that can fix it, and that keep working relationships intact. Escalate or go public only when direct routes have failed."),
 "ethics": p("Weigh fairness and consistency of rules against the merits of the case. Arguments that hold for everyone (precedent, equal treatment) beat personal ties."),
 "strategy": p("Pick the option that meets the stated goal at the lowest cost and risk, using only facts given in the case."),
}

X.group("29-31", "Gen Z trainees at a family firm", concept=PRIN["people"])
dm(29, "C", "People_Management", "Medium", "She wants to take a stand, not start a campaign.",
 [("What she needs", p("A firm but proportionate response to one senior’s remark, without colleagues who share her view.")),
  ("Best option", p("Meeting Uday herself and pointing out that Gen Z trainees were hired precisely for their fresh views addresses the behaviour directly and makes her case."))],
 [("1", "Her peers saw nothing wrong; a petition will not fly."), ("2", "A formal complaint is premature for a first incident."), ("4", "Accepts the treatment she wants to oppose."), ("5", "Others did not share her concern.")])
dm(30, "B", "People_Management", "Medium", "The problem is company-wide and seniors are not listening.",
 [("Diagnosis", p("Ideas are dismissed across MultiKrack, and seniors ignore trainees. Only someone above the seniors can change that.")),
  ("Best option", p("Taking it to top management, who brought Gen Z in to drive change, and showing how morale suffers."))],
 [("1", "Waiting changes nothing."), ("3", "Seniors are not interested in listening."), ("4", "Copes with it instead of fixing it."), ("5", "Confrontation may backfire.")])
dm(31, "D", "People_Management", "Medium", "The seniors’ trouble is appreciating generational differences.",
 [("Root cause", p("The case says seniors find it hard to appreciate intergenerational differences.")),
  ("Best option", p("Diversity, equity and inclusion training targets exactly that, and the exodus gives the push to make it stick."))],
 [("1", "Avoids the problem."), ("2", "Ratings alone don’t change attitudes."), ("3", "Sidelines the current seniors."), ("5", "Threats change compliance, not attitudes.")])

X.group("32-34", "A request to move to the crypto team", concept=PRIN["people"])
dm(32, "C", "People_Management", "Medium", "What would make going over Mukesh’s head seem workable?",
 [("Risk", p("Bypassing his boss could hurt his rating; Neha and Mukesh usually agree.")),
  ("Best option", p("A colleague who changed vertical by going to the higher-ups shows it is accepted at Payeasy."))],
 [("1", "An alumni link is weak."), ("2", "Gives no reason Neha would agree."), ("4", "His feelings, not a reason it will work."), ("5", "Crypto’s needs don’t make the approach safe.")])
dm(33, "C", "People_Management", "Medium", "Much of his fear is his own reading of events.",
 [("Facts", p("Mukesh rated him the year’s best performer; the slights may be misreadings.")),
  ("Best option", p("An open conversation clears the misunderstanding at its source."))],
 [("1", "Leaves doubts unresolved."), ("2", "Performance is not the issue."), ("4", "Going to Neha again repeats the original problem."), ("5", "Apologising assumes guilt he may not have.")])
dm(34, "A", "Hiring", "Medium", "Is ‘questions superiors too often’ a problem in Amit’s firm?",
 [("Mukesh’s concern", p("Abhishek challenges superiors.")),
  ("Best option", p("If Amit’s organisation welcomes critical views, that trait is not a drawback there, so Amit can hire him."))],
 [("2", "One past misjudgement doesn’t settle this one."), ("3", "About salaries, not Abhishek."), ("4", "Possessiveness is a guess about motive."), ("5", "Behaviour as a candidate says little about managing a team.")])

X.group("35-37", "An applicant short of experience", concept=PRIN["ethics"])
dm(35, "E", "Hiring", "Medium", "What makes an exception worth it to the firm?",
 [("Best option", p("If good talent for the role is scarce, losing the best candidate over a rule is costly."))],
 [("1", "Weak: the rule still applies this year."), ("2", "An internship doesn’t make up the gap."), ("3", "A rival offer is her concern, not the firm’s."), ("4", "His own past is not a reason.")])
dm(36, "E", "Hiring", "Medium", "Fairness to others who were turned away.",
 [("Best option", p("Other candidates were rejected under the same rule; making an exception would be unfair to them."))],
 [("1", "Declining an old offer is no reason now."), ("2", "Past overrulings don’t justify this one."), ("3", "Not relevant to eligibility."), ("4", "Irrelevant.")])
dm(37, "D", "Hiring", "Medium", "Choose merit-based reasons.",
 [("Best set", p("A (gold medal), B (short only by months) and D (a college known for leaders) argue on merit.")),
  ("Weak items", p("C is vague, E is nepotism, F argues against the firm’s own standard."))],
 [("1", "E is irrelevant."), ("2", "F questions the policy itself."), ("3", "E is irrelevant."), ("5", "E and F weaken the case.")])

X.group("38-40", "An author and his publisher", concept=PRIN["people"])
dm(38, "B", "Career_Decisions", "Medium", "His worry is whether he can measure up.",
 [("Best option", p("Patel’s record of mentoring writers to success means Screwvala will have help to match the others."))],
 [("1", "Money is not his concern."), ("3", "Liking challenges doesn’t answer the worry."), ("4", "Travel is a perk, not reassurance."), ("5", "Not about whether he can do it.")])
dm(39, "C", "Career_Decisions", "Medium", "He is weighing friction with Patel against a better offer.",
 [("Best option", p("Gratitude for Patel’s guidance is a strong reason to stay loyal through the delay."))],
 [("1", "Sunk cost is a poor reason."), ("2", "A warning doesn’t create an obligation."), ("4", "Fame of the rival is not decisive."), ("5", "The topics differ.")])
dm(40, "C", "Career_Decisions", "Hard", "Why would he ignore a signed contract?",
 [("Best option", p("His character: he will not quietly accept being taken unfair advantage of. It explains defying the clause he signed in trust."))],
 [("1", "Not a reason to break a contract."), ("2", "Patel’s other disputes don’t concern him."), ("4", "Lost interest doesn’t justify breaching."), ("5", "Suggests negotiating, not ignoring the contract.")])

X.group("41-43", "Anonymous posts about committees", concept=PRIN["ethics"])
dm(41, "A", "Ethics", "Medium", "What could backfire on her personally?",
 [("Best option", p("Every interview is unique, so the transcript would reveal who she is."))],
 [("2", "Futility, not a personal risk."), ("3", "Irrelevant."), ("4", "That is her aim."), ("5", "She is not worried about their morale.")])
dm(42, "E", "Ethics", "Medium", "Who could hurt her reputation?",
 [("Best option", p("Only Anjali knows her earlier intent. Talking to Anjali directly removes the risk."))],
 [("1", "Platforms don’t reveal posters."), ("2", "May look suspicious."), ("3", "Wishful thinking."), ("4", "Reveals the recording she hid.")])
dm(43, "C", "Ethics", "Medium", "Keep the benefit, remove the public damage.",
 [("Best option", p("An anonymous in-house forum keeps students’ voice and accountability while keeping the debate inside BKSM."))],
 [("1", "Disproportionately harsh."), ("2", "Not anonymous."), ("4", "Unsustainable."), ("5", "Harsh and easy to bypass.")])

X.group("44-46", "A fresher in case competitions", concept=PRIN["strategy"])
dm(44, "C", "Career_Decisions", "Medium", "Presentations win these competitions.",
 [("Best option", p("A good debater who argues logically on the spot helps the group win, since the companies judge mostly the presentation."))],
 [("1", "Second-hand exposure."), ("2", "Connections, not value."), ("4", "Useful but not what wins."), ("5", "Too short to count.")])
dm(45, "C", "Career_Decisions", "Medium", "Her fear is a lack of varied ideas.",
 [("Best option", p("Professors valuing their inputs shows the three bring good, independent ideas."))],
 [("1", "Friendship is not the issue."), ("2", "Grades don’t show varied thinking."), ("4", "A lack of choice, not a persuasion."), ("5", "General, not about this group.")])
dm(46, "E", "Career_Decisions", "Medium", "Recall why she wanted to join.",
 [("Best option", p("She joined to learn how organisations work; the meetings are teaching her that."))],
 [("1", "Others’ habits, not her gain."), ("2", "Free-riding is not her aim."), ("3", "A minor task."), ("4", "Success without her learning.")])

X.group("47-49", "Running a coaching centre", concept=PRIN["strategy"])
dm(47, "D", "People_Management", "Medium", "She was hired to bring in modern HR practice.",
 [("Best option", p("Refusing to deal with pay at all goes against her mandate, so it is definitely not an option."))],
 [("1", "Reasonable process."), ("2", "Reasonable first step."), ("3", "A fair suggestion."), ("5", "A possible benchmark.")])
dm(48, "A", "Operations", "Medium", "Lowest cost, deliverables kept.",
 [("Best option", p("Make-up classes at the weekend cost nothing extra and cover the missed classes."))],
 [("2", "Shifts a cost to instructors and risks quality."), ("3", "Costly."), ("4", "Discourages needed leave."), ("5", "Compromises teaching.")])
dm(49, "D", "Operations", "Medium", "Which facts show extra staff aren’t worth it?",
 [("Best set", p("a) leave is only about two days a month, b) no one can copy an instructor’s style, e) extra staff must be paid all month."))],
 [("1", "c doesn’t bear on hiring."), ("2", "c is irrelevant."), ("3", "d is about part-timers."), ("5", "c is irrelevant.")])
