# -*- coding: utf-8 -*-
# Cope Launcher XAT Mock 1: Analytical Reasoning & Decision Making (Q35–58).
from fmt import steps, final, table, p
from xcl1 import X
from xatlib import nlst

def fin(a, v=""): return final(f"Option {'ABCDE'.index(a) + 1}" + (f": {v}" if v else ""))
SLIP = lambda *o: [(x, "Does not fit the conditions.") for x in o]
AR = p("List every case the conditions allow before answering; a ‘must’ question needs all cases, a ‘could’ question needs one.")
PEOPLE = p("Prefer actions that fix the cause, are proportionate, and keep people on board; drop extreme, punitive or evasive options.")

N = ["Arjun", "Boman", "Crystal", "Dhiraj", "Ekansh", "Fiza"]
M = [[0, 3, 7, 1, 8, 5], [3, 0, 4, 5, 2, 7], [7, 4, 0, 4, 7, 2], [1, 5, 4, 0, 6, 3], [8, 2, 7, 6, 0, 4], [5, 7, 2, 3, 4, 0]]
U = [3, 2, 3, 4, 4, 1]
DIST = table([""] + [n[0] for n in N], [[N[i][0]] + [str(v) for v in M[i]] for i in range(6)] + [["Unit"] + [str(v) for v in U]])
X.group("35-37", "Pizza deliveries in 45 minutes",
 context=X.G["35-37"]["text"].split("Arjun Boman Crystal")[0].replace("E.g. distance", "For example, the distance")
         + "\n\n" + DIST + "\n\nDistances in km. A = Arjun, B = Boman, C = Crystal, D = Dhiraj, E = Ekansh, F = Fiza; the last row is the Delivery Unit.",
 directions="Answer questions 35 to 37 based on the following information.",
 setsol=steps(("Clock", p("The boy leaves at minute 20. Each km takes 2 minutes and each delivery 2 minutes, so a customer is late if served after minute 45, i.e. more than 25 minutes after leaving.")),
              ("Shortest tour", p("Unit → Fi → Cr → Dh → Ar → Bo → Ek is 1 + 2 + 4 + 1 + 3 + 2 = 13 km, the minimum."))),
 concept=AR)
X.q(35, "C", ["LR::Routes_and_Networks"], "Hard", "Follow the 13 km route and time each stop.",
 steps(("Times", p("Fiza 24, Crystal 30, Dhiraj 40, Arjun 44, Boman 52, Ekansh 58 minutes after ordering.")),
       ("Free", p("Boman and Ekansh are served after 45 minutes; every 13 km route leaves two late."))) + fin("C", "2"), SLIP("1", "2", "4", "5"))
X.q(36, "B", ["LR::Routes_and_Networks"], "Hard", "Fix Dhiraj → Ekansh and ban the Arjun–Dhiraj road; include the return.",
 steps(("Best", p("Unit → Fi → Cr → Dh → Ek → Bo → Ar → Unit = 1 + 2 + 4 + 6 + 2 + 3 + 3 = 21 km, the shortest tour that keeps Dhiraj → Ekansh and avoids Arjun–Dhiraj.")),
       ("Time", p("42 minutes riding + 12 minutes delivering = 54 minutes."))) + fin("B", "54 minutes"), SLIP("1", "3", "4", "5"))
X.q(37, "A", ["LR::Routes_and_Networks"], "Medium", "Arjun first, Ekansh last, then back.",
 steps(("Best", p("Unit → Ar → Dh → Fi → Cr → Bo → Ek → Unit = 3 + 1 + 3 + 2 + 4 + 2 + 4 = 19 km.")), ("Time", p("38 + 12 = 50 minutes."))) + fin("A", "50 minutes"),
 SLIP("2", "3", "4", "5"))

X.group("38-39", "Four couples at a party", directions="Answer questions 38 and 39 based on the following information.",
 setsol=steps(("Genders", p("Akshay, Bindu, Chandar are men; Divya, Ekta, Fatima women; of Giri and Harsil, one is a man and the other a woman.")),
              ("Order", p("Couples arrive in four slots. Bindu is before Ekta and Fatima, so Bindu’s couple is first or second; Chandar is after Akshay and Fatima."))),
 concept=AR)
