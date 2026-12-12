# -*- coding: utf-8 -*-
# Cope Launcher XAT Mock 3: Analytical Reasoning & Decision Making (Q1–30).
from fmt import steps, final, table, p
from xatlib import nlst
from xcl3 import X

def fin(a, v=""): return final(f"Option {'ABCDE'.index(a) + 1}" + (f": {v}" if v else ""))
SLIP = lambda *o: [(x, "Does not fit the conditions.") for x in o]
AR = p("List every arrangement the conditions allow before answering; a ‘cannot be true’ question needs all of them, a ‘could be true’ question needs one.")
PEOPLE = p("Prefer actions that address the real cause, are proportionate and fair, and keep people on board; drop extreme, punitive or evasive options.")
D = lambda a, b: f"Answer questions {a} and {b} based on the information." if b - a == 1 else f"Answer questions {a} to {b} based on the information."
def ctx(gid, marker):
    t = X.G[gid]["text"]; i = t.find(marker)
    return t[i:].strip() if i >= 0 else t

X.group("1-5", "Nine boys, twelve chairs", context=ctx("1-5", "9 boys"), directions=D(1, 5),
 setsol=steps(("Groups", p("Three chairs go (12 is one), leaving runs of 3, 3, 3 or 4, 3, 2. With A on 1 and E or F on 3, A’s group has 3 or 4 boys.")),
              ("Cases", p("Only two removals work: chairs 4, 8, 12 (groups 1–3, 5–7, 9–11) or chairs 5, 8, 12 (groups 1–4, 6–7, 9–11). Chair 7, opposite A, holds C or D; chairs 3 and 9 hold E and F.")),
              ("Left", p("Facing the centre, a boy’s immediate left is the next higher-numbered chair."))),
 concept=AR)
X.q(1, "D", ["LR::Arrangements"], "Hard", "I on 2 puts B in A’s group.",
 steps(("Seating", p("I on 2 needs B beside him, so chairs 5, 8, 12 go: A 1, I 2, E/F 3, B 4; C and D on 6 and 7; F/E 9, G 10, H 11 (B and H not opposite).")),
       ("Check", p("H on 11 faces chair 5, which is removed, so C can never be opposite H. The other four statements hold in some seating."))) + fin("D"),
 [("1", "Possible."), ("2", "Possible."), ("3", "Possible."), ("5", "Possible.")])
X.q(2, "C", ["LR::Arrangements"], "Hard", "C with E.",
 steps(("Seating", p("C with E forces chairs 4, 8, 12 out with A 1, C 2, E 3: E is always in A’s group.")), ("Answer", p("‘E and A not in the same group’ cannot be true."))) + fin("C"),
 [("1", "Possible."), ("2", "Possible."), ("4", "Possible."), ("5", "Possible.")])
X.q(3, "D", ["LR::Arrangements"], "Hard", "C on 2 (A’s left); H and B opposite.",
 steps(("Arrangement", p("Chairs 4, 8, 12 removed: A 1, C 2, E/F 3; B 5, I 6, D 7; E/F 9, G 10, H 11.")),
       ("Statements", p("1: going right from B (5, 3, 2, 1) and left from H (1, 2, 3, 5) share three boys: true. 2: G’s opposite chair 4 is removed: true. 3: E is not with I: false. 4: chair 4 removed: true.")),
       ("Count", p("3."))) + fin("D", "3"), SLIP("1", "2", "3", "5"))
X.q(4, "E", ["LR::Arrangements"], "Easy", "Both cases remove 12 and 8.", steps(("Always", p("Chair 8."))) + fin("E", "Seat 8"), SLIP("1", "2", "3", "4"))
X.q(5, "A", ["LR::Arrangements"], "Hard", "B on 2; C and D side by side, one of them on 7.",
 steps(("Seating", p("B on 2 (A’s left) brings I into A’s group: chairs 5, 8, 12 go; A 1, B 2, E/F 3, I 4; C and D on 6, 7; G and H on 10, 11.")),
       ("Answer", p("B on 2 faces chair 8, which is removed: B can never be opposite H."))) + fin("A"),
 [("2", "Possible."), ("3", "Possible."), ("4", "Possible."), ("5", "A is impossible.")])

