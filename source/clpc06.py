# -*- coding: utf-8 -*-
# Cope Launcher PC 6 (2023): VARC (20 of 24; Q5, Q14–16 left out). DILR and QA: clpc06_dilr.py, clpc06_qa.py.
from fmt import steps, final, trap, ev, why, table, p
from paperlib import Mock
from clclib import MSO
import clclib

P = Mock(6, "clpc06.json", series=9001)
P.passage("V1", "Passage 1 — Is automation making us dumber?", "Science_and_Technology")
P.passage("V2", "Passage 2 — The unconscious mind", "Philosophy_and_Psychology")
P.passage("V3", "Passage 3 — Time in physics", "Science_and_Technology")
P.passage("V4", "Passage 4 — Renaissance educational ideas", "Philosophy_and_Psychology")
V = P.Q["VARC"]
pj = lambda n: clclib.pj(P, n)
ms = lambda n: clclib.ms(P, n)
summ = lambda n: clclib.summ(P, n)

P.rc(1, "V1", "Inference", "3", "Medium",
 "Socrates feared memory would fade as people relied on writing.",
 steps(("Choosing", p("With information written down, memorising mattered less: option 3 follows. The rest overstate."))) + final("Option 3"),
 "inference", [("1", "‘Saw no value’ overstates."), ("2", "‘Eliminated’ overstates."), ("4", "Hunting got worse after agriculture; no comparison of skill.")])
P.rc(2, "V1", "Tone", "4", "Medium",
 "Is the claim argued or asserted?",
 steps(("Choosing", p("Calling complaining a great human skill is the author’s own wry opinion, not a deduction from evidence: option 4."))) + final("Option 4"),
 "inference", [("1", "No facts establish it."), ("2", "No experiences are cited."), ("3", "No paradox is resolved.")])
P.rc(3, "V1", "Inference", "3", "Easy",
 "‘We’ve come around to writing.’",
 steps(("The line", ev(2, "We’ve collectively agreed that writing has been a net positive")), ("Choosing", p("Option 3: our view changed as its benefits showed."))) + final("Option 3"),
 "inference", [("1", "Not personal preference."), ("2", "Not described as divisive."), ("4", "Not an ‘objective necessity’.")])
P.rc(4, "V1", "Inference", "4", "Easy",
 "Writing was resisted, then accepted.",
 steps(("Choosing", p("The author expects today’s complaints to fade the way Socrates’ did: texting will be accepted. Option 4 is the only one not false."))) + final("Option 4"),
 "except", [("1", "He says it frees us."), ("2", "He welcomes the change."), ("3", "He calls Socrates the Luddite.")])

P.rc(6, "V2", "Purpose", "1", "Medium",
 "What is the alternative to?",
 steps(("The line", ev(1, "modern psychological science is still wed to a conscious-centric model of the higher mental processes")), ("Choosing", p("The new definition challenges that model: option 1."))) + final("Option 1"),
 "purpose", [("2", "No power comparison."), ("3", "History, not the purpose."), ("4", "Reverses it: we are aware of stimuli, not their influence.")])
P.rc(7, "V2", "Main_Idea", "4", "Medium",
 "What research shows.",
 steps(("The line", ev(2, "recent research on priming and automaticity effects in the field of social cognition has demonstrated the existence of sophisticated, flexible, and adaptable behaviour guidance systems that are unconscious")), ("Choosing", p("Option 4."))) + final("Option 4"),
 "purpose", [("1", "Not the argument."), ("2", "Psychology is conscious-centric now."), ("3", "Background only.")])
P.rc(8, "V2", "Strengthen", "1", "Medium",
 "Response without awareness.",
 steps(("Choosing", p("Plants responding to light and gravity with no awareness of the effect fits ‘unconscious is the norm in nature’: option 1."))) + final("Option 1"),
 "weaken", [("2", "Communication, not unconsciousness."), ("3", "Learning, not unconsciousness."), ("4", "Claims plant consciousness: weakens it.")])

P.rc(9, "V3", "Inference", "4", "Medium",
 "What does intuitionist maths reject?",
 steps(("The line", ev(4, "which rejects the existence of numbers with infinitely many digits")), ("Choosing", p("Gisin thus treats such numbers as not physically meaningful: option 4."))) + final("Option 4"),
 "except", [("1", "Garbles Einstein’s quote."), ("2", "Statistics don’t make time hard to measure."), ("3", "New information is created as time passes, not by measuring.")])
P.rc(10, "V3", "Main_Idea", "3", "Easy",
 "Time, quantum mechanics, Gisin’s intuitionist maths.",
 steps(("Choosing", p("Option 3 names the topic (time in physics) and the proposed fix (intuitionist mathematics)."))) + final("Option 3"),
 "inference", [("1", "Misses intuitionist maths."), ("2", "Misses time."), ("4", "Misses intuitionism.")])