X.q(38, "D", ["LR::Arrangements"], "Hard", "With Harsil–Giri a couple, the other three couples pair A, B, C with D, E, F.",
 steps(("Case", p("Harsil–Giri arrive first (Divya comes after Giri), Bindu–Divya second, Akshay–Fatima third and Chandar–Ekta last.")),
       ("Check", p("(i) is true; (ii) Divya after Fatima, (iii) Ekta not in the last couple and (iv) Harsil after Bindu are all false."))) + fin("D", "3"), SLIP("1", "2", "3", "5"),
 q=nlst(X.text(38)).replace(" (i)", "\n\n(i)").replace("\n\n(ii)", "\n\n(ii)"))
X.q(39, "A", ["LR::Arrangements"], "Hard", "Akshay before Bindu, and Bindu before Ekta and Fatima.",
 steps(("Order", p("Akshay must come before Bindu, Bindu before Ekta and Fatima, Chandar after Fatima, and Divya after Giri. Only one arrangement works: Akshay–Giri, then Bindu–Divya, then Harsil–Fatima, then Chandar–Ekta.")),
       ("Answer", p("Akshay is married to Giri, so Akshay and Harsil cannot be a couple; the other three pairs actually are couples."))) + fin("A"), SLIP("2", "3", "4", "5"))

X.group("40-42", "Five airlines, six routes", directions="Answer questions 40 to 42 based on the following information.",
 setsol=steps(("Air-2", p("Every city on exactly two routes without Mumbhai–Kohlkata: the cycle M–P–K–D–M.")),
              ("Counts", p("Air-1 has the most routes but not all six: 5, missing one Mumbhai route. Air-2 has 4, Air-3 has 3 (a triangle M–P–D or P–D–K). Air-4 and Air-5 share a count different from 3, 4, 5 and must touch all four cities: 2 each.")),
              ("Air-4, Air-5", p("Air-4 = Mumbhai–Dehli + Punhe–Kohlkata; Air-5 = Dehli–Kohlkata + Mumbhai–Punhe."))),
 concept=AR)
X.q(40, "B", ["LR::Arrangements"], "Easy", "Air-2 flies the cycle M–P–K–D–M.", steps(("Missing", p("Punhe–Dehli (and Mumbhai–Kohlkata)."))) + fin("B", "Punhe–Dehli"),
 SLIP("1", "3", "4", "5"))
X.q(41, "D", ["LR::Arrangements"], "Hard", "Dehli–Kohlkata has exactly three airlines.",
 steps(("Case", p("Of the four possible cases, D–K has three airlines in two; in one of them M–D has four (the most), so the other holds: Air-1 flies every route except M–D and Air-3 flies M–P–D.")),
       ("Counts", p("M–D 3, D–K 3, P–K 3, P–D 2: Punhe–Dehli differs."))) + fin("D", "Punhe–Dehli"), SLIP("1", "2", "3", "5"))
X.q(42, "E", ["LR::Arrangements"], "Hard", "M–D equal to P–D fixes the case.",
 steps(("Case", p("M–D = P–D happens only when Air-1 skips M–D and Air-3 flies P–D–K: counts M–P 3, M–D 2, M–K 1, P–D 2, P–K 4, D–K 4.")), ("More than three", p("Punhe–Kohlkata and Dehli–Kohlkata."))) + fin("E"),
 SLIP("1", "2", "3", "4"))

