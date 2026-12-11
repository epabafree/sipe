# -*- coding: utf-8 -*-
# XAT 2023: Verbal & Logical Ability (Q1–26).
from fmt import steps, final, p
from x2023 import X
from xatlib import lst, nlst

RC = p("Answer from what the passage says. Eliminate options that overstate (‘all’, ‘only’, ‘always’), bring in ideas the passage never raises, or swap cause and effect.")
GRAM = p("Check fixed prepositions (accused of, good at, married to, begin at), verbs that take no preposition (enter a building, discuss a topic), and phrasal uses that are idiomatic (enter into a discussion).")
PJ = p("Find the opening sentence, then chain by links: pronouns, time words, and phrases that need something before them.")
CR = p("Pin down the exact claim, then pick the option that follows from it without new assumptions.")
DIR3 = "Read the following passage and answer the THREE questions that follow."
def fin(a): return final(f"Option {'ABCDE'.index(a) + 1}")

X.q(1, "C", ["LR::Critical_Reasoning"], "Medium", "The policy is unpopular with at least one group.",
 steps(("Logic", p("If it is popular with the management, it must be unpopular with workers, and then we should adopt a new policy."))) + fin("C"),
 [("1", "Not stated."), ("2", "Adds a condition."), ("4", "Adds a condition."), ("5", "If popular with workers, it is unpopular with management: modify, not replace.")],
 q=lst(X.text(1)), concept=CR)
X.q(2, "B", ["VA::Para_Jumble"], "Medium", "1 opens; 3 and 4 describe the awakening.",
 steps(("Order", p("1: not sure when I first became aware. 3: gradually I became aware of a looming event. 4: a progressive awakening. 5: the black-hole image of the Singularity. 2: half a century of trying to understand upheaval."))) + fin("B"),
 [("1", "3 can’t precede 1."), ("3", "4 can’t open."), ("4", "Breaks the 3–4 link."), ("5", "4 can’t open.")], q=nlst(X.text(2)), concept=PJ)
X.q(3, "A", ["LR::Critical_Reasoning"], "Medium", "Online courses, health sites, dispute resolution, robots, consulting firms with nurses.",
 steps(("Pattern", p("Each example shows a new kind of organisation doing what professionals used to do."))) + fin("A"),
 [("2", "Many examples aren’t automation."), ("3", "Deloitte and Accenture hire professionals."), ("4", "Old firms like Deloitte thrive."), ("5", "Not about survival tips.")])
X.q(4, "E", ["LR::Critical_Reasoning"], "Medium", "Did actual depression rise?",
 steps(("Weaken", p("If sales of anti-depressants stay flat across years, more searches don’t mean more depression."))) + fin("E"),
 [("1", "About other countries."), ("2", "Strengthens."), ("3", "Explains searches but not depression."), ("4", "About country X.")], concept=CR)
X.q(5, "C", ["VA::Grammar"], "Easy", "Accused of; good at.",
 steps(("Wrong", p("1: ‘accused her employee of stealing’. 5: ‘good at playing the piano’.")), ("Right", p("2, 3 and 4."))) + fin("C"),
 [("1", "2 is correct."), ("2", "4 is correct."), ("4", "Both correct."), ("5", "Both correct.")], q=nlst(X.text(5)), concept=GRAM)
X.q(6, "D", ["VA::Paragraph_Completion"], "Medium", "‘We are rethinking what we are to others.’",
 steps(("Conclusion", p("Technology has changed how this generation relates to others."))) + fin("D"),
 [("1", "Work is not the topic."), ("2", "The pandemic is not mentioned."), ("3", "Too negative."), ("5", "A cliché, not a conclusion.")])
X.q(7, "B", ["VA::Grammar"], "Medium", "Begin at; enter a building; married to.",
 steps(("Wrong", p("1: ‘begin at 2:00 p.m.’ 2: ‘entering the college building’. 5: ‘married to’.")), ("Right", p("3, 4 and 6."))) + fin("B"),
 [("1", "5 is wrong."), ("3", "All wrong."), ("4", "2 and 5 are wrong."), ("5", "1 is wrong.")], q=nlst(X.text(7)), concept=GRAM)