X.group("6-10", "Home and away", context=ctx("6-10", "In a cricket"), directions=D(6, 10),
 setsol=steps(("Venues", table(["Pair", "Venues"], [["D–M", "D, D"], ["D–C", "D, C"], ["D–K", "D, K"], ["D–H", "D, D"], ["M–C", "C, M"], ["M–K", "M, M"], ["M–H", "H, H"], ["C–K", "C, K"], ["C–H", "C, C"], ["K–H", "H, H"]])),
              ("Home matches", p("Delhi 6, Chennai 5, Hyderabad 4, Mumbai 3, Kolkata 2."))),
 concept=p("Track each pair as ‘both at X’ or ‘split’; the consecutive totals 2–6 then fix every pair."))
X.q(6, "A", ["LR::Arrangements"], "Medium", "Mumbai–Hyderabad: both in Hyderabad.", steps(("Answer", p("0."))) + fin("A", "0"), SLIP("2", "3", "4", "5"))
X.q(7, "B", ["LR::Arrangements"], "Medium", "Chennai hosts 5.", steps(("Answer", p("5."))) + fin("B", "5"), SLIP("1", "3", "4", "5"))
X.q(8, "B", ["LR::Arrangements"], "Medium", "Chennai–Kolkata split.", steps(("Answer", p("1."))) + fin("B", "1"), SLIP("1", "3", "4", "5"))
X.q(9, "E", ["LR::Arrangements"], "Easy", "6, 5, 3.", steps(("Order", p("Delhi, Chennai, Mumbai."))) + fin("E"), SLIP("1", "2", "3", "4"))
X.q(10, "D", ["LR::Arrangements"], "Easy", "Chennai’s only ‘both at home’ pair.", steps(("Answer", p("Hyderabad."))) + fin("D", "Hyderabad"), SLIP("1", "2", "3", "5"))

X.group("11-13", "Seven friends at the gym", context=ctx("11-13", "A, B, C"), directions=D(11, 13),
 setsol=steps(("Slots", p("Evening: E, F. C afternoon, D morning. A is with neither B nor G, and B isn’t with C, so B and G are in the morning and A in the afternoon.")),
              ("Days", table(["Day", "Off"], [["Mon", "B"], ["Tue", "A"], ["Wed", "C"], ["Thu", "F"], ["Fri", "E"], ["Sat", "G"], ["Sun", "D"]]))),
 concept=AR)
X.q(11, "A", ["LR::Arrangements"], "Medium", "Afternoon slot.", steps(("Answer", p("C and A."))) + fin("A"), SLIP("2", "3", "4", "5"))
X.q(12, "D", ["LR::Arrangements"], "Medium", "Morning people can’t take Wednesday or Friday.",
 steps(("Chain", p("C (Wed) then F (Thu); E takes Friday; G can’t take Monday, so G Saturday and B Monday."))) + fin("D", "Monday"), SLIP("1", "2", "3", "5"))
X.q(13, "C", ["LR::Arrangements"], "Easy", "Morning slot.", steps(("Answer", p("B, G and D."))) + fin("C"), SLIP("1", "2", "4", "5"))

X.group("14-16", "Who is lying about group sizes?", context=ctx("14-16", "Thirty-six"), directions=D(14, 16),
 setsol=steps(("Sizes", p("A < B < C < D, each at least 6, total 36. List all such splits and mark which statements hold."))),
 concept=p("Turn each ‘if X lies then Y lies’ into: whenever X’s statement is false, Y’s must be false too."))
X.q(14, "E", ["LR::Logical_Deduction"], "Hard", "If Tarun lies, A ≥ 7.",
 steps(("Then", p("If A ≠ 6, the only splits are 7, 8, 9, 12 and 7, 8, 10, 11: B is 8 both times, so Vikas lies too.")),
       ("Others", p("7, 8, 10, 11 has Tarun lying but Saral and Himanshu truthful, so A and C fail; 6, 8, 10, 12 has Vikas lying but Saral truthful, so B fails; 6, 8, 9, 13 has Vikas lying but Himanshu truthful, so D fails."))) + fin("E"), SLIP("1", "2", "3", "4"))
