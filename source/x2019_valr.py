# -*- coding: utf-8 -*-
# XAT 2019: Verbal & Logical Ability (Q1–26).
from fmt import steps, final, p
from x2019 import X
from xatlib import nlst

RC = p("Answer from what the passage says. Eliminate options that overstate (‘all’, ‘only’, ‘always’), bring in ideas the passage never raises, or swap cause and effect.")
PJ = p("Find the opening sentence (usually the one that introduces the subject), then chain by links: ‘the vessels’, ‘thus’, ‘on the other hand’.")
CR = p("Pin down the exact claim, then pick the option that follows from it without new assumptions.")
def fin(a): return final(f"Option {'ABCDE'.index(a) + 1}")

X.q(1, "B", ["VA::Fill_in_the_Blanks"], "Medium", "Contrast with ‘While’; stratification ‘within’ a system; ‘far less’ attention.",
 steps(("Fit", p("‘While the importance of horizontal stratification within higher education is widely acknowledged, far less attention has been paid to horizontal stratification within compulsory schooling.’"))) + fin("B"),
 [("1", "‘too less’ is wrong."), ("3", "‘without’ and ‘further less’."), ("4", "‘far fewer’ for uncountable attention."), ("5", "‘for less’.")])
X.q(2, "E", ["VA::Fill_in_the_Blanks"], "Medium", "Endless futile labour; an image that symbolises; accept it.",
 steps(("Fit", p("A quandary that lasts for eternity; the image symbolises the human condition; we should reconcile ourselves to the absurd."))) + fin("E"),
 [("1", "‘choice’ and ‘option’ misfit."), ("2", "‘choice’ misfits."), ("3", "‘attune’ isn’t reflexive here; ‘surrender’ contradicts bearing it."), ("4", "‘choice’ misfits.")], q=nlst(X.text(2)))
X.q(3, "E", ["VA::Vocabulary"], "Medium", "‘Actual’ risks: real, borne out.",
 steps(("Antonym", p("The opposite of ‘actual’ (real, established) here is ‘unfounded’."))) + fin("E"),
 [("1", "Near-synonym."), ("2", "Not an antonym."), ("3", "Abstract vs concrete is a different contrast."), ("4", "Near-synonym.")],
 q="Study the first sentence and then identify the closest antonym of the highlighted word in the second sentence:\n\nIt’s conventional wisdom that procreation between first cousins is unhealthy. But what are the <b>actual</b> genetic risks?")
X.q(4, "C", ["VA::Fill_in_the_Blanks"], "Medium", "Exams a breeze; enhancing memory; devices that stimulate; a memory prosthesis.",
 steps(("Fit", p("Exams would be a breeze; enhancing memory with techniques that stimulate, supplement or mimic the brain; a memory prosthesis for everyday life."))) + fin("C"),
 [("1", "‘awaken’ misfits."), ("2", "‘routine’ misfits."), ("4", "‘trigger’ is weak; ‘support’ vague."), ("5", "‘exploring’ and ‘simulate’ misfit.")])
X.q(5, "D", ["VA::Para_Jumble"], "Medium", "Discovery → analysis → why cheese → the quote → the implication.",
 steps(("Order", p("2: rhyta found. 1: residue tests show cheese. 3: cheese keeps; milk doesn’t. 5: the farmer spreads food over months. 4: thus, archaeologists must accept early dairying."))) + fin("D"),
 [("1", "3 should explain before 5."), ("2", "4’s ‘thus’ can’t open."), ("3", "4 can’t open."), ("5", "4 can’t open.")], q=nlst(X.text(5)).replace("stored for\n\nmonths", "stored for months"), concept=PJ)
X.q(6, "E", ["VA::Para_Jumble"], "Hard", "Context → demand → ‘on the other hand’ supply → challenge → proposed study.",
 steps(("Order", p("2: regimes shift and spectrum can be managed as a commons. 5: demand has never been so acute. 4: on the other hand, supply is restricted. 3: this poses challenges for managers. 1: an in-depth study will help them."))) + fin("E"),
 [("1", "1 is the conclusion."), ("2", "4 must follow 5."), ("3", "4 can’t open."), ("4", "3 can’t open.")], q=nlst(X.text(6)), concept=PJ)