X.q(8, "E", ["VA::Para_Jumble"], "Easy", "‘This long history’ → ‘that year’ → the experiment.",
 steps(("Order", p("1 history; 2 one date, 1953; 3 in that year, Miller and Urey; 4 the result."))) + fin("E"),
 [("1", "4 needs 3."), ("2", "3 needs 2."), ("3", "2 needs 1."), ("4", "3 needs 2.")], concept=PJ)
X.q(9, "B", ["VA::Fill_in_the_Blanks"], "Medium", "Capital and commodity.",
 steps(("Fit", p("Capital did this to social relations; everything reduced to the equality of objects; exchangeable because a commodity; measured by its materiality."))) + fin("B"),
 [("1", "‘Construction’ misfits."), ("3", "‘Useless’ contradicts."), ("4", "‘Randomness’ misfits."), ("5", "‘Justice’ misfits.")])
X.q(10, "A", ["VA::Paragraph_Completion"], "Medium", "Continue the 18% and 6-gigaton projection.",
 steps(("Fit", p("Option 1 extends the scale of the change: revenue and jobs."))) + fin("A"),
 [("2", "A failure story breaks the flow."), ("3", "Technical detail, off the thread."), ("4", "Awareness is off-topic."), ("5", "Looks back, not ahead.")],
 opts=[X.opts(10)[0], "Germany unsuccessfully experimented with trains fuelled by hydrogen.",
       "Hydrogen can be made through reformation, electrolysis, or pyrolysis, comes labelled in different colours from simple green to more complicated turquoise, can be stored as a gas, cryogenic liquid, converted to ammonia or even borane and then finally made useful through a fuel cell, engine, or burner.",
       X.opts(10)[3], X.opts(10)[4]])
X.q(11, "E", ["VA::Grammar"], "Medium", "A list of parallel clauses with a gapped verb.",
 steps(("Choice", p("E uses ‘its’ for a country and joins the list properly with ‘and’."))) + fin("E"),
 [("1", "Fragments."), ("2", "A comma splice with no ‘and’."), ("3", "‘Their’ and no final full stop."), ("4", "‘Their’ for a country.")])
X.q(12, "C", ["LR::Critical_Reasoning"], "Medium", "The same laws, from atoms to consciousness.",
 steps(("Inference", p("‘No additional laws’: the laws at work in an atom and in the universe are the same."))) + fin("C"),
 [("1", "Randomness isn’t said."), ("2", "Opposite."), ("4", "Overstates timescales."), ("5", "Not said.")], concept=CR)

X.group("13-15", "Against interpretation", concept=RC)
X.q(13, "E", ["VA::Reading_Comprehension"], "Hard", "Interpretation is historical, not timeless.",
 steps(("Meaning", p("It revises and transvalues meanings in its own time."))) + fin("E"),
 [("1", "Not about authority."), ("2", "The opposite."), ("3", "The old style only."), ("4", "‘Timeless experts’ contradicts.")],
 q=X.text(13).replace("notfia gesture", "not … a gesture"))
X.q(14, "C", ["VA::Reading_Comprehension"], "Medium", "Interpretation restates a phenomenon by finding a hidden meaning.",
 steps(("Choice", p("Labelling a text blasphemous is a verdict, not a search for its meaning."))) + fin("C"),
 [("1", "Hidden themes."), ("2", "Underlying causes."), ("4", "Critical reading."), ("5", "Marxist reading.")])
X.q(15, "A", ["VA::Reading_Comprehension"], "Easy", "Manifest is on the surface; latent is beneath.",
 steps(("Choice", p("Apparent vs hidden."))) + fin("A"),
 [("2", "Not the distinction."), ("3", "Not the distinction."), ("4", "Reversed."), ("5", "Not a set relation.")])

X.group("16-18", "Why we procrastinate", directions=DIR3, concept=RC)
X.q(16, "D", ["VA::Reading_Comprehension"], "Easy", "The planning fallacy.",
 steps(("Point", p("People underestimate how long a task will take."))) + fin("D"),
 [("1", "Not quite."), ("2", "Not said."), ("3", "Vaguer."), ("5", "Too broad.")])
