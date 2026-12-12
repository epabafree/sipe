# -*- coding: utf-8 -*-
# Cope Launcher XAT Mock 3: Verbal Ability & Logical Reasoning (Q31–61).
import re
from fmt import steps, final, p
from xcl3 import X

RC = p("Answer from what the passage says. Eliminate options that overstate, bring in ideas the passage never raises, or reverse its logic.")
def fin(a): return final(f"Option {'ABCDE'.index(a) + 1}")
def rom(t):
    t = re.sub(r"\s*\n\n\s*", " ", t)
    t = re.sub(r"\s(?=(?:I|II|III|IV|V)\s?\.\s)", "\n\n", t)
    return re.sub(r"\s(?=(?:Which of the|Which one of))", "\n\n", t)

X.q(31, "D", ["LR::Critical_Reasoning"], "Medium", "A physical thing strained too far → life strained too far, with a bad end.",
 steps(("Parallel", p("An engine racing too fast ↔ life in the fast lane leading to an early death: same strain-to-breaking analogy."))) + fin("D"),
 [("1", "The conclusion is about waste, not strain."), ("2", "Unpredictability, not strain."), ("3", "Both halves are literal."), ("5", "Not an analogy across domains.")])
X.group("32-33", "Varieties of scepticism", directions="Read the passage and answer questions 32 and 33.", concept=RC)
X.q(32, "E", ["VA::Reading_Comprehension"], "Medium", "It defines scepticism and sorts its varieties.",
 steps(("Title", p("‘Understanding Skepticism’ covers both the definition and the classification."))) + fin("E"),
 [("1", "Narrower."), ("2", "Too general."), ("3", "The debate is only mentioned at the end."), ("4", "Only the definition.")])
X.q(33, "D", ["VA::Reading_Comprehension"], "Medium", "Doubt about whether ghosts exist, a specific subject.",
 steps(("Classify", p("About existence (ontological) of a particular kind of entity (local)."))) + fin("D"),
 [("1", "Wrong on both counts."), ("2", "It is about existence, not knowledge."), ("3", "It isn’t radical."), ("5", "D fits.")])
X.q(34, "B", ["VA::Reading_Comprehension"], "Medium", "Irony: describing what never happened is the historian’s job and any cultured man’s privilege.",
 steps(("Inference", p("Inaccurate reporting is the preserve of historians and of men of parts alike."))) + fin("B"),
 [("1", "Too strong."), ("3", "Misreads ‘men of parts’."), ("4", "‘Only’ is too strong."), ("5", "Misreads ‘parts’.")])
X.q(35, "A", ["LR::Critical_Reasoning"], "Hard", "The respect is evidence of the theory’s quality.",
 steps(("Necessary", p("II: lasting respect over centuries signals worth. I is not needed (Kant’s view is illustration); III is about effort, not the argument."))) + fin("A"),
 [("2", "III isn’t needed."), ("3", "I isn’t needed."), ("4", "Neither is needed."), ("5", "Only II.")], q=rom(X.text(35)))
X.q(36, "A", ["LR::Critical_Reasoning"], "Medium", "The sea absorbs man-made CO₂, which ‘delays global warming’.",
 steps(("Agree", p("So man-made CO₂ emissions drive global warming."))) + fin("A"),
 [("2", "Contradicted."), ("3", "Not a trade-off stated as such."), ("4", "Acidity, not warming, threatens reefs."), ("5", "Same error.")])
X.q(37, "C", ["LR::Critical_Reasoning"], "Hard", "Pattern: an expert’s ‘impossible’ overrides direct evidence.",
 steps(("Parallel", p("Amol’s claim rejected because a metaphysics specialist (an expert outside the matter) says it’s impossible: same flawed appeal."))) + fin("C"),
 [("1", "Evidence overrides a claim: sound."), ("2", "Sound."), ("4", "Different structure."), ("5", "A relevant expert: stronger reasoning.")])
X.q(38, "E", ["VA::Analogy"], "Medium", "Money is the very medium of economics.",
 steps(("Closest", p("Elections are to democracy and a constitution to law what money is to economics: the core mechanism."))) + fin("E"),
 [("1", "Ethics is desirable, not constitutive."), ("2", "Only part."), ("3", "Only part."), ("4", "A capital isn’t essential.")])
