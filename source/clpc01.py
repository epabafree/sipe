# -*- coding: utf-8 -*-
# Cope Launcher PC 1 (2023): VARC (24 of 24). DILR and QA: clpc01_dilr.py, clpc01_qa.py.
import re
from fmt import steps, final, trap, ev, why, table, p
from paperlib import Mock

P = Mock(1, "clpc01.json", series=9001)
P.passage("V1", "Passage 1 — Why philosophers avoid sleep", "Philosophy_and_Psychology")
P.passage("V2", "Passage 2 — Is disruptive science declining?", "Science_and_Technology")
P.passage("V3", "Passage 3 — Positive psychology and the growth model", "Philosophy_and_Psychology")
P.passage("V4", "Passage 4 — The Rift Valley", "Science_and_Technology")
V = P.Q["VARC"]


from clclib import MSO
import clclib
pj = lambda n: clclib.pj(P, n)
ms = lambda n: clclib.ms(P, n)
summ = lambda n: clclib.summ(P, n)


# ---------------- Passage 1 (Q1–4) ----------------
P.rc(1, "V1", "Except", "4", "Medium",
 "Find each reason in the passage; the odd one has no line behind it.",
 steps(("Reasons given", p("Contagion (‘as if talking about sleep might induce it’), philosophy as cultivated wakefulness, and fear that their own works send readers to sleep.")),
       ("Choosing", p("Nothing says philosophers find sleep unappealing or useless: option 4."))) + final("Option 4"),
 "except",
 [("1", "The contagion line."), ("2", "‘The most unpeeled mode of wakefulness’."), ("3", "‘The sleep that their own works may induce’.")])

P.rc(2, "V1", "Inference", "2", "Medium",
 "Descartes: the mind is a substance, so it can’t be switched off.",
 steps(("His view", ev(3, "it would not be worthy of the status of a substance, which should be immune from mere accidents")),
       ("Choosing", p("A substance that an outside agent can extinguish or rekindle is exactly what he denies: option 2."))) + final("Option 2"),
 "inference",
 [("1", "‘Cessation of thinking meant ceasing to be an ‘I’’."), ("3", "‘We never stop thinking, even in the deepest sleep’."), ("4", "Sleep thoughts leave no memories: no bridge to waking life.")])

P.rc(3, "V1", "Purpose", "4", "Easy",
 "Reasons for avoidance plus Descartes, Locke and Leibniz.",
 steps(("The thread", p("The passage explains why philosophers shy away from sleep and sets out the opposed views of Descartes, Locke and Leibniz, leaving the reader to referee.")),
       ("Choosing", p("Option 4 covers both."))) + final("Option 4"),
 "purpose",
 [("1", "Only the first half."), ("2", "The author doesn’t refute Descartes."), ("3", "No consensus is argued for.")])

P.rc(4, "V1", "Strengthen", "1", "Easy",
 "Locke: we don’t think when asleep.",
 steps(("Locke", ev(4, "we do not think when asleep, and that’s the end of the story")),
       ("Choosing", p("Research showing the mind is dormant in sleep backs him: option 1."))) + final("Option 1"),
 "weaken",
 [("2", "Thinking in deep sleep: against Locke."), ("3", "Assumes sleeping thoughts exist."), ("4", "About responsibility, not thinking.")])

# ---------------- Passage 2 (Q5–8) ----------------
P.rc(5, "V2", "Inference", "4", "Easy",
 "Look for a line linking the decline to something else.",
 steps(("The line", ev(4, "declining disruptiveness could be linked to the sluggish productivity and economic growth")),
       ("Choosing", p("Option 4."))) + final("Option 4"),
 "inference",
 [("1", "Peer review isn’t discussed."), ("2", "‘Only STEM’ is unsupported."), ("3", "Conflicts aren’t mentioned.")])

P.rc(6, "V2", "Inference", "3", "Easy",
 "Why is the DNA paper cited?",
 steps(("The line", ev(3, "Single papers do have the potential to disrupt or create fields")),
       ("Choosing", p("The DNA model is the example of a paper that opened a field: option 3."))) + final("Option 3"),
 "inference",
 [("1", "Nothing about being a doctor."), ("2", "No comparison of the two."), ("4", "The crystallography was Rosalind Franklin’s.")])

P.rc(7, "V2", "Inference_Except", "2", "Medium",
 "Check the direction of the trend.",
 steps(("The line", ev(1, "it is less likely now than in the mid-twentieth century that any one paper or patent will be ‘highly disruptive’")),
       ("Choosing", p("Mid-century had more disruptive work, not fewer: option 2 reverses it."))) + final("Option 2"),
 "except",
 [("1", "Last paragraph."), ("3", "The CD index definition."), ("4", "‘Others argue … shouldn’t cause concern’.")])

