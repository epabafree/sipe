# -*- coding: utf-8 -*-
# XAT 2023: Decision Making (Q27–48).
from fmt import steps, final, table, p
from xatlib import nlst
from x2023 import X
import x2023_figs as F

def dm(qno, ans, topic, diff, hint, reason, rows, **kw):
    X.q(qno, ans, [topic], diff, hint, steps(*reason) + final(f"Option {'ABCDE'.index(ans) + 1}"), rows, **kw)

PRIN = {
 "people": p("Prefer actions that address the real issue at its source, treat everyone fairly, and keep relationships workable."),
 "strategy": p("Use only facts given in the case. Pick the option that meets the stated goal at the lowest cost and risk."),
 "ethics": p("Protect the vulnerable party, keep processes fair to all sides, and match the remedy to the evidence."),
}

X.group("27-29", "Hiring young faculty", concept=PRIN["strategy"])
dm(27, "E", "Hiring", "Medium", "BBS needs both good teaching and new content.",
 [("Best option", p("Type A teach well; making them develop complementary courses also solves the content problem."))],
 [("1", "B are only average teachers."), ("2", "Retirements make hiring necessary."), ("3", "C are weak teachers."), ("4", "Doesn’t update content.")])
dm(28, "A", "People_Management", "Medium", "Conflict comes from competing to teach the same courses.",
 [("Best option", p("B-type faculty teaching new complementary courses don’t compete with existing faculty for the same students’ feedback."))],
 [("2", "Teaching all courses invites overlap."), ("3", "New faculty compete on the same courses."), ("4", "Direct competition."), ("5", "Overlap again.")])
dm(29, "E", "Hiring", "Medium", "Efficient = good teachers who also add new courses.",
 [("Best option", p("A-type candidates able to build complementary courses use one hire for both needs."))],
 [("1", "Duplication."), ("2", "Average teaching."), ("3", "Ignores retirements."), ("4", "Under-uses the hire.")])

X.group("30-32", "A free food centre", context=X.G["30-32"]["text"].replace("cause.\n\nAs the centre", "cause.\n\nAs the centre"), concept=PRIN["strategy"])
dm(30, "A", "Operations", "Easy", "Running costs come from donations.",
 [("Best option", p("Everything depends on donated money and food, so funding is the key challenge."))],
 [("2", "Part of the cost problem."), ("3", "Diners are increasing."), ("4", "Not raised."), ("5", "Not a challenge.")])
dm(31, "B", "Ethics", "Medium", "The motto: ‘no human should be hungry’.",
 [("Inconsistent", p("3, 4 and 5 all reduce what hungry people eat, against the motto that everyone should eat their fill.")),
  ("Consistent", p("1 plans quantities; 2 passes on extra food to the hungry."))],
 [("1", "2 is consistent."), ("3", "1 is consistent."), ("4", "2 is consistent."), ("5", "1 and 2 are consistent.")], q=nlst(X.text(31)))
dm(32, "A", "Operations", "Medium", "Local recipes are held by local cooks.",
 [("Best option", p("A weekly local-dish competition, judged and recorded by local volunteers, gathers many recipes cheaply and involves the community."))],
 [("2", "One cook, one recipe a week."), ("3", "Commercial partners have other aims."), ("4", "One chef’s recipes only."), ("5", "Burdens those who can’t pay.")])

PERT = table(["Activity", "Best", "Worst", "Likely"], [
    ["A", "1", "1", "1"], ["B", "2", "3", "3"], ["C", "10", "13", "12"], ["D", "5", "5", "5"], ["E", "3", "6", "4"],
    ["F", "1", "1", "1"], ["G", "5", "10", "7"], ["H", "9", "13", "10"], ["I", "5", "5", "5"]])
X.group("33-35", "How long will the dish take?",
 context=X.G["33-35"]["text"].replace("[[IMG:p015_4]]", F.NET + "\n\n" + PERT + "\n\nBest = optimistic, Worst = pessimistic, Likely = most likely time (minutes)."),
 directions="Go through the following scenario and answer the THREE questions that follow.",
 setsol=steps(("Weights", p("Expected time = (optimistic + pessimistic + 4 × most likely)/6.")),
              ("Paths", p("A → B → D → F → G → I and A → C → E → H → I; the dish is ready when the longer path finishes."))),
 concept=p("In an activity network the total time is the longest path; compute each path’s time and take the maximum."))
dm(33, "D", "Operations", "Medium", "Expected times along each path.",
 [("Top path", p("A 1 + B 2.83 + D 5 + F 1 + G 7.17 + I 5 = 22.")),
  ("Bottom path", p("A 1 + C 11.83 + E 4.17 + H 10.33 + I 5 = 32.33.")),
  ("Wait", p("≈ 32.3 minutes."))],
 [("1", "The shorter path."), ("2", "Adds every activity."), ("3", "Slip."), ("5", "Slip.")])
dm(34, "A", "Operations", "Medium", "Dissatisfaction arises only when the wait runs over; plan for the worst case.",
 [("Pessimistic", p("Top: 1 + 3 + 5 + 1 + 10 + 5 = 25. Bottom: 1 + 13 + 6 + 13 + 5 = 38.")),
  ("Quote", p("38 minutes covers every case."))],
 [("2", "Can run over."), ("3", "Longer than needed."), ("4", "Longer than needed."), ("5", "Can run over.")])
dm(35, "A", "Operations", "Easy", "Widest spread between optimistic and pessimistic.",
 [("Spreads", p("G 5; H 4; C 3; E 3; B 1."))],
 [("2", "Spread 1."), ("3", "Spread 3."), ("4", "Spread 4."), ("5", "Spread 3.")])

