# -*- coding: utf-8 -*-
# Cope Launcher PC 7 (2023): VARC (19 of 24; Q8, Q14, Q15, Q20, Q23 left out). DILR and QA: clpc07_dilr.py, clpc07_qa.py.
from fmt import steps, final, trap, ev, why, table, p
from paperlib import Mock
import clclib

P = Mock(7, "clpc07.json", series=9001)
P.passage("V1", "Passage 1 — Youth culture and gangs", "Social_Sciences")
P.passage("V2", "Passage 2 — Evil in applied ethics", "Philosophy_and_Psychology")
P.passage("V3", "Passage 3 — Perspective painting and the cosmos", "Arts_and_Literature")
P.passage("V4", "Passage 4 — How liars and truth-tellers decide", "Philosophy_and_Psychology")
V = P.Q["VARC"]
pj = lambda n: clclib.pj(P, n)
summ = lambda n: clclib.summ(P, n)
def Q(n): return V[n]["q"].replace("\n", " ")
def O(n): return [o.replace("\n", " ") for o in V[n]["opts"]]

P.rc(1, "V1", "Inference", "3", "Easy", "The opening paragraph links the two.",
 steps(("The line", ev(1, "Peddled by media advertising, and augmented by large social and economic forces")), ("Choosing", p("Youth and gang culture are linked and shaped by advertising and socio-economic forces: option 3."))) + final("Option 3"),
 "inference", [("1", "‘Beneficial’ is not said."), ("2", "‘Mixed impact’ is not said."), ("4", "Art isn’t discussed.")], q=Q(1), opts=O(1))
P.rc(2, "V1", "Detail", "2", "Easy", "Who attacks schools?",
 steps(("The line", ev(3, "mass killings by students or others alienated from their fellows or mainstream institutions")), ("Choosing", p("Option 2."))) + final("Option 2"),
 "detail", [("1", "Part of it, but the passage names alienation."), ("3", "Not tied to school violence."), ("4", "Not the cause given.")], q=Q(2), opts=O(2))
P.rc(3, "V1", "Structure", "3", "Hard", "Paragraph 3: schools as symbols. Paragraph 4: identities and antagonisms.",
 steps(("Choosing", p("Paragraph 3 explains school violence through schools’ symbolic weight and alienation; paragraph 4 explains collective violence through ethnic, racial and class antagonisms. Option 3."))) + final("Option 3"),
 "purpose", [("1", "Paragraph 4 is about more than economic decline’s effects."), ("2", "Commercial exploitation is a cause, not something ‘important’."), ("4", "Paragraph 3 isn’t historical.")], q=Q(3), opts=O(3))
P.rc(4, "V1", "Inference", "2", "Medium", "Zero-sum: one’s gain is another’s loss.",
 steps(("Choosing", p("Respect over trivial items, where one gains only if another loses, is a competition for scarce recognition: option 2."))) + final("Option 2"),
 "inference", [("1", "Balance isn’t zero-sum."), ("3", "Not random."), ("4", "Solidarity is the opposite.")], q=Q(4), opts=O(4))

P.rc(5, "V2", "Detail", "1", "Medium", "The passage names ‘the opposing position’.",
 steps(("The line", ev(3, "For the opposing position, death is always bad because it always actively negates the life of a person, destroys future ambitions, and frustrates possible projects")),
       ("Choosing", p("Option 1 restates it; option 2 is the first (deprivation) position."))) + final("Option 1"),
 "detail", [("2", "The first position, not the opposing one."), ("3", "Death is discussed."), ("4", "One is given.")], q=Q(5), opts=O(5))
P.rc(6, "V2", "Inference", "2", "Medium", "How is moral evil in practice treated?",
 steps(("The line", ev(2, "these are uncontroversially condemned, and this is also well justified")), ("Choosing", p("Option 2."))) + final("Option 2"),
 "inference", [("1", "It is uncontroversial."), ("3", "‘Least discussed’ doesn’t mean underestimated."), ("4", "Linked to non-maleficence, not beneficence.")], q=Q(6), opts=O(6))
P.rc(7, "V2", "Main_Idea", "2", "Easy", "Moral evil, then physical (death).",
 steps(("Choosing", p("The passage looks at how forms of evil figure in applied ethics: option 2."))) + final("Option 2"),
 "purpose", [("1", "Only one part."), ("3", "Only one part."), ("4", "Mentioned once.")], q=Q(7), opts=O(7))

P.rc(9, "V3", "Detail", "1", "Medium", "Why prefer perspective?",
 steps(("The line", ev(2, "the natural principle represented by the seminal light rays of God is replaced by the geometrical laws of an invisible spatial framework")),
       ("Choosing", p("Perspective orders nature through geometry: option 1 is the reason the passage develops."))) + final("Option 1"),
 "detail", [("2", "It doesn’t create space."), ("3", "It ends the dualism."), ("4", "Not mentioned.")], q=Q(9), opts=O(9))
