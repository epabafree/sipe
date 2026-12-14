# -*- coding: utf-8 -*-
# Cope Launcher PC 9 (2023): VARC (20 of 24; Q9, Q11, Q14, Q18 left out). DILR and QA: clpc09_dilr.py, clpc09_qa.py.
from fmt import steps, final, trap, ev, why, table, p
from paperlib import Mock
from clclib import MSO
import clclib

P = Mock(9, "clpc09.json", series=9001)
P.passage("V1", "Passage 1 — Mechanics in the Middle Ages", "Science_and_Technology")
P.passage("V2", "Passage 2 — Chicks and gravity", "Science_and_Technology")
P.passage("V3", "Passage 3 — The velocity of currency", "Social_Sciences")
P.passage("V4", "Passage 4 — The paradox of irritation", "Philosophy_and_Psychology")
V = P.Q["VARC"]
pj = lambda n: clclib.pj(P, n)
ms = lambda n: clclib.ms(P, n)
summ = lambda n: clclib.summ(P, n)
def Q(n): return V[n]["q"].replace("\n", " ")
def O(n): return [o.replace("\n", " ") for o in V[n]["opts"]]

P.rc(1, "V1", "Inference", "2", "Medium", "Find the two features the author credits to medieval thinkers.",
 steps(("The line", ev(4, "the consideration of mechanics as a core part of physics, together with the mathematical treatment of weights, forces and resistances, all generally assumed to characterise the birth of modern science, was there long before Galileo")),
       ("Choosing", p("Option 2 names both features: mathematical treatment, and mechanics as an essential part of physics. Option 3 turns them into a belief that caused the method, which the passage never says."))) + final("Option 2"),
 "inference", [("1", "‘Unknown to previous generations’ isn’t claimed."), ("3", "Adds a causal ‘as they believed’."), ("4", "Unfinished, and misses mechanics as core physics.")], q=Q(1), opts=O(1))
P.rc(2, "V1", "Inference", "3", "Medium", "Which one says more than the passage does?",
 steps(("The line", ev(1, "There is one discipline, often overlooked, that serves to illuminate the Middle Ages")),
       ("Choosing", p("The passage says mechanics illuminates the era and was carried on through it, not that it originated there: option 3."))) + final("Option 3"),
 "except", [("1", "The Greeks ‘glowed’ before it."), ("2", "The scientific revolution is the ‘surging onrush of modernity’."), ("4", "Inanimate and animate bodies both appear.")], q=Q(2), opts=O(2))
P.rc(3, "V1", "Inference", "2", "Medium", "Where did the importance come from?",
 steps(("The line", ev(5, "major advances ensured the transmission of a long, rich and persisting tradition of mechanics to modern philosophers and scientists")),
       ("Choosing", p("‘Did not come from nowhere’ points to a source: modern science inherited it from the medieval tradition. Option 2."))) + final("Option 2"),
 "inference", [("1", "True, but it misses the link to modern science."), ("3", "The redefinition was medieval, not modern."), ("4", "Opposite.")], q=Q(3), opts=O(3))
P.rc(4, "V1", "Purpose", "3", "Medium", "The question sets up a rebuttal.",
 steps(("The line", ev(1, "there remains the widespread impression that the Middle Ages is in some sense a time of stagnancy")),
       ("Choosing", p("He asks whether that view is accurate, then uses mechanics to show it isn’t: option 3."))) + final("Option 3"),
 "purpose", [("1", "Leaves out the refutation."), ("2", "Mechanics, the core of the answer, is missing."), ("4", "‘As essential to the Greek period’ isn’t argued.")], q=Q(4), opts=O(4))

P.rc(5, "V2", "Detail", "4", "Medium", "What was new about the result?",
 steps(("The line", ev(1, "The preference for upward-moving objects represents the first time a stimulus this simple has been shown to trigger attention in chicks before they have any life experience")),
       ("Choosing", p("The finding is that upward motion draws attention with no prior experience at all: option 4. Option 3 leaves out the ‘no experience’ part that makes it a predisposition."))) + final("Option 4"),
 "detail", [("1", "‘Conscious or unconscious’ is left open."), ("2", "Both balls moved."), ("3", "Misses the no-experience point.")], q=Q(5), opts=O(5))
P.rc(6, "V2", "Inference", "3", "Easy", "Which contradicts paragraph 3?",
 steps(("The line", ev(3, "the ability to self-propel against the force of gravity is more likely to be associated with living animals")),
       ("Choosing", p("The researchers suggest movement does help the chicks tell living from non-living: option 3 contradicts that."))) + final("Option 3"),
 "except", [("1", "Stated."), ("2", "The researchers’ speculation."), ("4", "They ‘investigated’ and explored.")], q=Q(6), opts=O(6))
P.rc(7, "V2", "Detail", "3", "Easy", "Paragraph 2 names it.",
 steps(("The line", ev(2, "These impulses are built into the brain from birth and guide an animal’s decisions before it has any lived experiences")), ("Choosing", p("Built-in evolutionary predispositions: option 3."))) + final("Option 3"),
 "detail", [("1", "Responding is the outcome, not the reason."), ("2", "‘Cognitive abilities’ isn’t the passage’s term."), ("4", "‘Build sophisticated abilities’ isn’t said.")], q=Q(7), opts=O(7))
P.rc(8, "V2", "Strengthen", "3", "Medium", "The argument is about innate preference.",
 steps(("Choosing", p("The core claim is an innate pull towards anti-gravity motion. A preference shown with no visual experience is the evidence for it: option 3."))) + final("Option 3"),
 "weaken", [("1", "Method, not evidence."), ("2", "Why chicks were used, not the claim."), ("4", "The link is to living animals, not humans.")], q=Q(8), opts=O(8))

