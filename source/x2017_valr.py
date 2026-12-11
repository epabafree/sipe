# -*- coding: utf-8 -*-
# XAT 2017: Verbal & Logical Ability (Q1–24).
from fmt import steps, final, p
from x2017 import X
from xatlib import nlst

RC = p("Answer from what the passage says. Eliminate options that overstate (‘all’, ‘only’, ‘always’), bring in ideas the passage never raises, or swap cause and effect.")
PJ = p("Find the opening sentence (the one that introduces the subject), then chain by repeated words (‘Here’, ‘In other words’).")
CR = p("Pin down the exact claim, then pick the option that follows from it without new assumptions.")
DIR = "Read the passage and answer the questions that follow."
def fin(a): return final(f"Option {'ABCDE'.index(a) + 1}")

X.q(1, "B", ["LR::Critical_Reasoning"], "Medium", "Data first, then what it means for the RBI.",
 steps(("Relation", p("The first gives inflation figures; the second applies them to the RBI’s obligation."))) + fin("B"),
 [("1", "Not cause and effect."), ("3", "Not an illustration."), ("4", "No inefficiency is implied."), ("5", "No remedy.")])
X.q(2, "E", ["VA::Reading_Comprehension"], "Medium", "Warmth and steam in ‘the beloved house of my father, my mother’.",
 steps(("Feeling", p("The house felt special because of her parents’ love."))) + fin("E"),
 [("1", "Setting isn’t described."), ("2", "Status isn’t the point."), ("3", "Literal climate."), ("4", "Too literal.")])
X.q(3, "B", ["VA::Para_Jumble"], "Medium", "Introduce the Caucasus, then ‘Here … Here … Here’.",
 steps(("Order", p("2 names the Caucasus; 3 describes it (‘Here’); 1 places it; 4 and 5 add the colonial history and Islam."))) + fin("B"),
 [("1", "1 needs the Caucasus named."), ("3", "4 before 3 breaks description."), ("4", "3 can’t open."), ("5", "4 can’t open.")], q=nlst(X.text(3)), concept=PJ)
X.q(4, "B", ["VA::Para_Jumble"], "Medium", "Claim → example question → ‘In other words’ → answer.",
 steps(("Order", p("1 the table explains behaviour; 4 asks why fluorine and neon differ; 3 generalises the question; 2 answers it."))) + fin("B"),
 [("1", "2 answers before the questions."), ("3", "3 needs 4."), ("4", "3 can’t open."), ("5", "4 can’t open.")], q=nlst(X.text(4)), concept=PJ)
X.q(5, "C", ["VA::Fill_in_the_Blanks"], "Medium", "Critics still feel the need to justify liking popular films.",
 steps(("Fit", p("The change may be overstated; critics rationalise their penchant for action movies, revealing their investment in the old hierarchy."))) + fin("C"),
 [("1", "‘Unproductive’ misfits."), ("2", "‘Not appreciated’ and ‘exposure to’ misfit."), ("4", "‘Penchant for’ in blank 1 misfits."), ("5", "Order wrong.")], q=nlst(X.text(5)))
X.q(6, "A", ["VA::Grammar"], "Easy", "Parallel structure after ‘not only … but also’.",
 steps(("Choice", p("‘is not only the best … but also provides …’: both halves are verb phrases."))) + fin("A"),
 [("2", "Breaks parallelism."), ("3", "‘best in job’ is meaningless."), ("4", "Breaks parallelism."), ("5", "Breaks parallelism.")])
X.q(7, "E", ["VA::Reading_Comprehension"], "Medium", "Atoms, seeds, stars, all bound by love.",
 steps(("Spirit", p("An unseen force (love) binds scattered things into order."))) + fin("E"),
 [("1", "Literal."), ("2", "Not the idea."), ("3", "A slogan."), ("4", "Religion isn’t mentioned.")])
X.q(8, "E", ["VA::Grammar"], "Medium", "Each sentence links cause and result correctly.",
 steps(("All correct", p("A semicolon before ‘therefore’, a new sentence, or ‘and, therefore,’ are all correct."))) + fin("E"),
 [("1", "2 and 3 are also correct."), ("2", "1 and 3 too."), ("3", "3 too."), ("4", "1 too.")], q=nlst(X.text(8)))
X.q(9, "E", ["LR::Critical_Reasoning"], "Medium", "The settlement ends uncertainty.",
 steps(("Fair rise", p("If complying with a settlement raises stock prices, the jump is justified."))) + fin("E"),
 [("1", "Rewarding cheating isn’t ‘fair’."), ("2", "Same."), ("3", "Doesn’t explain a rise."), ("4", "Not quite the trigger.")], concept=CR)
X.q(10, "C", ["LR::Critical_Reasoning"], "Medium", "Good land is shrinking; poor land is added.",
 steps(("Inference", p("Moving from the best to less productive regions lowers yield per hectare."))) + fin("C"),
 [("1", "Opposite."), ("2", "Wastage isn’t discussed."), ("4", "Not discussed."), ("5", "Contradicted.")], concept=CR)
X.q(11, "D", ["VA::Analogy"], "Medium", "Macabre is the death-related form of grotesque.",
 steps(("Relation", p("Necromancy is the death-related form of sorcery."))) + fin("D"),
 [("1", "Not the relation."), ("2", "Palaeontology is a branch, not a death-related form."), ("3", "Different events."), ("5", "Thanatology is a science of death, but science isn’t to it as grotesque is to macabre.")])
