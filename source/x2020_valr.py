# -*- coding: utf-8 -*-
# XAT 2020: Verbal & Logical Ability (Q1–26).
from fmt import steps, final, p
from x2020 import X
from xatlib import nlst

RC = p("Answer from what the passage says. Eliminate options that overstate (‘all’, ‘only’, ‘always’), bring in ideas the passage never raises, or swap cause and effect.")
GRAM = p("Watch for articles and quantifiers (‘a good knowledge’, ‘the whole of Delhi’), ‘know how to’, ‘had better + bare verb’, and parallel structure after neither/nor.")
PJ = p("Find the sentence that opens the topic, then chain by general → specific and by connectives (‘Thus’).")
CR = p("Pin down the exact claim, then pick the option that follows from it without new assumptions.")
def fin(a): return final(f"Option {'ABCDE'.index(a) + 1}")

X.q(1, "A", ["VA::Fill_in_the_Blanks"], "Easy", "The brain as an atlas for survival.",
 steps(("Fit", p("A map is a metaphor for perception; the brain evolved to be our atlas, a system of routes designed to keep us alive."))) + fin("A"),
 [("2", "‘Progressed’ is weaker than ‘evolved’."), ("3", "‘Connections’ misfits."), ("4", "‘Design … shaped’ repeats oddly."), ("5", "‘Metamorphosed’ is too strong.")])
X.q(2, "E", ["VA::Fill_in_the_Blanks"], "Medium", "Trial and error = arbitrary; chance links = fortuitous.",
 steps(("Fit", p("Historically, medicine has run by trial and error, in other words arbitrarily; there can be entirely fortuitous links between symptoms and treatment."))) + fin("E"),
 [("1", "‘Accidental’ is close but ‘randomly’ weaker."), ("2", "‘Analytically’ contradicts."), ("3", "‘Statistically’ contradicts."), ("4", "‘Logically’ contradicts.")])
X.q(3, "C", ["VA::Grammar"], "Medium", "A good knowledge; the whole of Delhi; know how to.",
 steps(("Wrong", p("1: ‘a good knowledge of German’. 3: ‘The whole of Delhi’. 5: ‘knows how to swim’.")), ("Right", p("2, 4 (acceptable) and 6."))) + fin("C"),
 [("1", "2 and 6 are right."), ("2", "6 is right."), ("4", "6 is right."), ("5", "2 is right.")], q=nlst(X.text(3)), concept=GRAM)
X.q(4, "C", ["VA::Grammar"], "Easy", "‘Had better’ takes the bare verb.",
 steps(("Choice", p("‘You had better tell her everything, or else you will lose a friend.’"))) + fin("C"),
 [("1", "‘told’ is wrong."), ("2", "‘told … would’."), ("4", "Word order."), ("5", "Word order.")], concept=GRAM)

X.group("5-7", "Habituation and pleasure", concept=RC)
X.q(5, "D", ["VA::Reading_Comprehension"], "Medium", "The organ was the loudest sound a peasant ever heard.",
 steps(("View", p("Pleasure comes from what feels extraordinary compared with what we are used to."))) + fin("D"),
 [("1", "Novelty alone isn’t the claim."), ("2", "Not deprivation."), ("3", "Not discovery."), ("5", "Opposite.")])
X.q(6, "C", ["VA::Reading_Comprehension"], "Hard", "Habituation follows easy, intense repetition.",
 steps(("Answer", p("Experiences that are hard to replicate resist habituation, so their pleasure lasts."))) + fin("C"),
 [("1", "Training isn’t suggested."), ("2", "Not said."), ("4", "Nature isn’t the key."), ("5", "Awareness isn’t enough.")])
X.q(7, "B", ["VA::Reading_Comprehension"], "Medium", "Abundance and habituation leave us unable to feel pleasure.",
 steps(("Meaning", p("We stop feeling pleasure even though sources abound."))) + fin("B"),
 [("1", "Not the emptiness."), ("3", "Yearning is a result."), ("4", "Weariness isn’t it."), ("5", "That is the cause.")])
