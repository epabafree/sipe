# -*- coding: utf-8 -*-
# Cope Launcher PC 12 (2023): VARC (19 of 24; Q2, Q3, Q6, Q12, Q14 left out). DILR and QA: clpc12_dilr.py, clpc12_qa.py.
from fmt import steps, final, trap, ev, why, table, p
from paperlib import Mock
from clclib import MSO
import clclib

P = Mock(12, "clpc12.json", series=9001)
P.passage("V1", "Passage 1 — Originals and reproductions", "Arts_and_Literature")
P.passage("V2", "Passage 2 — Where the elements came from", "Science_and_Technology")
P.passage("V3", "Passage 3 — Botticelli’s hair", "Arts_and_Literature")
P.passage("V4", "Passage 4 — A review of a book on wealth", "Social_Sciences")
V = P.Q["VARC"]
pj = lambda n: clclib.pj(P, n)
ms = lambda n: clclib.ms(P, n)
summ = lambda n: clclib.summ(P, n)
def Q(n): return V[n]["q"].replace("\n", " ")
def O(n): return [o.replace("\n", " ") for o in V[n]["opts"]]

P.rc(1, "V1", "Main_Idea", "1", "Easy", "The paragraph ends on a doubt.",
 steps(("The line", ev(1, "This procedure raises the question of the comparability of the findings of experimental aesthetics research to the responses of viewers in the presence of original art in a museum")),
       ("Choosing", p("Option 1."))) + final("Option 1"),
 "purpose", [("2", "Opposite."), ("3", "Opposite."), ("4", "Option 1 fits.")], q=Q(1), opts=O(1))
P.rc(4, "V1", "Assumption", "2", "Hard", "Why study originals versus copies at all?",
 steps(("Choosing", p("The author treats the pleasure of art (‘hedonic value’) as worth measuring and calls for more research into it. That it matters is taken for granted, not argued: option 2."))) + final("Option 2"),
 "inference", [("1", "Stated, not assumed."), ("3", "Stated."), ("4", "A finding, partly contradicted.")], q=Q(4), opts=O(4))

P.rc(5, "V2", "Detail", "1", "Medium", "Blue giants fuse; red giants cool.",
 steps(("The lines", ev(2, "silicon, neon, carbon, oxygen and iron are formed by thermonuclear fusion during the short lifetime of these blue giants") + ev(2, "when their surface cools, atoms of oxygen, silicon and metals condense into grains of silicate rock and water")),
       ("Choosing", p("Option 1."))) + final("Option 1"),
 "detail", [("2", "Red giants swell, not collapse."), ("3", "Fusion happens during life; ‘surface increases’ is wrong."), ("4", "Blue giants collapse, not expand.")], q=Q(5), opts=O(5))
P.rc(7, "V2", "Main_Idea", "1", "Medium", "What does the engine do?",
 steps(("The line", ev(3, "each second tens of supernovae burst in the Universe, discharging millions of Earth’s masses of enriched material into space")),
       ("Choosing", p("A natural process producing and spreading enriched material: option 1."))) + final("Option 1"),
 "purpose", [("2", "Whether it suits life is left open."), ("3", "Not about life’s diversity."), ("4", "Overreaches.")], q=Q(7), opts=O(7))
P.rc(8, "V2", "Inference", "4", "Easy", "‘Speculations’ … ‘proposing’.",
 steps(("Choosing", p("The origin is still open; the vacuum is one hypothesis: option 4."))) + final("Option 4"),
 "inference", [("1", "No challenge described."), ("2", "Not recreating anything."), ("3", "Too certain.")], q=Q(8), opts=O(8))

P.rc(9, "V3", "Inference", "3", "Medium", "Which link isn’t drawn?",
 steps(("Choosing", p("Ovid revived reverence for hair in the Renaissance, but the passage doesn’t say he inspired Botticelli: option 3."))) + final("Option 3"),
 "except", [("1", "Beauty versus Church."), ("2", "Aquinas, after Augustine."), ("4", "Savonarola’s warning.")], q=Q(9), opts=O(9))
P.rc(10, "V3", "Detail", "2", "Easy", "What did he do in the 1490s?",
 steps(("The line", ev(4, "Botticelli “refrained from painting fabulous manes, covering hair under thick layers of cloth, or turned them into wavy streaks, as repetitive as they are long.”")),
       ("Choosing", p("Option 2."))) + final("Option 2"),
 "detail", [("1", "Patrons aren’t mentioned."), ("3", "Opposite."), ("4", "No defence mentioned.")], q=Q(10), opts=O(10))
P.rc(11, "V3", "Inference", "4", "Easy", "Find the one supported.",
 steps(("The line", ev(3, "unveiled women and girls at mass were a trap for both “the angels and the priests.”")), ("Choosing", p("Option 4."))) + final("Option 4"),
 "except", [("1", "Lugli describes his judgement, not his allegiance."), ("2", "Lugli describes it, not supports it."), ("3", "Opposite.")], q=Q(11), opts=O(11))

