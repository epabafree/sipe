# -*- coding: utf-8 -*-
# Cope Launcher PC 4 (2023): VARC (24 of 24). DILR and QA: clpc04_dilr.py, clpc04_qa.py.
from fmt import steps, final, trap, ev, why, table, p
from paperlib import Mock
from clclib import MSO
import clclib

P = Mock(4, "clpc04.json", series=9001)
P.passage("V1", "Passage 1 — Ant pupae that make sound", "Science_and_Technology")
P.passage("V2", "Passage 2 — Approaches to social explanation", "Philosophy_and_Psychology")
P.passage("V3", "Passage 3 — The Copernicus Complex", "Science_and_Technology")
P.passage("V4", "Passage 4 — Music and language", "Arts_and_Literature")
V = P.Q["VARC"]
pj = lambda n: clclib.pj(P, n)
ms = lambda n: clclib.ms(P, n)
summ = lambda n: clclib.summ(P, n)

# ---------------- Passage 1 (Q1–4) ----------------
P.rc(1, "V1", "Inference_Except", "2", "Easy",
 "The researchers haven’t decoded the signals yet.",
 steps(("The line", ev(4, "While the researchers have yet to decode everything that the ants are communicating through sound")),
       ("Choosing", p("Saying humans are close to understanding insect vocabulary goes against this: option 2."))) + final("Option 2"),
 "except",
 [("1", "Pupae make a simpler version of the adult sound."), ("3", "Sound and chemicals combine."), ("4", "Muted pupae were ignored, not rescued.")])

P.rc(2, "V1", "Inference", "1", "Medium",
 "What do the sounds carry, according to the lead author?",
 steps(("The line", ev(4, "the sounds they make rescue them by signalling their social status")),
       ("Choosing", p("The sounds carry social status, so the researchers would reject the idea that they are free of social meaning: option 1."))) + final("Option 1"),
 "inference",
 [("2", "They describe combined chemical and sound signals."), ("3", "Adults use sound as an emergency beacon."), ("4", "Pheromones are part of it.")])

P.rc(3, "V1", "Inference_Except", "4", "Easy",
 "How does DeVries describe ant societies?",
 steps(("The line", ev(5, "Ants live in these enormously sophisticated societies")),
       ("Choosing", p("‘Crude’ is the opposite: option 4."))) + final("Option 4"),
 "except",
 [("1", "Mature pupae call for help."), ("2", "Pheromones mark social status."), ("3", "Only mature pupae can make sound.")])

P.rc(4, "V1", "Main_Idea", "1", "Easy",
 "Who, what, and the contrast.",
 steps(("Choosing", p("Mature pupae, pheromones versus acoustics, and communication: option 1 names every key element."))) + final("Option 1"),
 "inference",
 [("2", "Too general."), ("3", "Misses pheromones and acoustics."), ("4", "Misses the subject.")])

# ---------------- Passage 2 (Q5–8) ----------------
P.rc(5, "V2", "Structure", "1", "Medium",
 "First: explanation is a challenge. Last: it is complex and still debated.",
 steps(("Choosing", p("The last paragraph sums up the complexity and the continuing debate, giving context to the challenge set out at the start: option 1."))) + final("Option 1"),
 "purpose",
 [("2", "The first paragraph says many think social explanations differ from natural ones."), ("3", "Nothing ‘definitive’."), ("4", "Quantitative methods aren’t mentioned.")])

P.rc(6, "V2", "Application", "4", "Medium",
 "A causal mechanism is a process that produces an effect.",
 steps(("Choosing", p("Options 1–3 trace a cause producing an effect (education → mobility, bonuses → productivity, images → dissatisfaction). Option 4 only looks for a link between two things, with no mechanism."))) + final("Option 4"),
 "except",
 [("1", "Policy → access → mobility."), ("2", "Incentive → productivity."), ("3", "Exposure → dissatisfaction.")])

P.rc(7, "V2", "Detail", "3", "Medium",
 "Which criticism do both share?",
 steps(("The lines", p("Interpretive: ‘lack of empirical rigour and potential for subjectivity’. Narrative: ‘overly subjective’.")),
       ("Choosing", p("Subjectivity is the shared criticism: option 3."))) + final("Option 3"),
 "except",
 [("1", "Aimed at the structural approach."), ("2", "Describes narrative’s strengths."), ("4", "Neither is said to depend on one framework.")])