P.rc(8, "V2", "Main_Idea", "1", "Easy",
 "What will scholars do next?",
 steps(("The line", ev(6, "No doubt scholars will further analyse the importance of these findings")),
       ("Choosing", p("Option 1."))) + final("Option 1"),
 "inference",
 [("2", "A detail, not the point."), ("3", "‘Best tool’ is not claimed."), ("4", "The findings are open to analysis, not conclusive.")])

# ---------------- Passage 3 (Q9–12) ----------------
P.rc(9, "V3", "Except", "1", "Medium",
 "The quoted line ties individual freedom to socially constructive behaviour.",
 steps(("The quote", p("Free, autonomous people express themselves ‘in a more socially constructive way’: the individual and the group gain together.")),
       ("Choosing", p("Option 1 says individual needs harm the collective, the opposite."))) + final("Option 1"),
 "except",
 [("2", "Follows: helping the person helps everyone."), ("3", "‘Socially constructive’ expression."), ("4", "Individuals build the social whole.")])

P.rc(10, "V3", "Inference_Except", "2", "Medium",
 "Whose view is ‘destructive impulses’?",
 steps(("The line", ev(2, "the psychoanalytical view of the human being as driven by destructive impulses")),
       ("Choosing", p("That is one school’s view, and nothing touches ecological collapse: option 2 can’t be inferred."))) + final("Option 2"),
 "except",
 [("1", "‘Often overused … but its real meaning’."), ("3", "‘A welcome shift … not a paradigm shift’."), ("4", "The opening sentence.")])

P.rc(11, "V3", "Inference", "4", "Medium",
 "Where does positive psychology put the responsibility?",
 steps(("The line", ev(2, "putting the responsibility on the person to manage or cope better in adverse circumstances")),
       ("Choosing", p("Option 4."))) + final("Option 4"),
 "inference",
 [("1", "No ‘illusion’ is claimed."), ("2", "‘Conscious efforts’ goes too far."), ("3", "‘Revolutionary’ and ‘victim’ overstate.")])

P.rc(12, "V3", "Application", "1", "Medium",
 "Positive psychology’s culture fixes the person, not the environment.",
 steps(("The culture", p("Stressed workers are sent to well-being sessions; the workload stays.")),
       ("Choosing", p("A company that changes its hours to stop burnout fixes the environment: option 1 doesn’t fit."))) + final("Option 1"),
 "inference",
 [("2", "Counsel the student to fit the school."), ("3", "The person is still the one judged against the rules."), ("4", "Individual coping checks.")])

# ---------------- Passage 4 (Q13–16) ----------------
P.rc(13, "V4", "Inference", "3", "Medium",
 "Brevity of a life vs near-eternity of rock.",
 steps(("Read the line", p("‘The vanishing brevity of an individual life’: humans die. ‘The near-eternity of a mineralised geologic life’: fossils, as rock, last.")),
       ("Choosing", p("Option 3."))) + final("Option 3"),
 "inference",
 [("1", "The line is about mortality, not adaptability."), ("2", "Humans aren’t immortal."), ("4", "‘Victorious’ is not the point.")])

P.rc(14, "V4", "Main_Idea", "1", "Easy",
 "Origins and our tie to the earth.",
 steps(("Choosing", p("The Rift is where we come from and shows how the earth made us: option 1."))) + final("Option 1"),
 "inference",
 [("2", "The universe is beyond scope."), ("3", "Ecosystems are background, not the point."), ("4", "‘Most accurate’ is extreme.")])

P.rc(15, "V4", "Except", "1", "Medium",
 "Which statement would the author accept?",
 steps(("The line", ev(2, "Geological processes create particular landforms that generate particular environments and support particular kinds of life. In a literal sense, the earth made us")),
       ("Choosing", p("Human origins came about through earthly processes: option 1."))) + final("Option 1"),
 "except",
 [("2", "Reverses cause and effect."), ("3", "Cosmic processes aren’t raised."), ("4", "Against the passage.")])

P.rc(16, "V4", "Inference", "2", "Medium",
 "Diverse, shifting land made us adapters.",
 steps(("The line", ev(3, "We had to be, because the Rift Valley in which we were born is a complex, fragmented, shifting place")),
       ("Choosing", p("The broken, varied terrain shaped the setting early humans lived in: option 2."))) + final("Option 2"),
 "inference",
 [("1", "The haze is about the valley’s size."), ("3", "Lakes are mentioned; ‘replete with green’ isn’t."), ("4", "Humans did adapt.")])