P.rc(13, "V4", "Main_Idea", "1", "Medium", "Three topics in order.",
 steps(("Choosing", p("Malthus vs Smith, industrialisation and inequality, then fear of collapse and acquisitiveness: option 1."))) + final("Option 1"),
 "purpose", [("2", "Resource-based living isn’t an argument."), ("3", "History’s role is minor."), ("4", "Misses the debate.")], q=Q(13), opts=O(13))
P.rc(15, "V4", "Inference", "1", "Medium", "Paragraph 4 says the opposite.",
 steps(("The line", ev(4, "life becomes significantly more intricate and knowledge far more comprehensive when there are metropolises of millions")),
       ("Choosing", p("Option 1 flips this: knowledge isn’t more comprehensive in smaller populations."))) + final("Option 1"),
 "except", [("2", "Stated."), ("3", "‘Harmfully skewed’."), ("4", "Stated.")], q=Q(15), opts=O(15))
P.rc(16, "V4", "Assumption", "4", "Medium", "Avoid absolutes.",
 steps(("Choosing", p("He argues our perception of wealth is skewed by history and norms. That assumes perception can be shaped by them: option 4."))) + final("Option 4"),
 "inference", [("1", "‘Fully eradicated’."), ("2", "‘Solely’."), ("3", "‘Universally’.")], q=Q(16), opts=O(16))

P.va(17, ms(17), MSO, "MCQ", "3", "Missing_Sentence", "Medium", "‘That includes …’ follows control.",
 steps(("Choosing", p("After ‘they should control the interpretation of the past’, the sentence extends that control to how artefacts are shown: blank 3."))) + final("Option 3"),
 "missing", [("1", "Before control is raised."), ("2", "Before ‘source communities’ is explained."), ("4", "After the general point.")])
P.va(18, summ(18), O(18), "MCQ", "1", "Summary", "Hard", "Illusion, projection, purpose.",
 steps(("Choosing", p("Consciousness is an illusion we attribute to ourselves and others, and our urge to do so hints at its evolutionary use: option 1."))) + final("Option 1"),
 "summary", [("2", "Opposite."), ("3", "Not ‘unknowable’."), ("4", "Misses the illusion.")])
P.va(19, ms(19), MSO, "MCQ", "4", "Missing_Sentence", "Medium", "The turn comes after the hype list.",
 steps(("Choosing", p("The paragraph piles up hype — ‘new hopes’, space tourism, super-jets. ‘Yet a moment’s thought…’ turns against it at the end: blank 4."))) + final("Option 4"),
 "missing", [("1", "Mid-enthusiasm."), ("2", "Mid-enthusiasm."), ("3", "The list still follows.")])
P.va(20, summ(20), O(20), "MCQ", "2", "Summary", "Easy", "Shift and consequences.",
 steps(("Choosing", p("Option 2 has the shift and its effects."))) + final("Option 2"),
 "summary", [("1", "Misses consequences."), ("3", "Says ‘more goods’."), ("4", "Containerships aren’t the point.")])
P.va(21, pj(21), [], "TITA", "4132", "Para_Jumble", "Medium", "Lens, dichotomy, halves, question.",
 steps(("Order", p("4 sets the lens; 1 economists’ two categories; 3 what each means; 2 ‘under this dichotomy’, the key question."))) + final("4132"),
 "pj", [("4", "Opens."), ("1", "Dichotomy."), ("3", "Explains it."), ("2", "Question.")], why_title="Why each sentence goes where it does")
P.va(22, pj(22), [], "TITA", "1423", "Para_Jumble", "Easy", "1960s, 1980s, now, accelerant.",
 steps(("Order", p("1 the 1960s; 4 the global 1980s–90s; 2 a third wave now; 3 something speeds it."))) + final("1423"),
 "pj", [("1", "Opens."), ("4", "Second wave."), ("2", "Third wave."), ("3", "“The trend”.")], why_title="Why each sentence goes where it does")
P.va(23, summ(23), O(23), "MCQ", "2", "Summary", "Easy", "The core idea.",
 steps(("Choosing", p("Option 2: position and rewards by skill and effort."))) + final("Option 2"),
 "summary", [("1", "Adds an endorsement."), ("3", "Misses the ideal’s reach."), ("4", "Adds politicians’ preference.")])
P.va(24, pj(24), [], "TITA", "2143", "Para_Jumble", "Medium", "Reason, example, guidance, ‘yet’.",
 steps(("Order", p("2 a reason for touch-scepticism; 1 #MeToo shows it; 4 professionals are told to keep hands off; 3 ‘yet’ studies show touch helps."))) + final("2143"),
 "pj", [("2", "Opens."), ("1", "Example."), ("4", "Professionals."), ("3", "“These professionals”.")], why_title="Why each sentence goes where it does")
