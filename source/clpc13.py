# -*- coding: utf-8 -*-
# Cope Launcher PC 13 (2023): VARC (16 of 24; Q1, Q6, Q10, Q11, Q12, Q15, Q20, Q22 left out). DILR and QA: clpc13_dilr.py, clpc13_qa.py.
from fmt import steps, final, trap, ev, why, table, p
from paperlib import Mock
from clclib import MSO
import clclib

P = Mock(13, "clpc13.json", series=9001)
P.passage("V1", "Passage 1 — Okin on Kant", "Philosophy_and_Psychology")
P.passage("V2", "Passage 2 — Against ‘One Health’ equity", "Social_Sciences")
P.passage("V3", "Passage 3 — Orientalism in Germany and Italy", "Social_Sciences")
P.passage("V4", "Passage 4 — The Declaration and free movement", "Social_Sciences")
V = P.Q["VARC"]
pj = lambda n: clclib.pj(P, n)
ms = lambda n: clclib.ms(P, n)
summ = lambda n: clclib.summ(P, n)
def Q(n): return V[n]["q"].replace("\n", " ")
def O(n): return [o.replace("\n", " ") for o in V[n]["opts"]]

P.rc(2, "V1", "Inference", "4", "Medium", "What does the scrutiny reveal?",
 steps(("Choosing", p("Okin’s reading shows how modern morality was built on reason while women were shut out of it — a gendered story. Whether morality became secular isn’t her point: option 4."))) + final("Option 4"),
 "except", [("1", "Gendered effects: implied."), ("2", "Stated in substance."), ("3", "A social reading of morality fits.")], q=Q(2), opts=O(2))
P.rc(3, "V1", "Main_Idea", "2", "Easy", "Okin exposes the hidden extensions.",
 steps(("The line", ev(7, "Okin’s ingenuity lies in moving our gaze from the foundations of modern morality to its extensions")), ("Choosing", p("Option 2."))) + final("Option 2"),
 "purpose", [("1", "Kant is the case, not the theme."), ("3", "Background only."), ("4", "Too broad.")], q=Q(3), opts=O(3))
P.rc(4, "V1", "Inference", "1", "Medium", "The last paragraph.",
 steps(("The line", ev(8, "to take this as a catalyst for understanding the claims and counterclaims about the status of women in India, both in text and in practice")),
       ("Choosing", p("The author calls for examining the status of women in India, implying the work is still to be done: option 1."))) + final("Option 1"),
 "inference", [("2", "Not said."), ("3", "No such comparison."), ("4", "Not said.")], q=Q(4), opts=O(4))

P.rc(5, "V2", "Purpose", "1", "Medium", "Why quote the Lancet?",
 steps(("Choosing", p("The author sets up the view he will attack: the editorial’s claim, which he presents as defying common sense (toads and mothers, rats and daughters): option 1."))) + final("Option 1"),
 "purpose", [("2", "The criticism comes later."), ("3", "Biodiversity isn’t his framing."), ("4", "He opposes it.")], q=Q(5), opts=O(5))
P.rc(7, "V2", "Strengthen", "2", "Hard", "What backs equal regard?",
 steps(("Choosing", p("One Health 2023 asks that animals be treated on a par with humans. Option 2 grounds that in their intrinsic worth, without the author’s ‘impose human standards’ objection: it supports the view."))) + final("Option 2"),
 "weaken", [("1", "Says nothing of equal worth."), ("3", "Keeps humans’ priority."), ("4", "Restates the author’s dilemma against it.")], q=Q(7), opts=O(7))
P.rc(8, "V2", "Purpose", "1", "Medium", "He wants rodents to thrive yet kills them.",
 steps(("Choosing", p("He shows that protecting his children forces choices an equal-value philosophy can’t accommodate: option 1."))) + final("Option 1"),
 "purpose", [("2", "He feels no dilemma."), ("3", "Too narrow."), ("4", "Not about flexibility.")], q=Q(8), opts=O(8))

P.rc(9, "V3", "Inference", "4", "Medium", "Did the Italians copy the Germans?",
 steps(("The line", ev(1, "The Italians also revisited the relationship established by German orientalism between Indian and classical antiquity")),
       ("Choosing", p("They revisited, not adopted, it: option 4 is invalid."))) + final("Option 4"),
 "except", [("1", "Stated."), ("2", "Stated."), ("3", "The East-to-West progress, with Germans highest, implies it.")], q=Q(9), opts=O(9))