P.rc(10, "V3", "Inference", "4", "Medium", "What does the public think, and is it right?",
 steps(("The line", ev(2, "naturally attribute this retardation to a quantitative deficiency in the circulating medium")),
       ("Choosing", p("That is the public’s mistaken reading; the passage traces retardation to the separation of sale and purchase. Option 4 is the wrong inference."))) + final("Option 4"),
 "except", [("1", "Money appears less often."), ("2", "Circulation ‘gives no clue’ to its origin."), ("3", "Stated.")], q=Q(10), opts=O(10))
P.rc(12, "V3", "Inference", "1", "Hard", "The closing law ties quantity to prices and velocity.",
 steps(("The line", ev(6, "the quantity of the circulating medium is determined by the sum of the prices of the commodities circulating")),
       ("Choosing", p("If quantity is determined by what must be circulated, it can’t be independent of the need for money: option 1."))) + final("Option 1"),
 "except", [("2", "Short-run deviations are allowed for."), ("3", "Deviations are ‘much smaller’ over long periods."), ("4", "Stated.")], q=Q(12), opts=O(12))

P.rc(13, "V4", "Inference", "1", "Medium", "Find the one the author would back.",
 steps(("The line", ev(4, "it offers a holiday from the self, that licenses acts ordinarily proscribed")), ("Choosing", p("Option 1 restates it."))) + final("Option 1"),
 "except", [("2", "Irritation is anger’s ‘little sibling’."), ("3", "‘Dissatisfaction’ is too tame and not argued."), ("4", "One is not moved to act on irritation.")], q=Q(13), opts=O(13))
P.rc(15, "V4", "Purpose", "3", "Medium", "What did the train story show?",
 steps(("Choosing", p("One small grievance after another — no table, sore back, loudspeaker, the partner’s gesture — shows irritation going out and finding causes: option 3."))) + final("Option 3"),
 "purpose", [("1", "Relief came briefly, not calm."), ("2", "That point comes later, in general terms."), ("4", "Irritation passed ‘like a ball’; nothing positive.")], q=Q(15), opts=O(15))
P.rc(16, "V4", "Detail", "2", "Medium", "Anything provokes it, yet it’s empty.",
 steps(("The line", ev(1, "irritation is a feeling in search of causes: it goes out into the world, and finds them")), ("Choosing", p("Option 2."))) + final("Option 2"),
 "detail", [("1", "The causes are little things."), ("3", "Not the paradox."), ("4", "Examples, not the paradox.")], q=Q(16), opts=O(16))

P.va(17, pj(17), [], "TITA", "3241", "Para_Jumble", "Easy", "Feeling, background, mum, result.",
 steps(("Order", p("3 states the anxiety; 2 explains the home; 4 his mum wanted them out; 1 so he drifted aimlessly."))) + final("3241"),
 "pj", [("3", "Opens."), ("2", "Background."), ("4", "Mum."), ("1", "Outcome.")], why_title="Why each sentence goes where it does")
P.va(19, summ(19), O(19), "MCQ", "2", "Summary", "Medium", "Old view overturned, new field begun.",
 steps(("Choosing", p("Syntheses overturned Berzelius and laid the groundwork for prebiotic chemistry: option 2."))) + final("Option 2"),
 "summary", [("1", "Prebiotic interest came later."), ("3", "A detail, not the thrust."), ("4", "Opposite: not inspired by Darwin’s pond.")])
P.va(20, ms(20), MSO, "MCQ", "4", "Missing_Sentence", "Medium", "An example of slow approval.",
 steps(("Choosing", p("The 2005 proposal illustrates the approval maze and leads straight into ‘Last month … finally approved’: blank 4."))) + final("Option 4"),
 "missing", [("1", "Nothing to illustrate yet."), ("2", "Before approvals come up."), ("3", "The approval sentence comes next.")])
P.va(21, pj(21), [], "TITA", "3214", "Para_Jumble", "Medium", "Define, update, bind, how.",
 steps(("Order", p("3 sets out MVVM; 2 how the View updates; 1 data binding keeps them in sync; 4 ‘for this’, the observer pattern."))) + final("3214"),
 "pj", [("3", "Opens."), ("2", "Follows the View Model."), ("1", "Binding."), ("4", "“For this”.")], why_title="Why each sentence goes where it does")
P.va(22, summ(22), O(22), "MCQ", "2", "Summary", "Hard", "Decode: beauty, difficulty, origins, growth.",
 steps(("Choosing", p("Mathematics is beautiful but abstruse, grew from varied cultural and sacred roots, and was advanced by later science: option 2."))) + final("Option 2"),
 "summary", [("1", "Drops the beauty."), ("3", "Ancient practices only."), ("4", "Too narrow: logic only.")])
P.va(23, ms(23), MSO, "MCQ", "3", "Missing_Sentence", "Easy", "Follows ‘suppose…’.",
 steps(("Choosing", p("The example’s set-up needs its options (learn or be hard-wired) before ‘By contrast’: blank 3."))) + final("Option 3"),
 "missing", [("1", "No example yet."), ("2", "No temperature yet."), ("4", "After the contrast.")])
P.va(24, summ(24), O(24), "MCQ", "2", "Summary", "Hard", "Freedom threatened by self-deception.",
 steps(("Choosing", p("Option 2 keeps globalisation, freedom, bad faith and self-deception, and the finite world."))) + final("Option 2"),
 "summary", [("1", "‘False reality’ isn’t the point."), ("3", "Manipulation isn’t said."), ("4", "Technology is context, not cause.")])