X.q(15, "C", ["LR::Logical_Deduction"], "Medium", "B ≠ 8 and C = 10.",
 steps(("Splits", p("6, 7, 10, 13 or 6, 9, 10, 11: D is 13 or 11.")), ("Option", p("13."))) + fin("C", "13"), SLIP("1", "2", "4", "5"))
X.q(16, "E", ["LR::Logical_Deduction"], "Medium", "B, C, D in AP.",
 steps(("Splits", p("6, 7, 10, 13; 6, 8, 10, 12; 6, 9, 10, 11: A is always 6 and C always 10.")), ("Truthful", p("Tarun and Saral."))) + fin("E"), SLIP("1", "2", "3", "4"))

X.group("17-18", "Parking seven cars", context=ctx("17-18", "The parking lot"), directions=D(17, 18),
 setsol=steps(("Cases", p("F1 holds three cars: either Brown, Pink, Green or Silver, Black, Green. Red and Yellow always go together on F2."))),
 concept=AR)
X.q(17, "D", ["LR::Arrangements"], "Easy", "Test each option.", steps(("Possible", p("Brown, Pink and Green."))) + fin("D"), SLIP("1", "2", "3", "5"))
X.q(18, "C", ["LR::Arrangements"], "Easy", "Red needs Yellow beside it.", steps(("Never on F1", p("Red (and Yellow)."))) + fin("C", "Red"), SLIP("1", "2", "4", "5"))

CONCL = ["Only conclusion I can be derived.", "Only conclusion II can be derived.", "Only conclusion III can be derived.",
         "Exactly two of the three conclusions can be derived.", "All three conclusions can be derived."]
X.group("19-21", "Three conclusions each",
 context=("Each question gives some information followed by three conclusions. Choose: A if only conclusion I can be derived; B if only II; C if only III; D if exactly two of the three can be derived; E if all three can be derived.\n\n"
          "Questions 19 and 20: Himanshu chooses from shirts (Black, Brown, Red), trousers (Denim, Formal, Couterize, Cargo, Party) and shoes (Sports, Leather). "
          "(i) He never wears Sports shoes with Formal trousers, nor Leather shoes with Couterize or Cargo trousers. (ii) He wears each shirt with exactly three of the five kinds of trousers."),
 directions="Answer questions 19 to 21.", concept=p("Formal needs Leather; Couterize and Cargo need Sports; Denim and Party allow either."))
X.q(19, "B", ["LR::Logical_Deduction"], "Medium", "Brown can’t wear Formal or Party.",
 steps(("Brown", p("Its three trousers must be Denim, Couterize and Cargo: II is certain.")), ("Others", p("Brown with Denim may use Leather, so I isn’t certain; Black’s third trouser may be Denim or Couterize, so III isn’t certain."))) + fin("B"),
 [("1", "I isn’t certain."), ("3", "III isn’t certain."), ("4", "Only II."), ("5", "Only II.")], opts=CONCL)
X.q(20, "D", ["LR::Logical_Deduction"], "Hard", "No Leather with Black, no Sports with Red, Party only with Brown and Red.",
 steps(("Black", p("No Leather rules out Formal; Party isn’t allowed: Black wears Denim, Couterize and Cargo, always with Sports shoes. So II is certain.")),
       ("Red", p("No Sports rules out Couterize and Cargo: Red wears Denim, Formal, Party.")),
       ("III", p("Sports shoes go with Denim, Couterize, Cargo (with Black) and Party (with Brown): 4 kinds. Certain.")),
       ("I", p("Brown’s other two trousers are open: not certain.")), ("Verdict", p("Exactly two (II and III)."))) + fin("D"),
 [("1", "I isn’t certain."), ("2", "III also holds."), ("3", "II also holds: Black must wear Sports shoes with Denim."), ("5", "I isn’t certain.")],
 opts=CONCL)
X.q(21, "D", ["LR::Logical_Deduction"], "Medium", "Read ‘a sum of two prime numbers’ as two different primes: 5, 7, 8, 9, 10, 12, 13, 14.",
 steps(("Tarun", p("Tarun’s count is even and double the gap between the others, both smaller than Tarun.")),
       ("Only case", p("Tarun 14, the others 5 and 12 (gap 7).")), ("Conclusions", p("I true; II (5 + 12 = 17) true; III unknown (Vikas has 5 or 12)."))) + fin("D"),
 [("1", "II also holds."), ("2", "I also holds."), ("3", "III isn’t certain."), ("5", "III isn’t certain.")], opts=CONCL)