X.group("7-8", "A crossing on a black lake", directions="Read the poem given below and answer the questions that follow it:",
 concept=p("Read the images (black, cut-paper, valedictory hand, sirens) for the mood they build; then ask what the one bright image does."))
X.q(7, "D", ["VA::Reading_Comprehension"], "Medium", "Black lake, black boat, cut-paper people.",
 steps(("Effect", p("A lifeless lake, a funeral boat, unreal figures: an image of death and unreality."))) + fin("D"),
 [("1", "Too broad."), ("2", "No rebellion."), ("3", "No cycle."), ("5", "Too simple.")])
X.q(8, "C", ["VA::Reading_Comprehension"], "Hard", "Stars appear even amid blackness.",
 steps(("Evaluation", p("Beauty still appears in the dark: a sign of hope."))) + fin("C"),
 [("1", "Wordplay only."), ("2", "Too literal."), ("4", "Incomplete."), ("5", "Not stated.")])

X.group("9-11", "Mood disorders and creative jobs", concept=RC)
X.q(9, "C", ["VA::Reading_Comprehension"], "Hard", "The argument: people with mood disorders drift to flexible, expressive jobs.",
 steps(("Undermine", p("If mood disorders were less common in creative jobs (3), the observed over-representation, the starting point of the argument, would be false.")),
       ("1 and 2", p("Both are consistent with the author."))) + fin("C"),
 [("1", "2 supports."), ("2", "Both support."), ("4", "2 supports."), ("5", "1 and 2 support.")], q=nlst(X.text(9)))
X.q(10, "B", ["VA::Reading_Comprehension"], "Medium", "The author never shows they are more creative.",
 steps(("Except", p("B claims more creativity, which the passage says cannot be concluded."))) + fin("B"),
 [("1", "Flexibility suits them."), ("3", "Stated."), ("4", "Arts > sciences."), ("5", "Abstract < expressive.")])
X.q(11, "B", ["VA::Reading_Comprehension"], "Medium", "The drift explanation assumes they prefer flexible work.",
 steps(("Fallacious", p("If patients preferred rigid, repetitive work, the claim that they drift to flexible creative jobs would fail."))) + fin("B"),
 [("1", "Irrelevant."), ("3", "Irrelevant."), ("4", "Irrelevant."), ("5", "Not the argument.")])

X.group("12-14", "The bias against women’s voices", directions="Read the passage given below and answer the questions that follow it:", concept=RC)
X.q(12, "E", ["VA::Reading_Comprehension"], "Hard", "The passage: the masculine voice is the standard others imitate.",
 steps(("Contrary", p("Men imitating women leaders’ cadence goes against the idea that masculine speech is the norm."))) + fin("E"),
 [("1", "Consistent."), ("2", "Consistent."), ("3", "Consistent."), ("4", "Consistent.")])
X.q(13, "B", ["VA::Reading_Comprehension"], "Medium", "The norms apply to public address.",
 steps(("Choice", p("In a private chat with close colleagues she isn’t performing for the public."))) + fin("B"),
 [("1", "Public-ish."), ("3", "Public."), ("4", "Formal."), ("5", "Public.")])
X.q(14, "E", ["VA::Reading_Comprehension"], "Hard", "The argument rests on control and brevity being valued.",
 steps(("Irrelevant", p("If sharing emotions mattered more than brevity, the masculine standard would no longer hold."))) + fin("E"),
 [("1", "Consistent."), ("2", "Consistent."), ("3", "Consistent."), ("4", "Consistent.")])

X.group("15-17", "The arrogance of the audience", concept=RC)
X.q(15, "B", ["VA::Reading_Comprehension"], "Medium", "Dislike often says more about the viewer.",
 steps(("Response", p("Don’t deny the world of the art to protect your own."))) + fin("B"),
 [("1", "Too harsh."), ("3", "The author faults the audience."), ("4", "Not his view."), ("5", "Sidesteps.")])
X.q(16, "B", ["VA::Reading_Comprehension"], "Easy", "Remove the ‘curtain of protection’.",
 steps(("Prerequisite", p("An open mind, meeting intensity with intensity."))) + fin("B"),
 [("1", "Not required."), ("3", "The obstacle."), ("4", "The obstacle."), ("5", "Not needed.")])