X.q(17, "C", ["VA::Reading_Comprehension"], "Medium", "Socrates: we act against our interests because we don’t know.",
 steps(("Point", p("Ignorance runs through every view in the passage."))) + fin("C"),
 [("1", "Opposite."), ("2", "‘Linear thinking’ is not said."), ("4", "A definition, not an inference."), ("5", "A definition.")])
X.q(18, "B", ["VA::Reading_Comprehension"], "Medium", "We forget that tomorrow’s temptation will be as strong.",
 steps(("Meaning", p("Memory fails to warn us, so we keep putting things off."))) + fin("B"),
 [("1", "Not about differentiating."), ("3", "Vague."), ("4", "Misreads."), ("5", "About the present pleasure, not memory of it.")])

X.group("19-20", "The slow person left behind", directions="Read the poem and answer the TWO questions that follow.",
 concept=p("Read the images literally first, then ask what the two figures stand for."))
X.q(19, "D", ["VA::Reading_Comprehension"], "Medium", "The successful ‘you’ and the slow self left behind.",
 steps(("Theme", p("The poem sets a person’s present success against the self he left behind."))) + fin("D"),
 [("1", "Rich and poor are images, not the subject."), ("2", "Not friends."), ("3", "Not meaningless."), ("5", "Not celebratory.")])
X.q(20, "D", ["VA::Reading_Comprehension"], "Hard", "The past self lives inside the present’s weather.",
 steps(("Meaning", p("The past self is shaped entirely by the present one: the present contains the past."))) + fin("D"),
 [("1", "He doesn’t haunt; he cares."), ("2", "Not the point."), ("3", "Literal."), ("5", "Reversed.")])

X.group("21-23", "Business as usual and hyper-objects", concept=RC)
X.q(21, "D", ["VA::Reading_Comprehension"], "Medium", "A hyper-object spans time and space beyond our sense of it.",
 steps(("Example", p("A change in Earth’s orbit over centuries is real but impossible to feel."))) + fin("D"),
 [("1", "Seasons are felt."), ("2", "Directly experienced."), ("3", "Directly experienced."), ("5", "A human-scale cause.")])
X.q(22, "A", ["VA::Reading_Comprehension"], "Medium", "Which statement values nature for itself?",
 steps(("Choice", p("Respecting nature for its own intelligence is not human-centric."))) + fin("A"),
 [("2", "Economic use."), ("3", "Oxygen for us."), ("4", "For our descendants."), ("5", "For our crops.")])
X.q(23, "C", ["VA::Reading_Comprehension"], "Medium", "Private property, free markets, unlimited extraction.",
 steps(("All three", p("Patents are private property; free share trading is the free market; a hilltop resort is extraction. The author is critical of all."))) + fin("C"),
 [("1", "2 is also against."), ("2", "1 and 2 too."), ("4", "3 too."), ("5", "1 too.")])

X.group("24-26", "Rewriting the human story", concept=RC)
X.q(24, "D", ["VA::Reading_Comprehension"], "Medium", "Bad stories divide.",
 steps(("Choice", p("Being inclusive is a mark of a good story, not a bad one."))) + fin("D"),
 [("1", "Linked."), ("2", "The old stories."), ("3", "Linked."), ("5", "Goals for ‘some sections’ divide.")])
X.q(25, "A", ["VA::Reading_Comprehension"], "Medium", "A story that unites us as a species.",
 steps(("Choice", p("‘Everyone and I are part of the universe’ unites."))) + fin("A"),
 [("2", "Divisive."), ("3", "A fact, not a uniting story."), ("4", "Hopeless."), ("5", "Stuck in the past.")])
X.q(26, "E", ["VA::Reading_Comprehension"], "Hard", "Brave and unreasonable: not bound by facts, but compelling.",
 steps(("Choice", p("It may not be factually true (3) and must be meaningful for humanity (4)."))) + fin("E"),
 [("1", "Incoherence isn’t asked for."), ("2", "Past glory is the old story."), ("3", "2 is wrong."), ("4", "1 is wrong.")],
 q=nlst(X.text(26)))
