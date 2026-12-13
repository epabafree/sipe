# -*- coding: utf-8 -*-
# Cope Launcher PC 3 (2023): VARC (24 of 24). DILR and QA: clpc03_dilr.py, clpc03_qa.py.
from fmt import steps, final, trap, ev, why, table, p
from paperlib import Mock
from clclib import MSO
import clclib

P = Mock(3, "clpc03.json", series=9001)
P.passage("V1", "Passage 1 — Neuro-marketing and data privacy", "Science_and_Technology")
P.passage("V2", "Passage 2 — Schuyler’s Black Empire serials", "Arts_and_Literature")
P.passage("V3", "Passage 3 — Ostriches and misunderstanding", "Philosophy_and_Psychology")
P.passage("V4", "Passage 4 — Must women resist their own oppression?", "Social_Sciences")
V = P.Q["VARC"]
pj = lambda n: clclib.pj(P, n)
ms = lambda n: clclib.ms(P, n)
summ = lambda n: clclib.summ(P, n)

# ---------------- Passage 1 (Q1–4) ----------------
P.rc(1, "V1", "Assumption", "2", "Hard",
 "Why would brain data be a privacy threat?",
 steps(("The line", ev(2, "Companies that collect data on users’ web activity and habits can use this information to identify target demographics for advertising clients and sell access to user information to third-party businesses and researchers")),
       ("Assumption", p("The threat only follows if that selling happens without users really agreeing to it: option 2 is the unstated premise."))) + final("Option 2"),
 "assumption",
 [("1", "The passage assumes VR and AR do track users."), ("3", "‘Only unpleasant’ goes too far."), ("4", "Stated outright, not assumed; and it is about accuracy, not privacy.")])

P.rc(2, "V1", "Detail", "4", "Medium",
 "‘All incorrect EXCEPT’: find the one true statement.",
 steps(("The line", ev(3, "So far, neuro-marketing methods have only been deployed in controlled research environments")),
       ("Choosing", p("Option 4 restates it; the others misstate the passage."))) + final("Option 4"),
 "except",
 [("1", "EEG metrics are ‘less a genuine measure of whether someone is interested’."), ("2", "Nothing about bio-hackers controlling the subconscious."), ("3", "Compatibility is only imagined.")])

P.rc(3, "V1", "Main_Idea", "4", "Easy",
 "Benefits and risks together.",
 steps(("Choosing", p("The passage weighs the promise of neuro-tech control against privacy and ad-misuse risks: option 4."))) + final("Option 4"),
 "inference",
 [("1", "Benefits only."), ("2", "Risks only."), ("3", "Says research created the devices and that they measure ‘comprehensively’.")])

P.rc(4, "V1", "Strengthen", "2", "Medium",
 "What would make brain data valuable to advertisers?",
 steps(("Choosing", p("If EEG can reveal attention to stimuli the user didn’t mean to notice, it gives advertisers new data: option 2 supports the ‘windfall’."))) + final("Option 2"),
 "weaken",
 [("1", "Neutral background."), ("3", "Inconsistency weakens it."), ("4", "Lab-only limits weaken it.")])

# ---------------- Passage 2 (Q5–8) ----------------
P.rc(5, "V2", "Inference", "4", "Medium",
 "‘All inaccurate EXCEPT’: find the safe inference.",
 steps(("The line", ev(1, "organized the “greatest conspiracy in history against White Supremacy” by gathering around him the genius of the Negro world")),
       ("Choosing", p("Gathering and using intellect as a way to fight racism: option 4."))) + final("Option 4"),
 "except",
 [("1", "Predicts real-world triumph."), ("2", "‘Eradicated fanatics’ overstates the fiction."), ("3", "‘Fond of speculating the fall of white people’ is not stated.")])

P.rc(6, "V2", "Inference_Except", "1", "Medium",
 "What does ‘imagine a future’ imply, and not imply?",
 steps(("Choosing", p("The serials inspired imagination; nothing says American society changed drastically: option 1."))) + final("Option 1"),
 "except",
 [("2", "Later Afrofuturism built on them."), ("3", "Jim Crow segregation was real."), ("4", "A vision of a freer world.")])

