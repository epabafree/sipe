# -*- coding: utf-8 -*-
# Cope Launcher PC 8 (2023): VARC (19 of 24; Q2, Q17, Q19, Q21, Q22 left out). DILR and QA: clpc08_dilr.py, clpc08_qa.py.
from fmt import steps, final, trap, ev, why, table, p
from paperlib import Mock
from clclib import MSO
import clclib

P = Mock(8, "clpc08.json", series=9001)
P.passage("V1", "Passage 1 — Organic growth and rational planning", "Social_Sciences")
P.passage("V2", "Passage 2 — Cosmic curiosity", "Science_and_Technology")
P.passage("V3", "Passage 3 — How camels save water", "Science_and_Technology")
P.passage("V4", "Passage 4 — The hidden history of nursery rhymes", "Arts_and_Literature")
V = P.Q["VARC"]
pj = lambda n: clclib.pj(P, n)
ms = lambda n: clclib.ms(P, n)
summ = lambda n: clclib.summ(P, n)

P.rc(1, "V1", "Inference", "4", "Medium", "Paragraph 3 lists what the momentum produced.",
 steps(("The line", ev(3, "Urban reformers began to advocate for better housing conditions, public health measures, and the establishment of parks and green spaces to improve the quality of life for urban residents")),
       ("Choosing", p("More orderly landscapes that improved residents’ lives is a consequence: option 4. Option 1 is close, but the passage presents that shift as the new emphasis itself (‘marked a significant departure’), not a result of the momentum."))) + final("Option 4"),
 "except", [("1", "The departure describes the new emphasis, not its consequence."), ("2", "Collaboration came from resistance, not from rational planning’s momentum."), ("3", "The built environment is said to help well-being, not worsen environmental issues.")])
P.rc(3, "V1", "Inference", "3", "Hard", "Why both? Each answered something.",
 steps(("Choosing", p("Organic growth responded to population and economic demands; rational planning responded to the problems that growth created. The mix came from the era’s different challenges and opportunities: option 3."))) + final("Option 3"),
 "inference", [("1", "Tension is one part, not the reason both appear."), ("2", "Explains only rational planning."), ("4", "Explains resistance only.")])
P.rc(4, "V1", "Main_Idea", "3", "Medium", "What the passage is about, plus where it ends up.",
 steps(("Choosing", p("Urban development, the organic-versus-rational tension, city planning and the legacy in modern cities cover all four paragraphs: option 3."))) + final("Option 3"),
 "inference", [("1", "Misses the modern legacy and the contrast."), ("2", "Enlightenment thinking is a side detail."), ("4", "‘Social and economic fabric’ is a side detail.")])

P.rc(5, "V2", "Inference", "3", "Medium", "Two ‘distinct but interconnected’ approaches.",
 steps(("The line", ev(2, "two distinct but interconnected approaches")), ("Choosing", p("Science expands knowledge; art imagines possibilities; each feeds the other: option 3."))) + final("Option 3"),
 "inference", [("1", "Not opposed."), ("2", "‘Guide’ overstates."), ("4", "They don’t challenge each other.")])
P.rc(6, "V2", "Inference", "3", "Medium", "Which one is supported?",
 steps(("The line", ev(3, "to the formulation of international agreements ensuring the responsible and sustainable use of extraterrestrial resources")),
       ("Choosing", p("Tricky issues needing agreements among parties: option 3 is true."))) + final("Option 3"),
 "except", [("1", "It ‘transcends’ earthly concerns; not escape."), ("2", "The disputes are analogous, not colonisation itself."), ("4", "No weighing is given.")])
P.rc(7, "V2", "Strengthen_Weaken", "1", "Easy", "A ‘driving force’ needs people to care.",
 steps(("Choosing", p("If most people are indifferent or hostile, it can’t drive culture: option 1."))) + final("Option 1"),
 "weaken", [("2", "Commercial funding doesn’t end curiosity."), ("3", "Inaccessibility doesn’t stop it inspiring."), ("4", "Personal motives fit.")])
P.rc(8, "V2", "Detail", "4", "Easy", "The first paragraph defines it.",
 steps(("The line", ev(1, "a desire to venture into the unknown and uncover the mysteries of the cosmos")), ("Choosing", p("Option 4."))) + final("Option 4"),
 "detail", [("1", "That’s the scientific approach."), ("2", "Wonder is one side."), ("3", "Expression is a result.")])

P.rc(9, "V3", "Inference", "3", "Easy", "Find the one correct statement.",
 steps(("The line", ev(2, "allowing camels to reduce the amount of water they need to evaporate to cool their bodies")), ("Choosing", p("Option 3 is correct; the rest are wrong."))) + final("Option 3"),
 "except", [("1", "Low metabolism isn’t stated."), ("2", "It ‘contributes’; ‘prevents’ overstates."), ("4", "The hump stores fat, not water.")])