X.q(39, "B", ["LR::Critical_Reasoning"], "Medium", "A record for holding records.",
 steps(("Problem", p("Anyone trying to beat Victor’s count faces a moving target: the award itself adds to his tally."))) + fin("B"),
 [("1", "It is a record."), ("3", "Countable."), ("4", "Normal for records."), ("5", "C is wrong.")])
X.q(40, "D", ["LR::Critical_Reasoning"], "Easy", "Majority opinion is not proof.",
 steps(("Flaw", p("The reporter rejects the analyst’s view just because most poll respondents disagree."))) + fin("D"),
 [("1", "Not his assumption."), ("2", "No confusion shown."), ("3", "An argument from authority."), ("5", "Not the issue.")])
X.q(41, "D", ["LR::Critical_Reasoning"], "Medium", "Amrita blames reality shows; Bhanu blames other forces.",
 steps(("Disagree", p("Whether the decline in moral values is due to reality shows."))) + fin("D"),
 [("1", "Amrita doesn’t address it."), ("2", "Not argued."), ("3", "Only Bhanu says it."), ("5", "Not argued.")])
X.q(42, "E", ["LR::Critical_Reasoning"], "Medium", "Scientists now intervene at earlier stages.",
 steps(("Assumption", p("Treatment has a better chance early in the disease."))) + fin("E"),
 [("1", "The old focus."), ("2", "Not implied."), ("3", "Not compared."), ("4", "Study, not treatment.")])
X.q(43, "B", ["VA::Reading_Comprehension"], "Hard", "Empiricists attack reason as a source of knowledge.",
 steps(("Approve", p("Knowledge by deduction (pure reason) is suspect."))) + fin("B"),
 [("1", "Intuition is a rationalist source."), ("3", "Innate awareness is rationalist."), ("4", "Not sense experience."), ("5", "D fails.")])
X.group("44-46", "Jung’s archetypes", directions="Read the passage and answer questions 44 to 46.", concept=RC)
X.q(44, "A", ["VA::Reading_Comprehension"], "Hard", "Archetypes are as varied as experience in number; each person fills them in differently.",
 steps(("Not in line", p("‘They are as varied as human experience itself’ only compares the two varieties; the passage never says where the diversity of archetypes comes from."))) + fin("A"),
 [("2", "Implied by the contrast."), ("3", "Stated."), ("4", "Therapeutic use."), ("5", "Uneducated patients knew them.")])
X.q(45, "C", ["VA::Reading_Comprehension"], "Medium", "‘Called forth by appropriate experiences.’", steps(("Inference", p("Certain experiences activate the collective unconscious."))) + fin("C"),
 [("1", "Not causal."), ("2", "Not said."), ("4", "Details differ."), ("5", "Too narrow.")])
X.q(46, "B", ["VA::Reading_Comprehension"], "Easy", "Theory plus therapeutic value.", steps(("Main idea", p("Jung’s theory of archetypes and its relevance."))) + fin("B"),
 [("1", "Narrower."), ("3", "Narrower."), ("4", "Not the focus."), ("5", "Narrower.")])
X.q(47, "D", ["VA::Vocabulary"], "Medium", "pallet (straw bed), palette (paint board), palate (roof of the mouth), pallette (armour plate at the armpit).",
 steps(("Fit", p("sitting on a pallet; put his palette on the ground; scratched the palate; stroked the pallette of the hired suit of armour."))) + fin("D"),
 [("1", "Order wrong."), ("2", "Order wrong."), ("3", "‘pallete’ misspelt."), ("5", "Order wrong.")])
X.q(48, "A", ["VA::Vocabulary"], "Medium", "parson (cleric), altar, indicted (charged), indited (wrote).",
 steps(("Fit", p("The parson preaching at the altar is indicted by the jury, for he indited a blasphemous story."))) + fin("A"),
 [("2", "‘person’, ‘alter’."), ("3", "Last two swapped."), ("4", "‘alter’."), ("5", "Order wrong.")])
X.q(49, "E", ["VA::Vocabulary"], "Medium", "Correct spellings: skilful/skillful, prestidigitation, sleight of hand.",
 steps(("Fit", p("skillful, prestidigitation, sleight of hand, clever."))) + fin("E"),
 [("1", "‘skillfull’."), ("2", "‘slight of hand’."), ("3", "‘skillfull’."), ("4", "‘prestidigitization’.")])