P.rc(7, "V2", "Inference", "3", "Easy",
 "Two papers fighting over Black genre fiction.",
 steps(("The line", ev(4, "The Baltimore Afro-American, the Courier’s main rival for Black genre fiction")),
       ("Choosing", p("Rival papers point to a competitive field: option 3."))) + final("Option 3"),
 "inference",
 [("1", "He later turned right; his views aren’t summed up as equality."), ("2", "Fascist leaders are named, but not said to rule the world."), ("4", "Not discussed.")])

P.rc(8, "V2", "Main_Idea", "1", "Medium",
 "Genre, inequality, an imagined future, equality.",
 steps(("Choosing", p("The serials are Black genre fiction imagining a future of racial equality against white supremacy: option 1."))) + final("Option 1"),
 "inference",
 [("2", "Fascism is a side comparison."), ("3", "Right-wing politics is a footnote."), ("4", "Misses the fiction and inequality.")])

# ---------------- Passage 3 (Q9–12) ----------------
P.rc(9, "V3", "Inference", "2", "Easy",
 "Science, religion, law, literature.",
 steps(("The line", ev(5, "Human disciplines, including science, religion, law, and literature, are all vulnerable to misunderstandings")),
       ("Choosing", p("Option 2."))) + final("Option 2"),
 "inference",
 [("1", "Not claimed."), ("3", "Not claimed."), ("4", "Science errs too.")])

P.rc(10, "V3", "Main_Idea", "4", "Easy",
 "Othello: misunderstanding kills.",
 steps(("Choosing", p("The paragraph’s point is that misunderstandings can be lethal: terrible consequences, option 4."))) + final("Option 4"),
 "inference",
 [("1", "Genocide isn’t raised."), ("2", "Assassination isn’t raised."), ("3", "War isn’t raised.")])

P.rc(11, "V3", "Weaken", "1", "Medium",
 "The author says entrenched misunderstandings may survive new research.",
 steps(("The line", ev(1, "Despite the potential for new research and analysis to challenge entrenched misunderstandings, they may often be discounted and disregarded")),
       ("Choosing", p("If research always fixed them, that claim fails: option 1."))) + final("Option 1"),
 "weaken",
 [("2", "Stated in the passage."), ("3", "Stated in the passage."), ("4", "Matches ornithology’s findings.")])

P.rc(12, "V3", "Inference", "3", "Easy",
 "The wisdom text got ostriches wrong.",
 steps(("Choosing", p("Its claims about ostriches were disproved: what a wisdom text says may not be reliable. Option 3."))) + final("Option 3"),
 "inference",
 [("1", "‘Always false’."), ("2", "Manipulation isn’t mentioned."), ("4", "Authorship isn’t discussed.")])

# ---------------- Passage 4 (Q13–16) ----------------
P.rc(13, "V4", "Inference_Except", "1", "Medium",
 "The author doesn’t take the blaming side.",
 steps(("The line", ev(5, "Ultimately, it is up to each individual woman to decide whether or not she has an obligation to resist her own oppression")),
       ("Choosing", p("Blaming oppressed women for their misery is a view the author reports but doesn’t adopt: option 1."))) + final("Option 1"),
 "except",
 [("2", "Some call it victim-blaming."), ("3", "The conclusion."), ("4", "All oppose patriarchal oppression.")])

P.rc(14, "V4", "Application", "2", "Medium",
 "Hay: women have enough autonomy, so they are obliged to resist.",
 steps(("Choosing", p("By Hay’s view Lisa should resist being denied equal standing even if she stays home: option 2."))) + final("Option 2"),
 "inference",
 [("1", "Conformity is what Hay rejects."), ("3", "Weighing pros and cons is Cudd’s approach."), ("4", "Hay doesn’t prescribe paid work.")])

P.rc(15, "V4", "Detail", "2", "Medium",
 "Which claim no feminist in the passage makes?",
 steps(("Choosing", p("Nothing says the oppressor becomes less fearful when women prioritise the household: option 2."))) + final("Option 2"),
 "except",
 [("1", "The blaming view."), ("3", "The indoctrination view."), ("4", "Hay’s autonomy view.")])

P.rc(16, "V4", "Main_Idea", "3", "Medium",
 "The conclusion leaves it to each woman.",
 steps(("Choosing", p("Feminists debate women’s oppression and the obligation to resist, and the author ends on each woman’s discretion: option 3."))) + final("Option 3"),
 "inference",
 [("1", "Too general."), ("2", "‘Choices’ misses the conclusion’s discretion."), ("4", "Labour force is just Cudd’s example.")])