X.q(17, "B", ["VA::Reading_Comprehension"], "Medium", "He says the opposite of what he means.",
 steps(("Tone", p("Mocking the audience’s supposed quick mastery: sarcasm."))) + fin("B"),
 [("1", "Close, but the mockery is pointed."), ("3", "Not neutral."), ("4", "Not exaggeration."), ("5", "Not naive.")])

X.group("18-20", "Elevation", concept=RC)
X.q(18, "C", ["VA::Reading_Comprehension"], "Medium", "‘Inevitably purge us of evil’ is not claimed.",
 steps(("False", p("The passage notes envy can follow; nothing says such reactions inevitably purge evil."))) + fin("C"),
 [("1", "Elevated language moves (‘transports’) people, which the passage presents as stronger than persuasion."), ("2", "Stated."), ("4", "Debatable, since the passage pairs disgust with elevation, but C is the clear falsehood."), ("5", "Broadly stated.")])
X.q(19, "D", ["VA::Reading_Comprehension"], "Medium", "Disgust separates groups.",
 steps(("Reason", p("It creates an ‘us vs them’ divide rather than lifting us beyond the self."))) + fin("D"),
 [("1", "Not a reason."), ("2", "Wrong."), ("3", "That is awe."), ("5", "Not said.")])
X.q(20, "E", ["VA::Reading_Comprehension"], "Easy", "Elevation is self-transcending.",
 steps(("Function", p("It lifts us to a higher plane."))) + fin("E"),
 [("1", "Not said."), ("2", "Too narrow."), ("3", "Not said."), ("4", "Not enforcement.")])

X.q(21, "B", ["LR::Critical_Reasoning"], "Easy", "Which has no logical fallacy?",
 steps(("B", p("Reducing risk often costs something: a reasonable statement.")), ("Others", p("A appeals to fear; C assumes from practice; D appeals to the educated; E appeals to popularity."))) + fin("B"),
 [("1", "Appeal to fear."), ("3", "False cause."), ("4", "Appeal to authority."), ("5", "Popularity.")])
X.q(22, "D", ["VA::Analogy"], "Medium", "An editor’s job is emendation.",
 steps(("Relation", p("A role and its typical act. An usher shows people to seats; illumination isn’t his act."))) + fin("D"),
 [("1", "A judge issues injunctions."), ("2", "A doctor examines."), ("3", "A coach disciplines."), ("5", "A saint renounces.")])
X.q(23, "A", ["LR::Critical_Reasoning"], "Medium", "Goats prefer happy faces.",
 steps(("True", p("They are drawn to smiling people, implying the goats are happy with them; the other options go beyond the study."))) + fin("A"),
 [("2", "Fear isn’t stated."), ("3", "Not tested."), ("4", "Sadness isn’t stated."), ("5", "Not stated.")], concept=CR)
X.q(24, "A", ["LR::Critical_Reasoning"], "Medium", "Blinding removes bias; it doesn’t change the response.",
 steps(("Wrong answer", p("Double-blinding doesn’t increase the drug’s response."))) + fin("A"),
 [("2", "Correct reason."), ("3", "Correct."), ("4", "Correct."), ("5", "Correct.")], concept=CR)
X.q(25, "D", ["LR::Critical_Reasoning"], "Medium", "They are returning to places they once occupied.",
 steps(("Explanation", p("A memory of traditional grounds explains returning to old habitats."))) + fin("D"),
 [("1", "Seasonal moves don’t explain ‘returning’."), ("2", "Opposite."), ("3", "Birthplace isn’t the point."), ("5", "Opposite.")], concept=CR)
X.q(26, "C", ["LR::Critical_Reasoning"], "Hard", "Which assumption is not needed?",
 steps(("C", p("The author argues exploitation, not that racism justifies it."))) + fin("C"),
 [("1", "Assumed."), ("2", "Assumed."), ("4", "Implied by the scene."), ("5", "Implied.")], concept=CR,
 q=X.text(26).replace("Study the text given below and answer the question that follows it:\n\n", ""))