P.rc(8, "V2", "Inference_Except", "4", "Hard",
 "Which view does the passage not attribute to anyone?",
 steps(("The line", ev(4, "social explanations must be evaluated in terms of their explanatory power, coherence, and testability, rather than being tied to specific theoretical frameworks")),
       ("Choosing", p("Nobody argues that theoretical foundations block progress: option 4 can’t be inferred."))) + final("Option 4"),
 "except",
 [("1", "Interpretive and narrative views."), ("2", "Coherence is a criterion."), ("3", "The critics’ fragmentation point.")])

# ---------------- Passage 3 (Q9–12) ----------------
P.rc(9, "V3", "Inference_Except", "4", "Medium",
 "Which idea has nothing behind it?",
 steps(("Choosing", p("The passage discusses oxygen and water, time possibly being an illusion, and limits that are ‘not just theoretical’. Nothing says our idea of time ignores posterity: option 4."))) + final("Option 4"),
 "except",
 [("1", "Oxygen as a need."), ("2", "‘Time may be an illusion’."), ("3", "‘Not just theoretical. They have practical implications’.")])

P.rc(10, "V3", "Inference_Except", "2", "Medium",
 "The Complex says we are not the norm.",
 steps(("Choosing", p("It suggests humans aren’t the pinnacle, our assumptions are open, and the universe exceeds our terms. Nothing praises how ‘standard’ life has evolved: option 2."))) + final("Option 2"),
 "except",
 [("1", "‘Not the pinnacle of cosmic evolution’."), ("3", "Our assumptions may hold us back."), ("4", "Explore the universe ‘on its own terms’.")])

P.rc(11, "V3", "Inference", "3", "Easy",
 "Habitability defined by our needs.",
 steps(("The line", ev(2, "Our assumptions about habitability could be holding us back from discovering truly alien forms of life")),
       ("Choosing", p("Option 3."))) + final("Option 3"),
 "inference",
 [("1", "‘Only’ is unsupported."), ("2", "‘More advanced’ is unsupported."), ("4", "Opposite of the passage.")])

P.rc(12, "V3", "Paraphrase", "2", "Easy",
 "Embrace complexity → wider understanding.",
 steps(("Choosing", p("Welcoming the universe’s intricacy enlarges human understanding: option 2."))) + final("Option 2"),
 "inference",
 [("1", "Future generations aren’t mentioned."), ("3", "‘Most essential goal’ overstates."), ("4", "‘Only’ narrows it.")])

# ---------------- Passage 4 (Q13–16) ----------------
P.rc(13, "V4", "Strengthen", "4", "Medium",
 "Music before language.",
 steps(("Choosing", p("If infants respond to musical structure before they can speak, music plausibly prepared the ground for language: option 4."))) + final("Option 4"),
 "weaken",
 [("1", "Music existed, but not before language."), ("2", "About creativity."), ("3", "About speech sounds, not music before language.")])

P.rc(14, "V4", "Detail", "3", "Hard",
 "Find the claim the passage never makes.",
 steps(("Choosing", p("The passage links music and language through shared parameters (pitch, rhythm, timbre), universality of systems and shared brain processing. Nothing ties either to humans becoming more tolerant and prosocial: option 3."))) + final("Option 3"),
 "except",
 [("1", "Pitch, rhythm, timbre."), ("2", "Both serve social roles."), ("4", "Shared brain processing.")])

P.rc(15, "V4", "Main_Idea", "4", "Easy",
 "Evidence, then ‘still speculation’.",
 steps(("Choosing", p("The penultimate paragraph gives evidence for co-evolution; the last calls it speculation: option 4."))) + final("Option 4"),
 "inference",
 [("1", "Misses the evidence."), ("2", "One detail."), ("3", "No such contrast.")])