# ---------------- Verbal ability (Q17–24) ----------------
P.va(17, pj(17), [], "TITA", "3142", "Para_Jumble", "Easy",
 "Find, notice, translate, significance.",
 steps(("Order", p("3 the comb is found in 2016. 1 it was misidentified, then characters noticed. 4 ‘then’ translated as the oldest sentence. 2 ‘The sentence’ and its importance."))) + final("3142"),
 "pj", [("3", "Opens."), ("1", "The comb examined."), ("4", "“Then” translated."), ("2", "“The sentence”.")],
 why_title="Why each sentence goes where it does")

P.va(18, pj(18), [], "TITA", "1432", "Para_Jumble", "Hard",
 "Controversy, history, ‘However’, the step forward.",
 steps(("Order", p("1 the casting controversy points to wider issues. 4 the industry’s white male history and resistance. 3 ‘However’, audiences want diverse stories. 2 the remake as a step towards inclusion."))) + final("1432"),
 "pj", [("1", "Opens with the case."), ("4", "Background and resistance."), ("3", "“However”."), ("2", "Conclusion.")],
 why_title="Why each sentence goes where it does")

P.va(19, summ(19), V[19]["opts"], "MCQ", "2", "Summary", "Hard",
 "Keep the passage’s comparison the right way round.",
 steps(("What the passage says", "<ol><li>Diseases are hard to tell apart from other conditions, injuries included.</li><li>Defining health is harder still: absence of disease or positive well-being.</li></ol>"),
       ("Choosing", p("Option 2 keeps both points and the right comparison. Option 3 claims diseases and injuries are harder to tell apart than health is to define, which reverses the passage."))) + final("Option 2"),
 "summary", [("1", "Calls telling health from disease the harder task; the passage says defining health is harder than defining disease."), ("3", "Reverses the comparison."), ("4", "‘Rarely possible’ and ‘mainly absence of disease’ distort it.")])

P.va(20, ms(20), MSO, "MCQ", "3", "Missing_Sentence", "Medium",
 "‘However’ against weak moral demands; ‘therefore’ follows.",
 steps(("Find the spot", p("After ‘advocates of the modern view make weaker moral demands’, the sentence adds that civic education is still needed; ‘therefore’ then reduces competence to education."))) + final("Option 3"),
 "missing", [("1", "Inside the classical view."), ("2", "Before the moral-demand point."), ("4", "After the conclusion.")])

P.va(21, pj(21), [], "TITA", "2341", "Para_Jumble", "Easy",
 "General claim, groups, touch, risk.",
 steps(("Order", p("2 transmission depends on social habits. 3 humans live in bonded groups. 4 they bond by touch and shared eating. 1 ‘These behaviours’ raise transmission risk."))) + final("2341"),
 "pj", [("2", "Opens."), ("3", "Social groups."), ("4", "Bonding behaviours."), ("1", "“These behaviours”.")],
 why_title="Why each sentence goes where it does")

P.va(22, summ(22), V[22]["opts"], "MCQ", "3", "Summary", "Easy",
 "The medium is the risk.",
 steps(("Choosing", p("Digital storage decays and becomes obsolete, so today’s records risk being lost: option 3."))) + final("Option 3"),
 "summary", [("1", "Overgeneralises to all historical research."), ("2", "Paper accessibility is a contrast, not the point."), ("4", "One detail.")])

P.va(23, ms(23), MSO, "MCQ", "2", "Missing_Sentence", "Medium",
 "‘It’ = prose, just defined.",
 steps(("Find the spot", p("The sentence describes prose as the language of articulate minds; the next sentence, ‘However, even fully articulate people…’, depends on it: blank 2."))) + final("Option 2"),
 "missing", [("1", "Prose not yet defined."), ("3", "Inside the ordinary-speech point."), ("4", "Inside the rhetoric point.")])

P.va(24, summ(24), V[24]["opts"], "MCQ", "1", "Summary", "Medium",
 "A forecast, and why it matters.",
 steps(("Choosing", p("Option 1 gives the possibility of an extreme El Niño and the danger of catastrophic weather, set against human-caused heating."))) + final("Option 1"),
 "summary", [("2", "Only the 2016 detail."), ("3", "‘Almost surety’ contradicts a 50% chance."), ("4", "‘Imminently’ overstates.")])