X.q(12, "C", ["VA::Vocabulary"], "Medium", "‘Affect’ is the verb ‘to influence’; ‘affected’ also means ‘put on’.",
 steps(("Fit", p("affect (the number), affect (the cost), affect (her ability), affected (a Texan accent: put on)."))) + fin("C"),
 [("1", "‘effect’ as a verb means ‘bring about’."), ("2", "Second blank."), ("4", "First blank."), ("5", "First blank.")])

X.group("13-14", "I, Pencil", directions=DIR, concept=RC)
X.q(13, "D", ["VA::Reading_Comprehension"], "Easy", "Wood, lacquer, graphite, an eraser.",
 steps(("Speaker", p("A pencil."))) + fin("D"),
 [("1", "The narrator is an object."), ("2", "No."), ("3", "No."), ("5", "No.")])
X.q(14, "B", ["VA::Reading_Comprehension"], "Medium", "Taken for granted, ‘a mere incident’.",
 steps(("Meaning", p("The arrogance of treating simple things as trivial."))) + fin("B"),
 [("1", "Too narrow."), ("3", "Too narrow."), ("4", "Not it."), ("5", "Close, but misses the arrogance.")])

X.group("15-17", "Endless newbies", directions=DIR, concept=RC)
X.q(15, "C", ["VA::Reading_Comprehension"], "Medium", "‘You may not want to upgrade, but you must.’",
 steps(("Agree", p("Upgrading is now an obligation."))) + fin("C"),
 [("1", "Misstates the law."), ("2", "He says both degrade."), ("4", "Not simple."), ("5", "Opposite: everyone stays a newbie.")])
X.q(16, "A", ["VA::Reading_Comprehension"], "Medium", "Maintenance and constant upgrading.",
 steps(("Quote", p("Keep moving to stay upright."))) + fin("A"),
 [("2", "Change, not effort."), ("3", "Not about personal change."), ("4", "Close but less precise."), ("5", "Passive.")])
X.q(17, "D", ["VA::Reading_Comprehension"], "Medium", "Constant renewal.",
 steps(("Choice", p("Hire new talent and drop the obsolete (3), or retrain regularly (4)."))) + fin("D"),
 [("1", "Lifetime employment ignores renewal."), ("2", "Seniority ignores renewal."), ("3", "Seniority."), ("5", "Includes 1.")], q=nlst(X.text(17)))

P18 = X.G["18-21"]["text"].replace(" According to the Blank Paper view", "\n\nAccording to the Blank Paper view").replace(" Philosophers have not yet made", "\n\nPhilosophers have not yet made")
X.group("18-21", "Is there a human nature?", context=P18, directions=DIR, concept=RC)
X.q(18, "E", ["VA::Reading_Comprehension"], "Medium", "Existentialists: man is what he makes himself.",
 steps(("Belief", p("Judge recent work, not early marks."))) + fin("E"),
 [("1", "Past nature."), ("2", "Past nature."), ("3", "Past."), ("4", "Still the past.")])
X.q(19, "A", ["VA::Reading_Comprehension"], "Medium", "The author speaks of it ‘not as Existentialist, but as Libertarian’.",
 steps(("Agree", p("Existentialism can be extended to Libertarianism."))) + fin("A"),
 [("2", "Not the same."), ("3", "Reversed."), ("4", "He favours comparison."), ("5", "Related.")])
X.q(20, "E", ["VA::Reading_Comprehension"], "Medium", "He wants informed comparison with other species.",
 steps(("Sympathetic", p("Zoologists, who study animals."))) + fin("E"),
 [("1", "Activism, not comparison."), ("2", "Same."), ("3", "Unrelated."), ("4", "Unrelated.")])
X.q(21, "B", ["VA::Reading_Comprehension"], "Medium", "‘Man is entirely the product of his culture.’",
 steps(("Sentence", p("The first sentence of the second paragraph denies man any nature most strongly."))) + fin("B"),
 [("1", "Describes the debate."), ("3", "About philosophers."), ("4", "About misuse of terms."), ("5", "About ethology.")])

X.group("22-24", "Psychopaths, empathy and compassion", context=X.G["22-24"]["text"].replace("but 13 psychopaths", "but psychopaths"), directions=DIR, concept=RC)
X.q(22, "C", ["VA::Reading_Comprehension"], "Medium", "They must pretend, and it’s hard.",
 steps(("Reason", p("Their lack of compassion shows over time; they get caught."))) + fin("C"),
 [("1", "Vaguer."), ("2", "Not discussed."), ("4", "Compassion, not empathy."), ("5", "Not the reason.")])
X.q(23, "A", ["VA::Reading_Comprehension"], "Medium", "‘It most likely has a function.’",
 steps(("Author", p("Empathy exists to motivate compassion: compassion has a purpose."))) + fin("A"),
 [("2", "Opposite."), ("3", "Empathy may follow a choice."), ("4", "Opposite."), ("5", "Not said.")])
X.q(24, "D", ["VA::Reading_Comprehension"], "Hard", "‘I am sorry’ (feels it) but does not act to relieve the suffering.",
 steps(("Description", p("Empathy without compassion."))) + fin("D"),
 [("1", "Extreme."), ("2", "No kind action."), ("3", "Not unfair."), ("5", "Reversed.")])