X.q(22, "A", ["DM::Strategy"], "Medium", "Promising product, struggling company, more money asked.",
 steps(("Best", p("Invest, but with a high bar and a risk plan (possibly diluting the founder): protects the fund while backing the technology."))) + fin("A"),
 [("2", "A consideration, not a decision."), ("3", "Ignores the new product."), ("4", "Doesn’t answer the funding call."), ("5", "Abandons a promising idea.")])
X.q(23, "D", ["DM::Change_Management"], "Medium", "Resistance to a new CEO moving too fast.",
 steps(("Best", p("Listen to divergent views, learn the existing processes, then change at a workable pace."))) + fin("D"),
 [("1", "Purges breed fear."), ("2", "Divisive."), ("3", "Doesn’t address her approach."), ("5", "Outsources the problem.")])
X.group("24-25", "Talented people are leaving", context=ctx("24-25", "DH partners"), directions=D(24, 25), concept=PEOPLE)
X.q(24, "D", ["DM::People_Management"], "Hard", "Exit interviews were silent; people won’t speak openly.",
 steps(("Order", p("4 (accountability: least relevant now) < 3 (open door: some help) < 1 (listening tours: direct feedback) < 2 (anonymous blog: candid input)."))) + fin("D", "4, 3, 1, 2"),
 [("1", "Reverse order."), ("2", "4 isn’t the most effective."), ("3", "1 beats 2? Anonymity matters more here."), ("5", "3 isn’t the most effective.")], q=nlst(X.text(24)))
X.q(25, "E", ["DM::People_Management"], "Medium", "An out-of-turn promotion after a threat to leave.",
 steps(("Verdict", p("Wrong: it tells others that threatening to leave gets rewarded."))) + fin("E"),
 [("1", "Rewards threats."), ("2", "That is the wrong message."), ("3", "Fairness matters, but the bigger issue is the precedent."), ("4", "Optics, not substance.")])
X.q(26, "B", ["DM::Ethics"], "Medium", "Early-booked sales distort numbers now.",
 steps(("Best", p("Raise it at once with the group manager and make the risks clear: it’s his job, and delay compounds the damage."))) + fin("B"),
 [("1", "Delay lets it continue."), ("3", "Skips the manager."), ("4", "Escalates first."), ("5", "Lets this quarter be misreported.")])
X.q(27, "E", ["DM::People_Management"], "Easy", "Staff bring her even small problems.",
 steps(("Best", p("Delegate decisions and build a culture of initiative."))) + fin("E"),
 [("1", "Treats the symptom."), ("2", "Vague."), ("3", "Adds a layer."), ("4", "Loses her strength.")])
X.group("28-29", "Undisclosed buzz marketing", context=ctx("28-29", "Rachel"), directions=D(28, 29), concept=PEOPLE)
X.q(28, "C", ["DM::Ethics"], "Medium", "The problem is the concealment, not buzz marketing.",
 steps(("Best", p("Keep the idea but drop the rule that opinion leaders must hide their tie to the company."))) + fin("C"),
 [("1", "Abandons a good idea."), ("2", "Passes the buck."), ("4", "Ignores the deception."), ("5", "Frames ethics as only a PR risk.")])
X.q(29, "B", ["DM::Ethics"], "Easy", "Who is being misled?", steps(("Dilemma", p("Customers are kept from knowing the promoters are paid."))) + fin("B"),
 [("1", "The client knows."), ("3", "Not the dilemma."), ("4", "Not the dilemma."), ("5", "A is wrong.")])
X.q(30, "C", ["DM::People_Management"], "Medium", "A serious complaint about a rising star with recent concerns.",
 steps(("Best", p("Hear his side first, then decide: fair and informed."))) + fin("C"),
 [("1", "Punitive before hearing him."), ("2", "Formal step before a conversation."), ("4", "Assumes guilt."), ("5", "Prejudges the outcome.")])