SC = table(["Candidate", "Total"], [["Apurv", "15"], ["Ekansh", "19"], ["Biloza", "11"], ["Rajat", "15"], ["Neeru", "11"], ["Preeti", "19"], ["Sharad", "15"], ["Hasan", "11"]])
X.group("43-45", "Nine questions, three rounds",
 context=X.G["43-45"]["text"].replace("Candidate Apurv Ekansh Biloza Rajat Neeru Preeti Sharad Hasan Total Score 15 19 11 15 11 19 15 11 ", SC + "\n\n"),
 directions="Answer questions 43 to 45 based on the following information.",
 setsol=steps(("Round scores", p("With k of 3 right a round scores 4k − 3: −3, 1, 5 or 9.")),
              ("Break-ups", p("19 = 9+9+1 or 9+5+5; 15 = 9+9−3, 9+5+1 or 5+5+5; 11 = 9+1+1, 5+5+1 or 9+5−3. Distinct break-ups mean each total’s candidates use all of its break-ups.")),
              ("Fixing", p("(ii) Apurv shares no score with Preeti: Apurv 5, 5, 5 and Preeti 9, 9, 1, so Ekansh 9, 5, 5. (v) Rajat 9, 5, 1, so Sharad 9, 9, −3. "
                           "(iv) Biloza plus a 19-scorer is 10 every round: Biloza 9, 1, 1 (with Preeti) or 5, 5, 1 (with Ekansh). (iii) Only two 5s can match Apurv’s 5, 5, 5 in two rounds for certain: Neeru 5, 5, 1, so Biloza 9, 1, 1 and Hasan 9, 5, −3.")),
              ("Result", table(["Candidate", "Rounds"], [["Apurv", "5, 5, 5"], ["Ekansh", "9, 5, 5"], ["Biloza", "9, 1, 1"], ["Rajat", "9, 5, 1"], ["Neeru", "5, 5, 1"], ["Preeti", "9, 9, 1"], ["Sharad", "9, 9, −3"], ["Hasan", "9, 5, −3"]]))),
 concept=AR)
X.q(43, "D", ["LR::Arrangements"], "Hard", "Negative round = −3.", steps(("Rejected", p("Sharad (9, 9, −3) and Hasan (9, 5, −3)."))) + fin("D"), SLIP("1", "2", "3", "5"))
X.q(44, "A", ["LR::Arrangements"], "Medium", "Selected only with a 9 somewhere.", steps(("No 9", p("Apurv (5, 5, 5) and Neeru (5, 5, 1)."))) + fin("A"), SLIP("2", "3", "4", "5"))
X.q(45, "E", ["LR::Arrangements"], "Easy", "Two 9s.", steps(("Who", p("Preeti (9, 9, 1) and Sharad (9, 9, −3)."))) + fin("E"), SLIP("1", "2", "3", "4"))

X.group("46-48", "Home and away", directions="Answer questions 46 to 48 based on the following information.",
 setsol=steps(("Pairs", p("Each of the 10 pairs plays both matches at one home or splits them. India–Kenya and India–Australia split; Pakistan hosts both against Kenya; Kenya never hosts both.")),
              ("Doubles", p("India and England each host both matches against exactly two countries; nobody else hosts two such pairs."))),
 concept=AR)
X.q(46, "D", ["LR::Arrangements"], "Hard", "Five split pairs, three matches in Kenya.",
 steps(("Case", p("Five split pairs and three Kenyan matches leave one arrangement: Kenya splits with India, Australia and England; Pakistan–Australia and India–Australia split; India hosts both against Pakistan and England; England hosts both against Pakistan and Australia; Pakistan hosts both against Kenya.")),
       ("Pakistan", p("2 against Kenya + 1 against Australia = 3."))) + fin("D", "3"),
 SLIP("1", "2", "3", "5"))
X.q(47, "E", ["LR::Arrangements"], "Hard", "Hosting counts are 2, 3, 4, 5, 6 with England on 4.",
 steps(("Case", p("Counts 2, 3, 4, 5, 6 with England on 4 leave one arrangement: India 6, Australia 5, England 4, Pakistan 3, Kenya 2.")),
       ("Splits", p("India–Australia, India–Kenya, Pakistan–Australia and Australia–Kenya: 4 pairs."))) + fin("E", "4"), SLIP("1", "2", "3", "4"))
X.q(48, "B", ["LR::Arrangements"], "Hard", "Same case.", steps(("Australia", p("One each against India, Pakistan and Kenya, and both against England: 5."))) + fin("B", "5"), SLIP("1", "3", "4", "5"))

X.group("49-52", "A turnaround specialist under fire", directions="Read the case and answer questions 49 to 52.", concept=PEOPLE)
X.q(49, "C", ["DM::People_Management"], "Medium", "Unrest across all sites calls for a lasting settlement.",
 steps(("Best", p("Negotiate and sign a long-term bipartite agreement: it addresses the union’s grievance and gives stability."))) + fin("C"),
 [("1", "Ignoring escalates a strike."), ("2", "Reverses needed restructuring."), ("4", "Conditional and narrow."), ("5", "One-way persuasion.")])