P.rc(16, "V4", "Inference", "3", "Medium",
 "‘All cannot be inferred EXCEPT’: find the valid one.",
 steps(("The line", ev(1, "The degree to which music is universal stands in stark contrast to the relative specificity of language")),
       ("Choosing", p("Music isn’t tied to one culture’s grammar or vocabulary: option 3."))) + final("Option 3"),
 "except",
 [("1", "‘Language is a kind of music’ isn’t said."), ("2", "‘Isolated’ distorts ‘a variety of purposes’."), ("4", "Status and legacy aren’t discussed.")])

# ---------------- Verbal ability (Q17–24) ----------------
P.va(17, pj(17), [], "TITA", "3412", "Para_Jumble", "Medium",
 "Forecast, background, typical effect, the report’s context.",
 steps(("Order", p("3 the WMO forecasts soaring temperatures from greenhouse gases and El Niño. 4 explains El Niño and La Niña. 1 their typical effects. 2 when the report was released and why."))) + final("3412"),
 "pj", [("3", "Opens."), ("4", "Background."), ("1", "Typical effects."), ("2", "Report context.")],
 why_title="Why each sentence goes where it does")

P.va(18, pj(18), [], "TITA", "2143", "Para_Jumble", "Medium",
 "Him in the park, his talk, the narrator’s view, the life story.",
 steps(("Order", p("2 birds recognise him. 1 as squirrels came, he talked business. 4 eccentric, but there was method in it. 3 so he told his life story over 30 sessions."))) + final("2143"),
 "pj", [("2", "Introduces him."), ("1", "His talk."), ("4", "The narrator’s judgement."), ("3", "The outcome.")],
 why_title="Why each sentence goes where it does")

P.va(19, summ(19), V[19]["opts"], "MCQ", "1", "Summary", "Easy",
 "Mourning, connection, entanglement, multispecies mourning.",
 steps(("Choosing", p("Option 1 keeps every step: mourning matters now, it connects us to other species, our lives are entangled, so we should practise multispecies mourning."))) + final("Option 1"),
 "summary", [("2", "Drops entanglement."), ("3", "Contradicts the call to practise it."), ("4", "Doubts the author doesn’t raise.")])

P.va(20, ms(20), MSO, "MCQ", "4", "Missing_Sentence", "Easy",
 "Robots get serviced; workers get fired.",
 steps(("Find the spot", p("Right after ‘We are treated worse than the robots’, the sentence explains how; ‘We have to sort it out or get out’ follows."))) + final("Option 4"),
 "missing", [("1", "Before robots come up."), ("2", "Inside the pay complaint."), ("3", "Before the strike and robot comparison.")])

P.va(21, pj(21), [], "TITA", "1432", "Para_Jumble", "Easy",
 "Field, scholar’s claim, before, after.",
 steps(("Order", p("1 historians of sleep. 4 Ekirch: habits changed with industrialisation. 3 before: two-part sleep. 2 after: one consolidated sleep."))) + final("1432"),
 "pj", [("1", "Opens."), ("4", "The claim."), ("3", "Before."), ("2", "After.")],
 why_title="Why each sentence goes where it does")

P.va(22, summ(22), V[22]["opts"], "MCQ", "2", "Summary", "Easy",
 "Strip the ornament: philosophy guides us in a noisy age.",
 steps(("Choosing", p("Under the purple prose, philosophy illuminates existence and keeps the search for knowledge alive amid modern noise: option 2."))) + final("Option 2"),
 "summary", [("1", "Negative; the passage praises philosophy."), ("3", "Negative."), ("4", "Negative.")])

P.va(23, ms(23), MSO, "MCQ", "4", "Missing_Sentence", "Easy",
 "‘It then spreads’ needs a start.",
 steps(("Find the spot", p("After the plaques and tangles, the sentence says where damage begins; ‘It then spreads throughout the organ’ follows."))) + final("Option 4"),
 "missing", [("1", "Before the brain science."), ("2", "Inside the symptoms."), ("3", "Before the plaques.")])

P.va(24, summ(24), V[24]["opts"], "MCQ", "4", "Summary", "Easy",
 "Disruption, breakdowns, long recovery, inequality.",
 steps(("Choosing", p("Option 4 keeps the passage’s grim tone and each element."))) + final("Option 4"),
 "summary", [("1", "Says supply chains were fortified."), ("2", "Says ‘minimal disruption’."), ("3", "Says disparities fell.")])