P.rc(11, "V3", "Purpose", "3", "Hard",
 "Einstein’s block universe shows what?",
 steps(("Choosing", p("He is used to show the block universe, no present in the equations, and no real past/present/future divide. ‘Time itself is an illusion’ goes further than the passage: option 3."))) + final("Option 3"),
 "except", [("1", "Space-time continuum."), ("2", "The present is absent."), ("4", "Past, present and future not distinct.")])
P.rc(12, "V3", "Inference_Except", "3", "Hard",
 "Quantum mechanics describes states probabilistically.",
 steps(("Choosing", p("The passage says outcomes are random, not that a particle’s state can’t be described: option 3 overreaches."))) + final("Option 3"),
 "except", [("1", "The present is missing from physics."), ("2", "Irreversible changes at the quantum scale."), ("4", "Gisin locates the problem in the mathematics.")])

P.rc(13, "V4", "Detail", "2", "Medium",
 "Find the statement that matches the passage exactly.",
 steps(("The line", ev(3, "This philosophical understanding served as the solid foundation for the development of new teaching theory, upon which Comenius based his famous intuitive teaching principle")),
       ("Choosing", p("Option 2 restates it; the others alter a detail."))) + final("Option 2"),
 "inference", [("1", "‘Vicarious’ is wrong: it was personal experience."), ("3", "‘Personality’ replaces ‘body’."), ("4", "Reverses: skills developed through knowledge.")])

P.va(17, pj(17), [], "TITA", "2134", "Para_Jumble", "Medium",
 "Physical, ‘However’ mental, ‘In addition’, why it matters.",
 steps(("Order", p("2 exercise for physical health. 1 ‘However’, recent studies tie it to mental health. 3 so beyond physical benefits it helps well-being. 4 especially today."))) + final("2134"),
 "pj", [("2", "Opens."), ("1", "“However”."), ("3", "Expands."), ("4", "Closes.")], why_title="Why each sentence goes where it does")
P.va(18, pj(18), [], "TITA", "2143", "Para_Jumble", "Easy",
 "Old way, replaced, the new tools, the criticism.",
 steps(("Order", p("2 face-to-face was best. 1 ‘However’ replaced by digital. 4 social media changed interaction. 3 ‘these platforms’ lack depth."))) + final("2143"),
 "pj", [("2", "Opens."), ("1", "“However”."), ("4", "The new tools."), ("3", "“These platforms”.")], why_title="Why each sentence goes where it does")
P.va(19, summ(19), V[19]["opts"], "MCQ", "4", "Summary", "Easy",
 "Procrastinate well, not never.",
 steps(("Choosing", p("The author says procrastination can’t be cured, only done well: option 4."))) + final("Option 4"),
 "summary", [("1", "Says ‘curing’."), ("2", "Says ‘overcoming’."), ("3", "Says cure is possible.")])
P.va(20, ms(20), MSO, "MCQ", "1", "Missing_Sentence", "Medium",
 "‘This failure’ = failure to provide livelihoods.",
 steps(("Find the spot", p("Blank 1 follows the failure to create rural livelihoods; the sentence then links it to rural violence and land."))) + final("Option 1"),
 "missing", [("2", "After the land-reform point."), ("3", "Mid-argument."), ("4", "Too late.")])
P.va(21, pj(21), [], "TITA", "3421", "Para_Jumble", "Easy",
 "Culture, consequence, effects, conclusion.",
 steps(("Order", p("3 work culture blurs boundaries. 4 neglecting personal life harms. 2 ‘This’ leads to stress. 1 ‘In conclusion’."))) + final("3421"),
 "pj", [("3", "Opens."), ("4", "Claim."), ("2", "“This”."), ("1", "Conclusion.")], why_title="Why each sentence goes where it does")
P.va(22, summ(22), V[22]["opts"], "MCQ", "1", "Summary", "Hard",
 "‘A big problem for our normal assumptions’.",
 steps(("Choosing", p("Option 1 keeps all three steps and matches the ending: dead ideas reviving challenge our assumptions about the marketplace of ideas. Option 4 adds a call to reassess that the passage doesn’t make."))) + final("Option 1"),
 "summary", [("2", "‘Acknowledges popularity’ misreads."), ("3", "Close, but turns the Greeks into the challenge."), ("4", "Adds a prescription.")])
P.va(23, ms(23), MSO, "MCQ", "4", "Missing_Sentence", "Easy",
 "The incident illustrates ‘two unfortunate incidents in Shopian’.",
 steps(("Find the spot", p("Right after the line naming the Shopian incidents: blank 4."))) + final("Option 4"),
 "missing", [("1", "Breaks the proposal point."), ("2", "Breaks the question."), ("3", "Before the incidents are named.")])
P.va(24, summ(24), V[24]["opts"], "MCQ", "2", "Summary", "Easy",
 "Genes interact with environment.",
 steps(("Choosing", p("Option 2 says the passage challenges genetic determinism with gene networks, epigenetics and environment."))) + final("Option 2"),
 "summary", [("1", "Self-contradictory."), ("3", "Self-contradictory."), ("4", "Says it disregards complexity.")])