X.q(8, "A", ["LR::Critical_Reasoning"], "Medium", "Savoury eaters earn more; sweet eaters are morning people.",
 steps(("Inference", p("Among IT professionals, egg-eaters are more likely to earn more than donut-eaters."))) + fin("A"),
 [("2", "Compares with early eaters, not sweet ones."), ("3", "Mixes categories."), ("4", "Not stated."), ("5", "Causation.")], concept=CR)

POEM9 = ("<p>Some say the world will end in fire,<br>Some say in ice.<br>From what I’ve tasted of desire<br>I hold with those who favor fire.<br>"
         "But if it had to perish twice,<br>I think I know enough of hate<br>To say that for destruction ice<br>Is also great<br>And would suffice.</p>")
X.group("9-10", "Fire and ice", context=POEM9, directions="Read the poem below and answer the 2 associated questions:",
 concept=p("Fire stands for desire, ice for hate; both can destroy."))
X.q(9, "A", ["VA::Reading_Comprehension"], "Medium", "Desire is fire.",
 steps(("Agree", p("Unchecked desire (greed) can destroy one’s world."))) + fin("A"),
 [("2", "Self-doubt isn’t there."), ("3", "Both destroy."), ("4", "No contest."), ("5", "Not ambition vs envy.")])
X.q(10, "E", ["VA::Reading_Comprehension"], "Medium", "The poem is about the world ending, through emotions.",
 steps(("Unsuitable", p("‘Emotional destruction of the world’ suggests the world’s emotions are destroyed; the poem is about emotions destroying the world."))) + fin("E"),
 [("1", "Fits."), ("2", "Fits."), ("3", "Fits."), ("4", "Fits.")])
X.q(11, "E", ["LR::Critical_Reasoning"], "Medium", "Study 1: a voice gap. Study 2: workers want new forms of voice.",
 steps(("Relation", p("The first shows the problem exists; the second shows workers want new ways to address it."))) + fin("E"),
 [("1", "Not a definition."), ("2", "‘Intensity’ isn’t measured."), ("3", "Overstates."), ("4", "Misses the problem.")], concept=CR)

X.group("12-14", "Exile as a state of mind", concept=RC)
X.q(12, "C", ["VA::Reading_Comprehension"], "Medium", "Labile = adaptable.",
 steps(("Meaning", p("A self that adapts to new places."))) + fin("C"),
 [("1", "History isn’t the point."), ("2", "Opposite."), ("4", "Too strong."), ("5", "Not quite.")])
X.q(13, "C", ["VA::Reading_Comprehension"], "Medium", "Refugees are ‘more than a pathology’.",
 steps(("Disagree", p("The author says refugees represent a state of mind, not just the violence of our times."))) + fin("C"),
 [("1", "He says this."), ("2", "‘Trite in intellectual circles’."), ("4", "He says this."), ("5", "‘Endemic to modernizing societies’.")])
X.q(14, "D", ["VA::Reading_Comprehension"], "Hard", "Displacement has become normal.",
 steps(("Agree", p("A project proponent would take from the passage that emotional estrangement is not a concern."))) + fin("D"),
 [("1", "Too dismissive."), ("2", "Not from the passage."), ("3", "Not argued."), ("5", "Opposite.")])
X.q(15, "A", ["LR::Critical_Reasoning"], "Easy", "Hawaii: eight days after a full moon.",
 steps(("Conclusion", p("The moon influences sightings."))) + fin("A"),
 [("2", "Not security advisories."), ("3", "‘Sometimes reluctant’."), ("4", "Temperature isn’t mentioned."), ("5", "Not stated.")], concept=CR)
X.q(16, "D", ["LR::Critical_Reasoning"], "Medium", "El Niño sits ‘on top of’ the long-term trend.",
 steps(("Inference", p("The long-term warming trend is separate from El Niño."))) + fin("D"),
 [("1", "Opposite."), ("2", "Not compared."), ("3", "Not said."), ("5", "Not said.")], concept=CR)
