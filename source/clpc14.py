# -*- coding: utf-8 -*-
# Cope Launcher PC 14 (2023): VARC (19 of 24; Q6, Q9, Q10, Q13, Q15 left out). DILR and QA: clpc14_dilr.py, clpc14_qa.py.
from fmt import steps, final, trap, ev, why, table, p
from paperlib import Mock
from clclib import MSO
import clclib

P = Mock(14, "clpc14.json", series=9001)
P.passage("V1", "Passage 1 — The tragedy of the private", "Social_Sciences")
P.passage("V2", "Passage 2 — Brute and active mechanism", "Philosophy_and_Psychology")
P.passage("V3", "Passage 3 — A history of network pictures", "Arts_and_Literature")
P.passage("V4", "Passage 4 — The coelacanth", "Science_and_Technology")
V = P.Q["VARC"]
pj = lambda n: clclib.pj(P, n)
ms = lambda n: clclib.ms(P, n)
summ = lambda n: clclib.summ(P, n)
def Q(n): return V[n]["q"].replace("\n", " ")
def O(n): return [o.replace("\n", " ") for o in V[n]["opts"]]

P.rc(1, "V1", "Inference", "1", "Medium", "The private grew into a global system.",
 steps(("The line", ev(3, "this notion that moved, in short order, from curious idea to ideology to global economic system")),
       ("Choosing", p("The private became neoliberal capitalism and eroded collective effort: option 1 is the closest fit. Abolition (2) goes beyond anything he says."))) + final("Option 1"),
 "inference", [("2", "Too extreme."), ("3", "Opposite."), ("4", "Opposite.")], q=Q(1), opts=O(1))
P.rc(2, "V1", "Inference", "1", "Easy", "Where is the real tragedy?",
 steps(("Choosing", p("The tragedy lies in putting private interest first, not in shared resources: option 1."))) + final("Option 1"),
 "inference", [("2", "Reversed."), ("3", "Private interest is called ‘predominant’, not secondary."), ("4", "Reversed.")], q=Q(2), opts=O(2))
P.rc(3, "V1", "Inference", "4", "Easy", "Look for the reversal.",
 steps(("The line", ev(3, "the idea of the private variously separates, exploits and exhausts those living under its cold operating logic")), ("Choosing", p("Option 4 says the opposite."))) + final("Option 4"),
 "except", [("1", "Argued."), ("2", "Argued."), ("3", "Argued.")], q=Q(3), opts=O(3))
P.rc(4, "V1", "Inference", "4", "Easy", "‘Best factor’ is too strong.",
 steps(("Choosing", p("Mutual aid is one example of cooperation; the passage never ranks it as the best factor: option 4."))) + final("Option 4"),
 "except", [("1", "Stated."), ("2", "Stated."), ("3", "Stated.")], q=Q(4), opts=O(4))

P.rc(5, "V2", "Detail", "4", "Easy", "Agency is the key word.",
 steps(("The line", ev(4, "the belief that agency is an essential and ineradicable part of nature")), ("Choosing", p("Options 1–3 each restate agency: all of them."))) + final("Option 4"),
 "detail", [("1", "True but incomplete."), ("2", "True but incomplete."), ("3", "True but incomplete.")], q=Q(5), opts=O(5))
P.rc(7, "V2", "Inference", "4", "Easy", "Does the author endorse the argument?",
 steps(("Choosing", p("The passage describes the argument from design historically; it never calls it a valid proof: option 4."))) + final("Option 4"),
 "except", [("1", "‘Few people today recall’."), ("2", "Spirits were evacuated."), ("3", "Passive matter became axiomatic.")], q=Q(7), opts=O(7))
P.rc(8, "V2", "Application", "4", "Medium", "Mechanism once meant responsiveness and caprice.",
 steps(("The line", ev(1, "it often suggested the very opposite: responsiveness, engagement, caprice")),
       ("Choosing", p("A weathervane, a chaotic pendulum and a compass all respond to forces. A calendar just marks days: option 4."))) + final("Option 4"),
 "except", [("1", "Capricious."), ("2", "Capricious."), ("3", "Responsive.")], q=Q(8), opts=O(8))

P.rc(11, "V3", "Detail", "1", "Medium", "What do improv and network pictures share?",
 steps(("The line", ev(3, "Both improv and network visualization share the goal of revealing hidden, authentic realms of connectivity")), ("Choosing", p("Option 1."))) + final("Option 1"),
 "detail", [("2", "Spolin frees people from static configurations."), ("3", "Collective creativity is the point."), ("4", "Network visualisation isn’t static.")], q=Q(11), opts=O(11))
