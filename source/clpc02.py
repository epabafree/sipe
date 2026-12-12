# -*- coding: utf-8 -*-
# Cope Launcher PC 2 (2023): VARC (24 of 24). DILR and QA: clpc02_dilr.py, clpc02_qa.py.
from fmt import steps, final, trap, ev, why, table, p
from paperlib import Mock
from clclib import MSO
import clclib

P = Mock(2, "clpc02.json", series=9001)
P.passage("V1", "Passage 1 — The dark side of the Enlightenment", "Philosophy_and_Psychology")
P.passage("V2", "Passage 2 — The Sixth Extinction", "Science_and_Technology")
P.passage("V3", "Passage 3 — The language of class war", "Social_Sciences")
P.passage("V4", "Passage 4 — Anthropology of the undead", "Social_Sciences")
V = P.Q["VARC"]
pj = lambda n: clclib.pj(P, n)
ms = lambda n: clclib.ms(P, n)
summ = lambda n: clclib.summ(P, n)

# ---------------- Passage 1 (Q1–4) ----------------
P.rc(1, "V1", "Inference", "1", "Medium",
 "The author calls the Enlightenment a failure that became dogma and an instrument of power.",
 steps(("The line", ev(3, "It was a failure because it became a dogma, a faith, a religion. It was a failure because it became an instrument of power")),
       ("Choosing", p("A movement that turned into dogma and domination did not truly free people from belief and injustice: option 1."))) + final("Option 1"),
 "inference",
 [("2", "He says science has limits, not that we should trust it less."), ("3", "He denies that reason perfects us."), ("4", "Nothing calls for myth.")])

P.rc(2, "V1", "Inference_Except", "4", "Hard",
 "Find the one inference the passage supports.",
 steps(("The line", ev(2, "this belief was an illusion, for individuals are not autonomous beings")),
       ("Choosing", p("Believing in reason doesn’t by itself let people shape their own lives: option 4 is valid; the rest are not."))) + final("Option 4"),
 "except",
 [("1", "The Enlightenment itself became a faith."), ("2", "It became an instrument of power."), ("3", "Competition isn’t discussed.")])

P.rc(3, "V1", "Detail", "3", "Medium",
 "Which question has no answer in the text?",
 steps(("Check", p("Opponents (superstition and tyranny), impact on people, and how to treat the Enlightenment (with care, seeing light and dark) are all covered. Science is only said to have limits; nothing says the Enlightenment changed its nature.")),
       ("Choosing", p("Option 3."))) + final("Option 3"),
 "detail",
 [("1", "Implied: superstition and tyranny."), ("2", "Discussed throughout."), ("4", "The closing paragraph.")])

P.rc(4, "V1", "Main_Idea", "4", "Medium",
 "Read the closing sentences.",
 steps(("The line", ev(3, "We must recognize the strengths and weaknesses of the Enlightenment, the good and the bad, the light and the dark")),
       ("Choosing", p("Build a better future by facing its flaws: option 4."))) + final("Option 4"),
 "inference",
 [("1", "Too one-sided: he admits a legacy of hope."), ("2", "Too positive."), ("3", "‘Accolades’ is not the point.")])

# ---------------- Passage 2 (Q5–8) ----------------
P.rc(5, "V2", "Inference", "3", "Easy",
 "What possibility does the hall imply?",
 steps(("The line", ev(3, "the possibility implied by the Hall of Biodiversity—is that we, too, will eventually be undone by our “transformation of the ecological landscape.”")),
       ("Choosing", p("Option 3."))) + final("Option 3"),
 "inference",
 [("1", "Not drawn from the exhibit."), ("2", "‘Hubristic’ is not the exhibit’s point."), ("4", "The opposite view.")])

P.rc(6, "V2", "Application", "1", "Medium",
 "Ingenuity escaping a disaster ingenuity caused.",
 steps(("Examples given", p("Re-engineering the atmosphere, or moving to other planets.")),
       ("Choosing", p("Science making off-world living possible: option 1."))) + final("Option 1"),
 "inference",
 [("2", "Output, not escape from a disaster."), ("3", "Shelters for a few, from war rather than ecological damage."), ("4", "Underwater living wouldn’t escape a planet-wide catastrophe.")])

P.rc(7, "V2", "Inference", "2", "Hard",
 "The extinction will shape life after us.",
 steps(("The line", ev(6, "we are deciding, without quite meaning to, which evolutionary pathways will remain open and which will forever be closed")),
       ("Choosing", p("Life goes on along the paths this extinction leaves open: the destruction also sets what comes next. Option 2 is the only one drawn from the line."))) + final("Option 2"),
 "inference",
 [("1", "Not stated."), ("3", "Not what the line says."), ("4", "The author thinks extinction matters most.")])