P.rc(10, "V3", "Detail", "2", "Easy", "What does rehydration do?",
 steps(("The line", ev(5, "the thermal rehydration process helps to offset some of the water loss experienced during the day")), ("Choosing", p("Option 2."))) + final("Option 2"),
 "detail", [("1", "It doesn’t fully replenish."), ("3", "Not about temperature."), ("4", "Not about adapting to changes.")])
P.rc(11, "V3", "Detail", "2", "Easy", "The key adaptation.",
 steps(("The line", ev(3, "camels are able to maintain a higher body temperature, which reduces the need for evaporative cooling")), ("Choosing", p("Option 2."))) + final("Option 2"),
 "detail", [("1", "The hump is an energy reserve."), ("3", "The nose helps conserve; doesn’t absorb."), ("4", "A secondary strategy.")])
P.rc(12, "V3", "Detail", "3", "Easy", "Compare with ‘most mammals’.",
 steps(("The line", ev(2, "This temperature range is higher than that of most mammals")), ("Choosing", p("Option 3."))) + final("Option 3"),
 "detail", [("1", "The hump stores fat."), ("2", "Rehydration happens in the evening."), ("4", "Opposite.")])

P.rc(13, "V4", "Inference", "3", "Medium", "The closing sentences.",
 steps(("The line", ev(3, "allowing us to gain valuable insight into the lives of ordinary people who lived through extraordinary times")), ("Choosing", p("Option 3."))) + final("Option 3"),
 "inference", [("1", "‘Contemporary’ points to the present; the rhymes reflect the past."), ("2", "A window to the past, not the future."), ("4", "Knowledge and wisdom aren’t the stated reason.")])
P.rc(14, "V4", "Main_Idea", "2", "Medium", "The paragraph-3 conclusion.",
 steps(("Choosing", p("Their role in cultural history and what they reveal is the thesis: option 2."))) + final("Option 2"),
 "purpose", [("1", "Origins only."), ("3", "A supporting detail."), ("4", "A supporting detail.")])
P.rc(15, "V4", "Detail", "2", "Easy", "‘In an attempt to preserve…’",
 steps(("The line", ev(1, "In an attempt to preserve these traditional songs and stories for future generations")), ("Choosing", p("Option 2."))) + final("Option 2"),
 "detail", [("1", "Not new rhymes."), ("3", "Not stated."), ("4", "That’s recent scholarship.")])
P.rc(16, "V4", "Inference", "2", "Hard", "Can we read the creators’ intentions?",
 steps(("Choosing", p("The origins are ‘uncertain’ and rhymes changed as they were retold; meanings are uncovered with ‘painstaking research’. The author wouldn’t say they reflect the creators’ unique intentions: option 2."))) + final("Option 2"),
 "except", [("1", "Supported: variations emerged."), ("3", "Supported: retold, adapted."), ("4", "Supported: window into values.")])

P.va(18, pj(18), [], "TITA", "3142", "Para_Jumble", "Easy", "Setting, hero, symbol, relationship.",
 steps(("Order", p("3 introduces the novel and regime; 1 the protagonist; 4 Big Brother and propaganda; 2 the relationship and hope."))) + final("3142"),
 "pj", [("3", "Opens."), ("1", "“The protagonist”."), ("4", "Mechanisms of control."), ("2", "The story moves on.")], why_title="Why each sentence goes where it does")
P.va(20, ms(20), MSO, "MCQ", "1", "Missing_Sentence", "Medium", "Reaction follows the labels.",
 steps(("Choosing", p("After the harsh media labels, public outcry and apologies to scouts continue the reaction; blank 2 is followed by the problems, not reaction."))) + final("Option 1"),
 "missing", [("2", "The next sentence begins describing problems."), ("3", "Leads into the photos."), ("4", "Ends with illness.")])
P.va(23, ms(23), MSO, "MCQ", "3", "Missing_Sentence", "Medium", "The question follows the anecdote.",
 steps(("Choosing", p("The sentence reacts to the map knowing about the lane that morning, and the next sentence (‘And it’s not just cycling’) widens it: blank 3."))) + final("Option 3"),
 "missing", [("1", "Nothing yet about Apple."), ("2", "The map hasn’t appeared yet."), ("4", "The topic has moved on.")])
P.va(24, summ(24), [o.replace("\n", " ") for o in V[24]["opts"]], "MCQ", "3", "Summary", "Medium", "‘Do not go far enough’.",
 steps(("Choosing", p("The suggestions don’t reach the real goal of removing the need to borrow: option 3."))) + final("Option 3"),
 "summary", [("1", "Not being considered."), ("2", "They are ‘valuable’."), ("4", "They ease borrowing, not reduce need.")])