X.q(17, "E", ["LR::Critical_Reasoning"], "Medium", "The rallying cry assumes the problems are comparable.",
 steps(("Intent", p("The paragraph implies these problems are harder than the Moon landing."))) + fin("E"),
 [("1", "Not the point."), ("2", "History aside."), ("3", "Overstates."), ("4", "Different angle.")], concept=CR)
X.q(18, "A", ["LR::Critical_Reasoning"], "Medium", "No answer on the economy; insults and fear instead.",
 steps(("Intent", p("An emotional appeal rather than policy."))) + fin("A"),
 [("2", "Too specific."), ("3", "A tactic, not the intent."), ("4", "Describes, not intent."), ("5", "No such argument.")], concept=CR)

X.group("19-21", "Knowledge as a commodity", concept=RC)
X.q(19, "A", ["VA::Reading_Comprehension"], "Medium", "Use-value gives way to exchange-value.",
 steps(("Essence", p("Knowledge will be valued for what it can be sold for, not for itself."))) + fin("A"),
 [("2", "A detail."), ("3", "A detail."), ("4", "‘Exclusively’ overstates."), ("5", "Not quite.")])
X.q(20, "B", ["VA::Reading_Comprehension"], "Hard", "Training of minds (Bildung) becomes obsolete.",
 steps(("Inference", p("Acquiring knowledge no longer has to shape the person."))) + fin("B"),
 [("1", "Not a condition."), ("3", "Not said."), ("4", "Not said."), ("5", "Overstates.")])
X.q(21, "C", ["VA::Reading_Comprehension"], "Hard", "Knowledge separated from the knower.",
 steps(("Agree", p("A manager can learn to display empathy without being empathetic: knowledge without inner change."))) + fin("C"),
 [("1", "Not related."), ("2", "‘Perfectly’ overstates."), ("4", "Not said."), ("5", "‘Zero’ overstates.")])

X.group("22-24", "Pointless jobs", concept=RC)
X.q(22, "D", ["VA::Reading_Comprehension"], "Medium", "His claim: pointless jobs persist despite profit motives.",
 steps(("Weaken", p("If firms with more such jobs are more profitable, the jobs aren’t pointless."))) + fin("D"),
 [("1", "Loyalty may still be pointless."), ("2", "Consistent."), ("3", "Consistent."), ("5", "Irrelevant.")])
X.q(23, "B", ["VA::Reading_Comprehension"], "Medium", "A busy population is convenient for the ruling class.",
 steps(("Inference", p("Keeping people employed for long hours serves the ruling class."))) + fin("B"),
 [("1", "Overstates."), ("3", "‘Right’ vs ‘value’."), ("4", "Not said."), ("5", "Not argued.")])
X.q(24, "E", ["VA::Reading_Comprehension"], "Medium", "Work keeps people occupied.",
 steps(("Principle", p("Order seems to need people busy, however meaningless the work."))) + fin("E"),
 [("1", "Not said."), ("2", "A belief he critiques."), ("3", "Same."), ("4", "Misreads Keynes.")])
X.q(25, "A", ["VA::Para_Jumble"], "Medium", "General claim → reason → physical → psychological → conclusion with ‘Thus’.",
 steps(("Order", p("Q: junk food causes physical and psychological problems. S: it is rich in fat and sugar, low in nutrients. R: physical: deficiency diseases. T: psychological and later illness. P: thus, control it."))) + fin("A"),
 [("2", "R needs S first."), ("3", "T can’t open."), ("4", "T can’t open."), ("5", "R can’t open.")], q=nlst(X.text(25).replace("important\n\nnutrients", "important nutrients")), concept=PJ)
X.q(26, "D", ["VA::Para_Jumble"], "Medium", "Broad → paid promotion → channel → influencers → example.",
 steps(("Order", p("S: political advertising on social media is under-examined. R: campaigns pay platforms. Q: WhatsApp is the main tool. T: influencers spread content. P: Surabhi as an example."))) + fin("D"),
 [("1", "Q before R breaks the flow."), ("2", "S must open."), ("3", "S must open."), ("5", "P can’t open.")], q=nlst(X.text(26)), concept=PJ)