P.rc(8, "V2", "Main_Idea", "2", "Medium",
 "A single species driving an extinction.",
 steps(("The thread", p("The Sixth Extinction is caused by humans; the passage weighs what it means for us and, more importantly, for which evolutionary paths stay open.")),
       ("Choosing", p("Option 2."))) + final("Option 2"),
 "inference",
 [("1", "A dead planet is never claimed."), ("3", "Cycles aren’t the focus."), ("4", "Too narrow and too strong.")])

# ---------------- Passage 3 (Q9–12) ----------------
P.rc(9, "V3", "Inference", "3", "Easy",
 "How did Scott read lateness and sabotage?",
 steps(("The line", ev(1, "Scott saw these activities as ways for workers to come to terms with their alienation in the workplace")),
       ("Choosing", p("Option 3: such behaviour may reflect alienation."))) + final("Option 3"),
 "inference",
 [("1", "Scott rejects ‘simply antisocial’."), ("2", "Its standing isn’t discussed."), ("4", "Political stance isn’t claimed.")])

P.rc(10, "V3", "Main_Idea", "2", "Easy",
 "Left and right in paragraph 2.",
 steps(("Choosing", p("The left sees the poor as victims of class war; the right sees redistribution as class envy; the left replies that the right wages class war: a basic disagreement. Option 2."))) + final("Option 2"),
 "inference",
 [("1", "Only the left’s side."), ("3", "They disagree."), ("4", "Reverses the right’s view.")])

P.rc(11, "V3", "Strengthen", "1", "Easy",
 "What does the right say causes poverty?",
 steps(("The line", ev(2, "the causes of poverty are seen as the result of the personal failings of the poor rather than the operation of structural forces")),
       ("Choosing", p("Option 1."))) + final("Option 1"),
 "weaken",
 [("2", "Administration of rights isn’t raised."), ("3", "Defending the status quo is the right’s position, not a call to analyse it."), ("4", "‘Utopian’ is not their claim.")])

P.rc(12, "V3", "Inference_Except", "4", "Medium",
 "Watch for ‘all’.",
 steps(("The line", ev(2, "the less powerful should organize themselves to improve their position")),
       ("Choosing", p("The left asks the less powerful to organize, not all people: option 4 can’t be inferred."))) + final("Option 4"),
 "except",
 [("1", "Elections or violent conflict."), ("2", "Revolutionary situations."), ("3", "Workers ‘wrest some control’ from employers.")])

# ---------------- Passage 4 (Q13–16) ----------------
P.rc(13, "V4", "Main_Idea", "1", "Medium",
 "Pick the list that tracks every paragraph.",
 steps(("Paragraphs", p("Concept of the undead; why malevolent undead are needed; anthropological subfields; physical anthropology; archaeology and skeletal trauma.")),
       ("Choosing", p("Option 1 follows that order."))) + final("Option 1"),
 "inference",
 [("2", "Leaves out the opening concept and physical anthropology."), ("3", "Vampire worship isn’t discussed."), ("4", "Misses the malevolent undead and linguistic terms.")])

P.rc(14, "V4", "Inference_Except", "3", "Medium",
 "What does the passage say benign undead depend on?",
 steps(("The line", ev(2, "Benign animated ghosts and the tangible animated undead are important only when there is a dichotomous relationship/partnership with the malevolent undead")),
       ("Choosing", p("Option 3 restates it."))) + final("Option 3"),
 "except",
 [("1", "They aren’t called irrelevant."), ("2", "Both benign and malevolent undead help."), ("4", "Blame is the malevolent undead’s job.")])

P.rc(15, "V4", "Inference_Except", "2", "Medium",
 "Paragraph 3 on terms for the undead.",
 steps(("The line", ev(3, "Often, the terms by which undead entities are known in a culture are specific to that culture and its ways of relating to the dead")),
       ("Choosing", p("Option 2."))) + final("Option 2"),
 "except",
 [("1", "‘Never any evidence’ goes beyond the text."), ("3", "‘Unsuccessfully’ isn’t stated."), ("4", "Reverses which are crucial.")])

P.rc(16, "V4", "Weaken_Except", "4", "Medium",
 "Physical anthropologists study decay; archaeologists study trauma to remains.",
 steps(("Supports", p("Bones used to ward off a return, decomposition fuelling vampire beliefs, and decapitation to stop revenants all fit their findings.")),
       ("Choosing", p("Dress, music and worship have nothing to do with remains: option 4."))) + final("Option 4"),
 "except",
 [("1", "Bones and warding off the undead."), ("2", "Decomposition."), ("3", "Perimortem decapitation.")])