P.rc(12, "V3", "Detail", "3", "Medium", "What influenced Moreno?",
 steps(("The line", ev(3, "we can appreciate the extensive iconography of natural philosophy that influenced his network visualizations")),
       ("Choosing", p("‘Tele’ is a socio-gravitational factor, drawn from natural philosophy’s imagery: option 3."))) + final("Option 3"),
 "detail", [("1", "Cartographers didn’t map social relationships."), ("2", "Psychodrama came after."), ("4", "Tele is from Greek ‘distance’, not telecommunication.")], q=Q(12), opts=O(12))

P.rc(14, "V4", "Detail", "3", "Easy", "Which does the author argue?",
 steps(("The line", ev(1, "This resemblance suggests that the Coelacanth may represent an evolutionary link between fish and terrestrial vertebrates")), ("Choosing", p("Option 3."))) + final("Option 3"),
 "detail", [("1", "Conserved elements, not identical genomes."), ("2", "Not ‘definitive’."), ("4", "It expanded knowledge of the group.")], q=Q(14), opts=O(14))
P.rc(16, "V4", "Inference", "2", "Medium", "Find the supported one.",
 steps(("Choosing", p("The lobed fins resemble early tetrapod limbs, supporting a transitional form: option 2."))) + final("Option 2"),
 "except", [("1", "Joints suit shallow water, it says."), ("3", "It aids electroreception, not generation."), ("4", "‘More evolved’ isn’t said.")], q=Q(16), opts=O(16))

P.va(17, ms(17), MSO, "MCQ", "2", "Missing_Sentence", "Medium", "Laziness first, then its purpose.",
 steps(("Choosing", p("After lions and walruses resting most of the day, the sentence turns to purpose, which the ant study then illustrates: blank 2."))) + final("Option 2"),
 "missing", [("1", "Before laziness is shown."), ("3", "After the example."), ("4", "After the conclusion.")])
P.va(18, summ(18), O(18), "MCQ", "2", "Summary", "Medium", "Why do humans have culture?",
 steps(("Choosing", p("Humans can’t live on instinct alone, so culture forms to give order and cooperation: option 2."))) + final("Option 2"),
 "summary", [("1", "Leaves out culture forming."), ("3", "Says ‘in animals’."), ("4", "Inability to reason isn’t the reason given.")])
P.va(19, ms(19), MSO, "MCQ", "1", "Missing_Sentence", "Easy", "Economic purpose, then ‘however’.",
 steps(("Choosing", p("It expands the economic role just before ‘However’ turns to the downside: blank 1."))) + final("Option 1"),
 "missing", [("2", "After ‘however’."), ("3", "Mid-downside."), ("4", "Mid-downside.")])
P.va(20, summ(20), O(20), "MCQ", "4", "Summary", "Medium", "Many effects, so reflect.",
 steps(("Choosing", p("Option 4 holds the multiple effects and the call for balance."))) + final("Option 4"),
 "summary", [("1", "Misses the benefits."), ("2", "Only one downside."), ("3", "Only the conclusion.")])
P.va(21, pj(21), [], "TITA", "3412", "Para_Jumble", "Easy", "Question, method, observation, caveat.",
 steps(("Order", p("3 the question; 4 how to test it; 1 the comparison with soccer; 2 ‘however’, it proves nothing."))) + final("3412"),
 "pj", [("3", "Opens."), ("4", "Method."), ("1", "Finding."), ("2", "Caveat.")], why_title="Why each sentence goes where it does")
P.va(22, pj(22), [], "TITA", "2143", "Para_Jumble", "Medium", "Debate, massacre, cover-up, photo.",
 steps(("Order", p("2 the debate; 1 the 1906 killings; 4 attempts to suppress evidence; 3 ‘however’, a photograph."))) + final("2143"),
 "pj", [("2", "Opens."), ("1", "Event."), ("4", "Suppression."), ("3", "“However”.")], why_title="Why each sentence goes where it does")
P.va(23, summ(23), O(23), "MCQ", "2", "Summary", "Easy", "Influence plus complexity.",
 steps(("Choosing", p("Option 2: profound influence, complex legacy, critical study."))) + final("Option 2"),
 "summary", [("1", "Misses criticism."), ("3", "Only the end."), ("4", "Too narrow.")])
P.va(24, pj(24), [], "TITA", "4231", "Para_Jumble", "Medium", "Fears, gas, scope, France.",
 steps(("Order", p("4 Europe’s fears; 2 gas prices; 3 the crisis spans the EU; 1 ‘also’, insecurities like France’s."))) + final("4231"),
 "pj", [("4", "Opens."), ("2", "Detail."), ("3", "Scope."), ("1", "“Also”.")], why_title="Why each sentence goes where it does")