# ---------------- Verbal ability (Q17–24) ----------------
P.va(17, pj(17), [], "TITA", "2143", "Para_Jumble", "Medium",
 "Never left; back in the same building; why; but the age makes it odd.",
 steps(("Order", p("2 states the theme: never left Istanbul. 1 ‘fifty years on’ he is back in the same apartments. 4 ‘this persistence’ explains the staying. 3 ‘But we live in an age’ of migration, which makes staying hard to explain."))) + final("2143"),
 "pj", [("2", "Opens."), ("1", "Specifics of staying."), ("4", "“This persistence”."), ("3", "“But”: the contrast closes.")],
 why_title="Why each sentence goes where it does")

P.va(18, pj(18), [], "TITA", "1243", "Para_Jumble", "Medium",
 "Water-holding, its failure, research on it, named studies.",
 steps(("Order", p("1 sets out water-holding capacity. 2 ‘If the water binding is not sufficient’ describes syneresis. 4 its mechanisms have been studied. 3 gives the named studies."))) + final("1243"),
 "pj", [("1", "Opens."), ("2", "The failure."), ("4", "Studied extensively."), ("3", "Examples last.")],
 why_title="Why each sentence goes where it does")

P.va(19, summ(19), V[19]["opts"], "MCQ", "2", "Summary", "Medium",
 "Constraint plus exceptions.",
 steps(("What the passage says", "<ol><li>Medieval women were trained for home and family.</li><li>Under patriarchy and misogyny few could learn, yet some succeeded in many fields.</li></ol>"),
       ("Choosing", p("Option 2."))) + final("Option 2"),
 "summary", [("1", "Drops patriarchy and misogyny."), ("3", "‘Could only’ overstates and drops the achievers."), ("4", "Only the last line.")])

P.va(20, ms(20), ["Option 1", "Option 2", "Option 3", "Option 4"], "MCQ", "2", "Missing_Sentence", "Medium",
 "Examples of social learning.",
 steps(("Find the spot", p("Blank 2 follows ‘Social learning is the key ingredient of culture’ and precedes ‘These cultural adaptations’: the skills animals learn from each other are those adaptations."))) + final("Option 2"),
 "missing", [("1", "Before culture is introduced."), ("3", "Breaks the adaptations → selection link."), ("4", "After ‘Thus’, too late.")])

P.va(21, pj(21), [], "TITA", "4123", "Para_Jumble", "Medium",
 "Late detection; manual searches inefficient; an example; automation.",
 steps(("Order", p("4 detection comes late. 1 proactive manual searches ‘however’ are inefficient. 2 an example: public records. 3 ‘these databases’ searched automatically."))) + final("4123"),
 "pj", [("4", "Opens."), ("1", "“However”."), ("2", "Example."), ("3", "“These databases”: solution.")],
 why_title="Why each sentence goes where it does")

P.va(22, summ(22), V[22]["opts"], "MCQ", "4", "Summary", "Easy",
 "Desire → positive evaluation → defence.",
 steps(("What the passage says", "<ol><li>We idealise what we desire.</li><li>It also defends a partly arbitrary choice, like a new car buyer.</li></ol>"),
       ("Choosing", p("Option 4."))) + final("Option 4"),
 "summary", [("1", "Contradicts the passage."), ("2", "‘Always conscious’."), ("3", "‘Never’ overstates the example.")])

P.va(23, ms(23), ["Option 1", "Option 2", "Option 3", "Option 4"], "MCQ", "1", "Missing_Sentence", "Medium",
 "‘It’ needs China’s return to work.",
 steps(("Find the spot", p("‘It is a slow and rocky process’ fits right after ‘China is getting back to work’; the next sentences show the slow progress."))) + final("Option 1"),
 "missing", [("2", "Breaks the U.S.–Europe comparison."), ("3", "Splits the demand point."), ("4", "Too late.")])

P.va(24, summ(24), V[24]["opts"], "MCQ", "1", "Summary", "Medium",
 "Expectation, animals too, subversive.",
 steps(("What the passage says", "<ol><li>Rhythm is anticipation.</li><li>Some animals share it.</li><li>Shared rhythm can be subversive: the 1994 rave law.</li></ol>"),
       ("Choosing", p("Option 1."))) + final("Option 1"),
 "summary", [("2", "‘Submission’ misreads ‘subversive’."), ("3", "‘Most animals’: most don’t."), ("4", "‘Submissive’ again.")])