X.q(50, "B", ["VA::Vocabulary"], "Easy", "Badly timed.", steps(("Word", p("inopportune."))) + fin("B"),
 [("1", "Not a word."), ("3", "Ill-omened."), ("4", "Unfavourable."), ("5", "Rude.")])
X.q(51, "C", ["VA::Analogy"], "Medium", "Enslave is a stronger form of enthrall.",
 steps(("Same relation", p("Wealthy is a degree of affluent (near-synonyms of increasing intensity)."))) + fin("C"),
 [("1", "Opposites."), ("2", "Part-whole."), ("4", "Person-goal."), ("5", "Product-maker.")])
X.group("52-54", "Einstein and Tagore on truth", directions="Read the conversation and answer questions 52 to 54.", concept=RC)
X.q(52, "D", ["VA::Reading_Comprehension"], "Medium", "‘I cannot prove… truth is independent of human beings.’",
 steps(("Einstein", p("Truth exists apart from humanity, though this can be neither explained nor proved."))) + fin("D"),
 [("1", "Describes the debate."), ("2", "Tagore’s view."), ("3", "On beauty, which Einstein concedes."), ("5", "Not said.")])
X.q(53, "B", ["VA::Reading_Comprehension"], "Medium", "Einstein agrees about beauty but not truth.",
 steps(("Describe", p("Each holds his view, and one side accepts part of the other’s argument."))) + fin("B"),
 [("1", "Too strong."), ("3", "Not convinced."), ("4", "Partly agrees."), ("5", "Not antagonistic.")])
X.q(54, "B", ["VA::Reading_Comprehension"], "Medium", "‘I cannot prove my conception is right, but that is my religion.’",
 steps(("Meaning", p("A belief held despite being unable to corroborate it."))) + fin("B"),
 [("1", "He is sure."), ("3", "Not said."), ("4", "Not said."), ("5", "Untested.")])
X.q(55, "B", ["VA::Vocabulary"], "Medium", "What finally ruins people? Greed.",
 steps(("Word", p("cupidity (greed)."))) + fin("B"), [("1", "Happy chance."), ("3", "A half share."), ("4", "An idler."), ("5", "Speed.")])
X.group("56-57", "Base and superstructure", directions="Read the passage and answer questions 56 and 57.", concept=RC)
X.q(56, "D", ["VA::Reading_Comprehension"], "Hard", "Relations of production are ‘independent of their will’; the superstructure rises on them.",
 steps(("True", p("The legal and political superstructure doesn’t come from men’s will."))) + fin("D"),
 [("1", "Skips the economic base."), ("2", "Not said."), ("3", "The conflict brings revolution, not the superstructure."), ("5", "Free will contradicts the passage.")])
X.q(57, "D", ["VA::Reading_Comprehension"], "Hard", "A change in the economic base changes the superstructure.",
 steps(("Outcome", p("The superstructure will change."))) + fin("D"),
 [("1", "Outside the passage."), ("2", "Overstated."), ("3", "Reverses the order."), ("5", "Misreads the passage.")])
X.q(58, "D", ["LR::Critical_Reasoning"], "Medium", "Argument: fewer skilled workers → higher wages.",
 steps(("Weaken", p("If skilled jobs have been eliminated, demand fell too, so wages need not rise."))) + fin("D"),
 [("1", "Future, speculative."), ("2", "Irrelevant."), ("3", "Future plan."), ("5", "Irrelevant.")])
X.q(59, "C", ["LR::Critical_Reasoning"], "Medium", "Both branches assume taxable wealth.",
 steps(("Flaw", p("Nobles may lack liquid assets whether they look rich or poor."))) + fin("C"),
 [("1", "Vague."), ("2", "Not a generalisation."), ("4", "No diversion."), ("5", "Too general.")])
X.q(60, "B", ["LR::Critical_Reasoning"], "Easy", "Each unit of A produces less, yet A produces more in total.", steps(("Inference", p("A has more units."))) + fin("B"),
 [("1", "Contradicts."), ("3", "Profit not mentioned."), ("4", "Speculation."), ("5", "Restates.")])
X.q(61, "D", ["LR::Critical_Reasoning"], "Medium", "Ten times the insecticide, double the losses.",
 steps(("Explain", p("Insects grew resistant and crop rotation was abandoned."))) + fin("D"),
 [("1", "Mixed use wouldn’t double losses."), ("2", "Doesn’t explain rising losses."), ("3", "Disease, not insects."), ("5", "C fails.")])
