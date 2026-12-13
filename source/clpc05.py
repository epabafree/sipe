# -*- coding: utf-8 -*-
# Cope Launcher PC 5 (2023): VARC (23 of 24; Q16 left out). DILR and QA: clpc05_dilr.py, clpc05_qa.py.
from fmt import steps, final, trap, ev, why, table, p
from paperlib import Mock
from clclib import MSO
import clclib

P = Mock(5, "clpc05.json", series=9001)
P.passage("V1", "Passage 1 — Parliamentary federalism in India", "Social_Sciences")
P.passage("V2", "Passage 2 — Sociological theories of crime", "Social_Sciences")
P.passage("V3", "Passage 3 — Bodies, minds and intelligence", "Science_and_Technology")
P.passage("V4", "Passage 4 — A historian on teaching history", "Social_Sciences")
V = P.Q["VARC"]
pj = lambda n: clclib.pj(P, n)
ms = lambda n: clclib.ms(P, n)
summ = lambda n: clclib.summ(P, n)

P.rc(1, "V1", "Inference_Except", "3", "Medium",
 "The quote denies any conflict between the two.",
 steps(("The line", ev(2, "This is, however, not to suggest that there is a ‘conflict’ between parliamentary sovereignty and federalism")),
       ("Choosing", p("Saying parliamentary control is subverted under federalism asserts the very conflict the author denies: option 3."))) + final("Option 3"),
 "except",
 [("1", "No conflict."), ("2", "Not unfettered majority rule."), ("4", "Paragraph 1: each system evolved with its own preferences.")])
P.rc(2, "V1", "Inference", "1", "Easy",
 "Canada and Australia.",
 steps(("The line", ev(3, "The majoritarian character of parliamentary federal institutions has had tremendous impact on the dynamics of federal politics")), ("Choosing", p("Option 1."))) + final("Option 1"),
 "inference", [("2", "Not stated."), ("3", "No ranking."), ("4", "Monarchy’s decline explains Britain’s parliament, not these institutions.")])
P.rc(3, "V1", "Inference", "2", "Hard",
 "Which statement does the passage support, so that denying it would clash with the text?",
 steps(("The line", ev(3, "The majoritarian character of parliamentary federal institutions")),
       ("Choosing", p("Parliamentary government leans towards majority rule (though not ‘unfettered’); denying option 2 contradicts that. The others are already against the passage."))) + final("Option 2"),
 "inference", [("1", "The passage contrasts the UK and US."), ("3", "Federalism ‘does not necessarily imply divided’ sovereignty; that isn’t a claim of united sovereignty."), ("4", "The passage denies the conflict.")])
P.rc(4, "V1", "Inference", "3", "Medium",
 "What explains the forms of government?",
 steps(("The line", ev(1, "What largely explains the emergence of specific types of governance in both the United Kingdom and United States is the peculiar historical circumstances")),
       ("Choosing", p("Option 3 is the only one drawn from the text; the others are absolute or comparative claims it never makes."))) + final("Option 3"),
 "inference", [("1", "‘Solely’."), ("2", "The author denies a contradiction."), ("4", "No comparison of effectiveness.")])

P.rc(5, "V2", "Inference_Except", "4", "Easy",
 "Cressey’s prison-guard point.",
 steps(("The line", ev(2, "if the crime were simply a consequence of prolonged proximity with criminals, then prison guards would be the most criminal group")), ("Choosing", p("Option 4 is exactly what the passage rejects."))) + final("Option 4"),
 "except", [("1", "Differential association."), ("2", "‘Those spending time with delinquent peers will be exposed to more criminal definitions’."), ("3", "Merton’s goals and means.")])
P.rc(6, "V2", "Main_Idea", "1", "Medium",
 "What do the paragraphs cover?",
 steps(("Structure", p("The opening names three traditions (Chicago School, differential association, anomie); the next two paragraphs explain differential association and anomie in turn.")),
       ("Choosing", p("Option 1 covers the whole passage; option 2 fits only the last paragraph."))) + final("Option 1"),
 "purpose", [("2", "Only the anomie paragraph."), ("3", "One detail."), ("4", "Only the opening.")])
P.rc(7, "V2", "Main_Idea", "4", "Medium",
 "Durkheim, then Merton.",
 steps(("The paragraph", p("Durkheim: norms restrain aspirations. Merton adds that society sets both the goals and the legitimate means; a gap between them breeds crime.")),
       ("Choosing", p("Option 4 combines norms, aspirations and means."))) + final("Option 4"),
 "purpose", [("1", "That’s anomie, not differential association."), ("2", "‘Solely Durkheim’ ignores Merton."), ("3", "True but misses Merton’s point.")], q=V[7]["q"].replace("second paragraph", "last paragraph"))
P.rc(8, "V2", "Inference", "2", "Easy",
 "From whom can criminal definitions come?",
 steps(("The line", ev(2, "Sutherland argued that it is possible to receive definitions favourable to violation from the law-abiding")), ("Choosing", p("Option 2."))) + final("Option 2"),
 "inference", [("1", "Not claimed."), ("3", "The passage says such means are not universally available."), ("4", "That is differential association, wrongly reduced.")])

P.rc(9, "V3", "Inference", "2", "Easy",
 "Millions of molecules recognised and remembered.",
 steps(("The line", ev(5, "making it an incredibly complex and sophisticated system")), ("Choosing", p("Option 2."))) + final("Option 2"),
 "inference", [("1", "Opposite."), ("3", "No comparison."), ("4", "‘Most advanced’ overstates.")])