# ---------------- Verbal ability (Q17–24) ----------------
P.va(17, pj(17), [], "TITA", "2413", "Para_Jumble", "Medium",
 "Define the cortex, its role, damage, the precise cause.",
 steps(("Order", p("2 defines the primary olfactory cortex. 4 ‘This area’ processes odours. 1 resection causes smell deficits. 3 ‘The impairment’ is traced to the area around the amygdala."))) + final("2413"),
 "pj", [("2", "Opens."), ("4", "“This area”."), ("1", "Deficits."), ("3", "“The impairment”.")],
 why_title="Why each sentence goes where it does")

P.va(18, pj(18), [], "TITA", "3214", "Para_Jumble", "Medium",
 "Challenges, decisions, contracts, ‘However’.",
 steps(("Order", p("3 sets out the challenges of ageing. 2 lists the decisions they force. 1 sums up: new intergenerational contracts are needed. 4 ‘However’ reframes ageing as an achievement to be managed."))) + final("3214"),
 "pj", [("3", "Opens."), ("2", "The decisions."), ("1", "Their upshot."), ("4", "“However” closes.")],
 why_title="Why each sentence goes where it does")

P.va(19, summ(19), V[19]["opts"], "MCQ", "1", "Summary", "Easy",
 "The new finding is the point.",
 steps(("What the passage says", "<ol><li>The Neolithic flowering has long puzzled scholars.</li><li>New finds show it was a slow slog with stagnation, leading to a golden age that was less golden than thought.</li></ol>"),
       ("Choosing", p("Option 1."))) + final("Option 1"),
 "summary", [("2", "Calls it rapid."), ("3", "Misses the new finding."), ("4", "Calls it rapid innovation.")])

P.va(20, ms(20), MSO, "MCQ", "1", "Missing_Sentence", "Medium",
 "The sentence sets up the question that follows.",
 steps(("Find the spot", p("Saying archaeology is the only tool left leads straight into ‘How is cannibalism recognized in the archaeological record?’: blank 1."))) + final("Option 1"),
 "missing", [("2", "Breaks question and answer."), ("3", "Inside the faunal method."), ("4", "Before the conclusion, too late.")])

P.va(21, pj(21), [], "TITA", "4123", "Para_Jumble", "Medium",
 "Optimum, trade-off, need outage costs, problem.",
 steps(("Order", p("4 states the optimum minimises reserve plus outage cost. 1 explains the trade-off. 2 finding it needs outage costs. 3 ‘This is problematic’."))) + final("4123"),
 "pj", [("4", "Opens."), ("1", "Trade-off."), ("2", "Outage costs needed."), ("3", "“This”.")],
 why_title="Why each sentence goes where it does")

P.va(22, summ(22), V[22]["opts"], "MCQ", "4", "Summary", "Medium",
 "The author’s position is the closing call to limit use.",
 steps(("What the passage says", "<ol><li>Social media use has soared.</li><li>Excessive use can lead to addiction, depression and anxiety.</li><li>We should be aware and limit our use.</li></ol>"),
       ("Choosing", p("Option 4 keeps the benefit, the risk of excessive use and the need to watch our time."))) + final("Option 4"),
 "summary", [("1", "‘Excellent tool’ is added; no call to limit use."), ("2", "Says rising use has caused more mental illness and drops the advice."), ("3", "The opposite of the passage.")])

P.va(23, ms(23), MSO, "MCQ", "2", "Missing_Sentence", "Medium",
 "What does ‘the new, redefined scenario’ refer back to?",
 steps(("Find the spot", p("After the constraints are listed, the sentence on a ‘kernel’ fleshed out with creative redesign explains where a ‘new, redefined scenario’ comes from: blank 2."))) + final("Option 2"),
 "missing", [("1", "Before the constraints."), ("3", "Splits testing from walkthrough."), ("4", "Too late.")])

P.va(24, summ(24), V[24]["opts"], "MCQ", "4", "Summary", "Medium",
 "Benefits, costs, advice.",
 steps(("What the passage says", "<ol><li>Remote gig work has benefits.</li><li>It hurts mental health and development.</li><li>So remote workers should look after themselves and seek development.</li></ol>"),
       ("Choosing", p("Option 4."))) + final("Option 4"),
 "summary", [("1", "Drops the advice and development."), ("2", "Drops mental health."), ("3", "Drops the advice.")])