X.q(50, "A", ["DM::Strategy"], "Medium", "Judge him on his record, not one bad year.",
 steps(("Verdict", p("Four years of rising profits after a record loss: replacing him for a dip is wrong."))) + fin("A"),
 [("2", "No evidence."), ("3", "No evidence."), ("4", "‘No one can replace him’ is extreme."), ("5", "Overstated.")])
X.q(51, "C", ["DM::People_Management"], "Medium", "Perennial problems point to policy.",
 steps(("Causes", p("Either a weak HR and labour policy, or a strong policy badly enforced (1 and 2). 3 isn’t supported; 4 is recent, not perennial."))) + fin("C"),
 [("1", "Misses 2."), ("2", "Misses 1."), ("4", "3 is not supported."), ("5", "4 is not perennial.")], q=nlst(X.text(51)))
X.q(52, "A", ["DM::People_Management"], "Medium", "The decisions were sound; the delivery was abrupt.",
 steps(("Better", p("Communicate, soften the approach and allow more time."))) + fin("A"),
 [("2", "Board restructuring isn’t a participatory decision."), ("3", "A mediator distances management."), ("4", "Outsourcing communication."), ("5", "A slow overhaul doesn’t fix delivery.")])

X.group("53-54", "Harassment complaints at an oil company", directions="Read the case and answer questions 53 and 54.", concept=PEOPLE)
X.q(53, "B", ["DM::People_Management"], "Medium", "Fix the three diagnosed causes now.",
 steps(("Immediate", p("Better hiring and promotion screening, training for supervisors, and warnings to offenders."))) + fin("B"),
 [("1", "Only one part."), ("3", "Slower and generic."), ("4", "Causes are already known."), ("5", "Doesn’t fix screening or training.")])
X.q(54, "D", ["DM::People_Management"], "Easy", "12-hour shifts leave no time for classroom training.",
 steps(("Best", p("Self-paced online or video modules with HR follow-up."))) + fin("D"),
 [("1", "Weekends after long shifts."), ("2", "Extra hours after 12-hour shifts."), ("3", "Disruptive."), ("5", "Costly and disruptive.")])

X.group("55-56", "Rumours before a restructuring", directions="Read the case and answer questions 55 and 56.", concept=PEOPLE)
X.q(55, "D", ["DM::Change_Management"], "Medium", "Diagnose, decide, plan, share, prepare.",
 steps(("Sequence", p("4 identify gaps → 2 management sets pace → 3 draw up the road map → 5 schedule development → 1 share the road map."))) + fin("D", "42351"),
 [("1", "Gaps must come first."), ("2", "Gaps first."), ("3", "Development before sharing."), ("5", "Pace before plan.")], q=nlst(X.text(55)))
X.q(56, "E", ["DM::Change_Management"], "Easy", "Rumours fill a vacuum left by management.",
 steps(("Best", p("Employees must hear from management before outside sources."))) + fin("E"),
 [("1", "Headcount isn’t the point."), ("2", "Feeds the downsizing fear."), ("3", "Not the issue."), ("4", "The opposite.")])
X.q(57, "C", ["DM::People_Management"], "Medium", "Friction over procedures, roles and goals.",
 steps(("Problems", p("Unclear procedures (1), conflicting responsibilities (4) and conflicting goals (5) drive the R&D–Finance clash; people and schedules aren’t mentioned."))) + fin("C"),
 [("1", "2 and 3 aren’t at issue."), ("2", "2 and 3."), ("4", "Same as 2."), ("5", "3 isn’t at issue.")], q=nlst(X.text(57)).replace("Read the following caselet and choose the best alternative (Question 57):", "").strip())
X.q(58, "B", ["DM::Ethics"], "Medium", "A serious breach by a grieving leader.",
 steps(("Best", p("Immediate leave of absence: protects the organisation, gives him space, and leaves a fair decision for later."))) + fin("B"),
 [("1", "Punitive without hearing him."), ("3", "Wishful."), ("4", "Builds a case behind his back."), ("5", "Condones the breach.")],
 q=X.text(58).replace("Read the following caselet and choose the best alternative (Question 58):", "").strip())