P.rc(10, "V3", "Strengthen", "4", "Easy",
 "Retina, spinal cord, immune system.",
 steps(("Choosing", p("The author’s point is that organs other than the brain take part in perception and thinking: option 4."))) + final("Option 4"),
 "weaken", [("1", "‘Bodies control minds’ is not the claim."), ("2", "They work together, not independently."), ("3", "Brain-centric, the view he questions.")])
P.rc(11, "V3", "Main_Idea", "3", "Easy",
 "Greeks: heart; Renaissance: the brain.",
 steps(("Choosing", p("Serious study of the brain began only with the Renaissance: option 3."))) + final("Option 3"),
 "purpose", [("1", "Garbles the chronology."), ("2", "‘Only the Greeks’."), ("4", "They favoured the heart.")])
P.rc(12, "V3", "Weaken", "1", "Easy",
 "What marks the end of human life in the passage?",
 steps(("The line", ev(3, "Brain death has become the deciding threshold for human life")), ("Choosing", p("Option 1 contradicts it."))) + final("Option 1"),
 "weaken", [("2", "Stated."), ("3", "The author’s claim."), ("4", "Stated: the Greeks saw the heart as the seat of emotion.")])

P.rc(13, "V4", "Main_Idea", "1", "Medium",
 "Society’s trust versus rare invitations.",
 steps(("Choosing", p("Society treats historians as guardians of history, yet he has been invited to speak on teaching only once: option 1."))) + final("Option 1"),
 "purpose", [("2", "Society does value them."), ("3", "‘Consistently overlooked’ overstates."), ("4", "He was invited once.")])
P.rc(14, "V4", "Detail", "4", "Medium",
 "Which paradox isn’t in the passage?",
 steps(("Choosing", p("The passage never says his credibility is undermined: option 4 adds a judgement of its own."))) + final("Option 4"),
 "except", [("1", "Keynote despite never speaking on education."), ("2", "Conferences only at certain institutions."), ("3", "Only one piece in forty years.")])
P.rc(15, "V4", "Inference_Except", "3", "Easy",
 "He blames broader changes, not teachers.",
 steps(("The line", ev(3, "if historians are in trouble, it is most likely due to broader changes in higher education")), ("Choosing", p("‘Solely the teachers’ contradicts this: option 3."))) + final("Option 3"),
 "except", [("1", "His scepticism."), ("2", "Broader changes."), ("4", "Students’ post-graduation worries.")])

P.va(17, pj(17), [], "TITA", "2134", "Para_Jumble", "Easy",
 "Leak, effect, blame, ‘Yet’ not new.",
 steps(("Order", p("2 the leak and lost credibility. 1 students must sit again. 3 the ministry failed. 4 ‘Yet’ leaks aren’t new."))) + final("2134"),
 "pj", [("2", "Opens."), ("1", "Impact."), ("3", "Blame."), ("4", "“Yet”.")], why_title="Why each sentence goes where it does")
P.va(18, pj(18), [], "TITA", "2314", "Para_Jumble", "Medium",
 "Metaphor, satisfaction, data, GST.",
 steps(("Order", p("2 turning a big ship is hard. 3 so the reversal satisfies policymakers. 1 the data: growth back to 6.3%. 4 it coincided with GST."))) + final("2314"),
 "pj", [("2", "Opens."), ("3", "“So”."), ("1", "The data."), ("4", "Further point.")], why_title="Why each sentence goes where it does")
P.va(19, summ(19), V[19]["opts"], "MCQ", "1", "Summary", "Easy",
 "A method to isolate turbulence.",
 steps(("Choosing", p("Option 1 says what was achieved and why it matters, without overclaiming."))) + final("Option 1"),
 "summary", [("2", "‘Thorough understanding’ overclaims."), ("3", "Takes the coffee image literally."), ("4", "‘Demystified holistically’ overclaims.")])
P.va(20, ms(20), MSO, "MCQ", "4", "Missing_Sentence", "Easy",
 "The sum of all the complaints.",
 steps(("Find the spot", p("After casual contracts, pay cuts and unpaid work, the sentence sums up the effect: blank 4."))) + final("Option 4"),
 "missing", [("1", "Before the problems."), ("2", "Mid-list."), ("3", "Mid-list.")])
P.va(21, pj(21), [], "TITA", "3412", "Para_Jumble", "Medium",
 "Claim, news, background, petition detail.",
 steps(("Order", p("3 a law against torture is needed. 4 the government told the court it is considering it. 1 the court had sought its response to a petition. 2 the petition also wanted a standalone law."))) + final("3412"),
 "pj", [("3", "Opens."), ("4", "News."), ("1", "Background."), ("2", "Petition detail.")], why_title="Why each sentence goes where it does")
P.va(22, summ(22), V[22]["opts"], "MCQ", "2", "Summary", "Easy",
 "Superstars move economies.",
 steps(("Choosing", p("Option 2 gives the point; the songs are just the hook."))) + final("Option 2"),
 "summary", [("1", "The hook, not the point."), ("3", "‘Time immemorial’ is invented."), ("4", "One detail.")])
P.va(23, ms(23), MSO, "MCQ", "3", "Missing_Sentence", "Easy",
 "‘But… taking it further’ follows the voucher.",
 steps(("Find the spot", p("After accepting a voucher, he explains why he stopped pursuing it: blank 3."))) + final("Option 3"),
 "missing", [("1", "Before the incident."), ("2", "Before he pursued it."), ("4", "After the closing reflection.")])
P.va(24, summ(24), V[24]["opts"], "MCQ", "4", "Summary", "Easy",
 "Waste heat, separate from greenhouse gases.",
 steps(("Choosing", p("Option 4 keeps the cause (waste heat from all energy use) and the separation from carbon."))) + final("Option 4"),
 "summary", [("1", "‘Solely’ consumption, not waste heat."), ("2", "Invents a 2050 prediction."), ("3", "Says AI will fix it.")])