P.rc(13, "V4", "Inference", "2", "Medium", "Why is closing borders against its spirit?",
 steps(("Choosing", p("The author reads the Declaration as rejecting Britain’s barriers to trade and movement, so closing borders runs against it: option 2."))) + final("Option 2"),
 "inference", [("1", "Opposite."), ("3", "A consequence, not his reason."), ("4", "Too strong: ‘motivated by’.")], q=Q(13), opts=O(13))
P.rc(14, "V4", "Detail", "2", "Easy", "‘Like many politicians today …’",
 steps(("The line", ev(2, "Like many politicians today, they were also happy to shift the tax burden onto those who had the least political capacity to object")), ("Choosing", p("Option 2."))) + final("Option 2"),
 "detail", [("1", "They ‘believed’ in austerity; ‘implemented diverse measures’ isn’t said."), ("3", "Regressive taxation is today’s form."), ("4", "Not said.")], q=Q(14), opts=O(14))
P.rc(16, "V4", "Inference", "4", "Easy", "What the Declaration condemned.",
 steps(("The line", ev(4, "condemned George III for ‘cutting off our Trade with all parts of the world’")), ("Choosing", p("Option 4."))) + final("Option 4"),
 "inference", [("1", "Britain’s motive isn’t given."), ("2", "Franklin asked for Scotland’s terms; extent unknown."), ("3", "Subsidies aren’t mentioned.")], q=Q(16), opts=O(16))

P.va(17, ms(17), MSO, "MCQ", "2", "Missing_Sentence", "Medium", "‘In this gender symbolism’.",
 steps(("Choosing", p("It follows the sentence that introduces gender symbolism and precedes ‘Even when the qualities … are positive’: blank 2."))) + final("Option 2"),
 "missing", [("1", "Before the term appears."), ("3", "Mid-argument on positive qualities."), ("4", "Before the conclusion.")])
P.va(18, summ(18), O(18), "MCQ", "2", "Summary", "Easy", "Cause, camps, order.",
 steps(("Choosing", p("Option 2 has the causes, the camps and the bipolar order."))) + final("Option 2"),
 "summary", [("1", "Only governance."), ("3", "Ends at a label."), ("4", "Misplaces the cause.")])
P.va(19, ms(19), MSO, "MCQ", "2", "Missing_Sentence", "Easy", "After the free-for-all.",
 steps(("Choosing", p("‘Under Putin, the muzzle has tightened again’ follows the post-Soviet freedom and precedes state control of TV: blank 2."))) + final("Option 2"),
 "missing", [("1", "Russia not yet introduced."), ("3", "Mid-evidence."), ("4", "After the murders.")])
P.va(21, pj(21), [], "TITA", "1432", "Para_Jumble", "Medium", "Value, ‘yet’, remedy, example.",
 steps(("Order", p("1 weapons proved their worth; 4 yet procurement is slow; 3 new entrants could fix it; 2 SpaceX shows how."))) + final("1432"),
 "pj", [("1", "Opens."), ("4", "“Yet”."), ("3", "Remedy."), ("2", "Example.")], why_title="Why each sentence goes where it does")
P.va(23, summ(23), O(23), "MCQ", "4", "Summary", "Medium", "Understanding grows; IQ not fixed.",
 steps(("Choosing", p("Option 4 is the only one faithful to the passage."))) + final("Option 4"),
 "summary", [("1", "Says improvement fails."), ("2", "Too narrow."), ("3", "Contradicts heritability.")])
P.va(24, pj(24), [], "TITA", "4123", "Para_Jumble", "Easy", "Use, danger, mechanism, outcome.",
 steps(("Order", p("4 digitalis treats heart failure; 1 ‘however’, high doses kill; 2 how it acts on the pump; 3 ‘this’ leads to fibrillation."))) + final("4123"),
 "pj", [("4", "Opens."), ("1", "“However”."), ("2", "Mechanism."), ("3", "“This”.")], why_title="Why each sentence goes where it does")