X.group("36-38", "Hiring visually impaired staff", concept=PRIN["ethics"])
dm(36, "A", "Hiring", "Medium", "Which arguments answer her doubts on contribution and fit?",
 [("1–5", p("Each says visually impaired employees add value: complementary skills, motivation, role models, effort, reputation.")),
  ("6", p("Extra pay would confirm her worry, not answer it."))],
 [("2", "6 supports her apprehension."), ("3", "Leaves out 5."), ("4", "Includes 6."), ("5", "Leaves out 3.")], q=nlst(X.text(36)))
dm(37, "B", "Hiring", "Medium", "Fair to all: meaningful roles and a workable office.",
 [("Choice", p("2 (roles where they contribute), 3 (accessible facilities) and 4 (guide dogs) address both concerns.")),
  ("1", p("Unconditional hiring ignores fit, which is unfair to the company and to the hires."))],
 [("1", "Misses meaningful roles."), ("3", "Includes 1."), ("4", "Includes 1."), ("5", "Includes 1, misses 4.")], q=nlst(X.text(37)))
dm(38, "D", "Ethics", "Medium", "Biased behaviour: beliefs about ability and charity over service.",
 [("1 and 2", p("He doubts their efficiency, and he was taught to give to them rather than accept their service.")),
  ("3 and 4", p("Expecting harm from refusing, or enjoying their company, would not explain refusing.") )],
 [("1", "3 and 4 don’t explain it."), ("2", "4 doesn’t."), ("3", "3 and 4 don’t."), ("5", "Leaves out 1.")], q=nlst(X.text(38)))

X.group("39-40", "Moonlighting", concept=PRIN["ethics"])
dm(39, "A", "People_Management", "Easy", "Which item isn’t a harm?",
 [("Choice", p("Shorter working hours give moonlighters more time; it’s the least negative for them."))],
 [("2", "A harm."), ("3", "A harm."), ("4", "A harm."), ("5", "A direct penalty.")], q=X.text(39).replace("consequenceon", "consequence on"))
dm(40, "B", "Ethics", "Medium", "Which opinions point to harm to the employer?",
 [("3 and 4", p("Missing organisational work and leaking information are real harms that make moonlighting unethical."))],
 [("1", "2 supports moonlighting."), ("3", "1 overreaches; 5 supports it."), ("4", "2 supports it."), ("5", "Both support it.")], q=nlst(X.text(40)))

X.group("41-42", "Leave and promotions at a tea factory", concept=PRIN["people"])
dm(41, "E", "People_Management", "Medium", "Separate the two decisions so one can’t be gamed through the other.",
 [("Choice", p("A central office deciding leave applies one standard; supervisors, who see the work, still recommend promotions."))],
 [("1", "Eight supervisors, eight standards."), ("2", "Supervisors deciding leave is inconsistent."), ("3", "The CEO office can’t judge the work."), ("4", "The problem continues.")])
dm(42, "B", "People_Management", "Medium", "Who knows the work, and who can be fooled about illness?",
 [("Choice", p("Supervisors deciding leave can be fooled differently; a distant CEO office judging promotions lacks knowledge of the work. Both choices go wrong."))],
 [("1", "A doctor judges illness well."), ("3", "Odd but not the most error-prone."), ("4", "The sensible split."), ("5", "One error source.")])

X.group("43-45", "Dhan’s tea stall", concept=PRIN["strategy"])
dm(43, "D", "Career_Decisions", "Medium", "She needs time and a partner she trusts.",
 [("Choice", p("Making her mother a partner frees Dhan’s time and adds an adult worker, while the stall replaces the irregular wage."))],
 [("1", "Small saving."), ("2", "Adds to her mother’s load."), ("3", "Small saving."), ("5", "Gives up education.")])
dm(44, "E", "Strategy", "Hard", "Scale with little capital and keep the recipe safe.",
 [("Choice", p("Giving prepared dough and instructions to women in the slum adds capacity without new space, keeps the recipe with Dhan, and makes partners who share in quality."))],
 [("1", "Costly."), ("2", "Hands over the secret recipe."), ("3", "Costly."), ("4", "Drops her base.")])
dm(45, "C", "Strategy", "Medium", "Lowest cost, widest reach.",
 [("Choice", p("Commuting slum dwellers sell on commission: no fixed cost, many sellers already travelling to the city."))],
 [("1", "Expensive and off-brand."), ("2", "Costly and untargeted."), ("4", "Salaries cost more."), ("5", "High-end outlets raise prices.")])

X.group("46-48", "Harassment complaints", concept=PRIN["ethics"])
dm(46, "C", "People_Management", "Easy", "Which step singles out no one?",
 [("Choice", p("Educating everyone about the policy treats all employees alike."))],
 [("1", "Profiling and discipline single people out."), ("2", "Profiling singles out."), ("4", "Discipline singles out."), ("5", "Includes profiling.")], q=nlst(X.text(46)))
dm(47, "C", "People_Management", "Medium", "Hear each side safely first, then together, then check evidence.",
 [("Sequence", p("Separate hearings (2) let each side speak freely; a joint hearing (1) tests the accounts; a forensic expert (5) verifies evidence."))],
 [("1", "No evidence check."), ("2", "Starts with a joint hearing."), ("4", "No joint hearing or evidence."), ("5", "Joint hearing first.")], q=nlst(X.text(47)))
dm(48, "C", "People_Management", "Medium", "Protect the witness.",
 [("Choice", p("Keeping her identity confidential guards her against retaliation by either party."))],
 [("1", "Witnesses aren’t parties."), ("2", "Assumes bad faith."), ("4", "Misplaced reason."), ("5", "Blames the complainant.")])