P.rc(10, "V3", "Main_Idea", "2", "Medium", "Who, what, and the idea.",
 steps(("Choosing", p("Renaissance perspective painting, da Vinci, geometry and cosmic order cover the passage’s frame: option 2."))) + final("Option 2"),
 "inference", [("1", "Misses da Vinci and perspective painting."), ("3", "Too narrow."), ("4", "Misses da Vinci.")], q=Q(10), opts=O(10))
P.rc(11, "V3", "Inference", "3", "Medium", "‘This same abstract space…’",
 steps(("The line", ev(3, "This same abstract space, working behind the scenes, to link heaven and Earth, can be seen during the Enlightenment in the work of Isaac Newton")), ("Choosing", p("Option 3."))) + final("Option 3"),
 "except", [("1", "Da Vinci painted, not described laws."), ("2", "Newton didn’t use perspective."), ("4", "Opposite.")], q=Q(11), opts=O(11))
P.rc(12, "V3", "Detail", "2", "Medium", "What did the change ‘thus’ make possible?",
 steps(("The line", ev(2, "In the perspectival representation, the natural principle represented by the seminal light rays of God is replaced by the geometrical laws of an invisible spatial framework that prestructures the visible world. Perspectival representation thus made it possible to abandon the ancient conception of a dualistic nature")),
       ("Choosing", p("Option 2 gives the mechanism the passage links to ending the dualism."))) + final("Option 2"),
 "detail", [("1", "A result, described later."), ("3", "Not mentioned."), ("4", "That’s the older style.")], q=Q(12), opts=O(12))

P.rc(13, "V4", "Inference", "3", "Easy", "Just world + illusion of transparency.",
 steps(("Choosing", p("Truth-tellers expect to be believed and so agree to be questioned: option 3."))) + final("Option 3"),
 "inference", [("1", "They face no dilemma."), ("2", "Those are liars’ strategies."), ("4", "Their strategies differ.")], q=Q(13), opts=O(13))
P.rc(16, "V4", "Detail", "4", "Easy", "Strategies vs decisions.",
 steps(("Choosing", p("The model lists speaking, telling the truth, and what to withhold. Avoidance and escape come from a later paragraph, not the model: option 4."))) + final("Option 4"),
 "except", [("1", "Listed."), ("2", "Listed."), ("3", "Listed.")], q=Q(16), opts=O(16))

P.va(17, pj(17), [], "TITA", "2413", "Para_Jumble", "Medium", "News, history, reason, what next.",
 steps(("Order", p("2 the sports desk closes. 4 it was once a pillar. 1 the move integrates The Athletic. 3 The Athletic will now cover sports."))) + final("2413"),
 "pj", [("2", "Opens."), ("4", "Background."), ("1", "“The move”."), ("3", "Result.")], why_title="Why each sentence goes where it does")
P.va(18, pj(18), [], "TITA", "3412", "Para_Jumble", "Medium", "Mystery, why, the meeting, details unknown.",
 steps(("Order", p("3 the status is a mystery. 4 despite the deal he stayed in Russia. 1 Peskov calls details unknown. 2 the commanders pledged loyalty."))) + final("3412"),
 "pj", [("3", "Opens."), ("4", "Context."), ("1", "Peskov."), ("2", "More from Peskov.")], why_title="Why each sentence goes where it does")
P.va(19, summ(19), O(19), "MCQ", "3", "Summary", "Easy", "Benefits and concerns.",
 steps(("Choosing", p("Option 3 keeps both the reach of social media and the concerns."))) + final("Option 3"),
 "summary", [("1", "Benefits only."), ("2", "‘Overshadowed’ isn’t said."), ("4", "Benefits only.")])
P.va(21, pj(21), [], "TITA", "1342", "Para_Jumble", "Medium", "Deal, its term, earlier talks, insolvency exit.",
 steps(("Order", p("1 the exclusivity agreement. 3 it lasts under three weeks. 4 earlier talks ended on insolvency. 2 it exited insolvency in May."))) + final("1342"),
 "pj", [("1", "Opens."), ("3", "Detail."), ("4", "Back-story."), ("2", "Resolution.")], why_title="Why each sentence goes where it does")
P.va(22, summ(22), O(22), "MCQ", "1", "Summary", "Easy", "Urgency and collaboration.",
 steps(("Choosing", p("Option 1 keeps the urgency and the cooperative, sustainable response."))) + final("Option 1"),
 "summary", [("2", "Causes only."), ("3", "Drops the cooperation framing."), ("4", "Drops the urgency.")])
P.va(24, summ(24), O(24), "MCQ", "4", "Summary", "Medium", "The author’s position is the balance.",
 steps(("Choosing", p("The closing sentence is the position: balance AI’s benefits against its risks. Option 4."))) + final("Option 4"),
 "summary", [("1", "Describes, no position."), ("2", "Benefits only."), ("3", "Examples only.")])
