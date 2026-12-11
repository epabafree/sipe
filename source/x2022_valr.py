# -*- coding: utf-8 -*-
# XAT 2022: Verbal & Logical Ability (Q1–26).
from fmt import steps, final, p
from x2022 import X
from xatlib import nlst

RC = p("Answer from what the passage says. Eliminate options that overstate (‘all’, ‘only’, ‘always’), bring in ideas the passage never raises, or swap cause and effect.")
GRAM = p("Check idioms and fixed prepositions (cope with, accused of, prefer A to B, leave for a place), fixed phrases (many a time, have a dream), and conditional patterns (if + past perfect → would have + past participle; no ‘would’ or ‘will’ in the if/unless clause).")
PJ = p("Find the opening sentence, then chain by links: pronouns (‘this’, ‘the latter’), contrast words (‘But’), and result words (‘As a result’).")
CR = p("Pin down the exact claim, then pick the option that follows from it without new assumptions.")
def fin(a): return final(f"Option {'ABCDE'.index(a) + 1}")

X.q(1, "B", ["VA::Grammar"], "Medium", "Many a time; cope with; dream a dream.",
 steps(("Wrong", p("2: ‘had (not saw) a pleasant dream’. 3: ‘many a time’ (singular). 4: ‘cope with’, not ‘cope up with’.")), ("Right", p("1, 5 and 6."))) + fin("B"),
 [("1", "4 is wrong."), ("3", "All wrong."), ("4", "3 and 4 are wrong."), ("5", "2 and 3 are wrong.")], q=nlst(X.text(1)), concept=GRAM)
POEM2 = ("I smiled at you because I thought that you<br>Were someone else; you smiled back; and there grew<br>Between two strangers in a library<br>"
         "Something that seems like love; but you loved me<br>(If that’s the word) because you thought that I<br>Was other than I was. And by and by<br>"
         "We found we’d been mistaken all the while<br>From that first glance, that first mistaken smile")
X.q(2, "D", ["VA::Reading_Comprehension"], "Medium", "Each loved an imagined other, not themselves.",
 steps(("D", p("The poem says each loved someone they mistook the other for; nothing says we love ourselves."))) + fin("D"),
 [("1", "Each saw the other differently."), ("2", "A smile began it."), ("3", "‘We’d been mistaken’."), ("5", "Strangers in a library.")],
 q="Read the poem carefully, and answer the following question.\n\n<p>" + POEM2 + "</p>\n\nWhich of the following CANNOT be inferred from the poem?")
X.q(3, "A", ["VA::Fill_in_the_Blanks"], "Medium", "A free press keeps people informed.",
 steps(("Fit", p("What makes it possible for a dictatorship to rule is that people are not informed; the consequence is that nobody believes anything; a lying government has constantly to rewrite its history."))) + fin("A"),
 [("2", "‘Absurd’ reverses the sense."), ("3", "‘Senators’ is too narrow."), ("4", "‘Joy’ misfits."), ("5", "‘Unpleasant’ reverses the sense.")])
X.q(4, "E", ["LR::Critical_Reasoning"], "Easy", "The same 27.5-million-year mark for both.",
 steps(("Conclusion", p("Mass extinctions line up with the geological pulse: they are correlated."))) + fin("E"),
 [("1", "Not discussed."), ("2", "Estimates have varied."), ("3", "‘All species’ overstates."), ("4", "Opposite: they are periodic.")], concept=CR)
X.q(5, "A", ["VA::Fill_in_the_Blanks"], "Easy", "Unplanned, so not foreseen or valued.",
 steps(("Fit", p("Unplanned, unpredicted, and unappreciated upon discovery, and remained unappreciated well after."))) + fin("A"),
 [("2", "‘Shocking’ doesn’t fit ‘remained’."), ("3", "Mixed tone."), ("4", "Too positive."), ("5", "Too positive.")])
X.q(6, "C", ["VA::Grammar"], "Easy", "Prefer to; accused of; leave for.",
 steps(("Wrong", p("3: ‘prefer coffee to tea’. 4: ‘accused of stealing’. 6: ‘leaving for England’.")), ("Right", p("1, 2 and 5."))) + fin("C"),
 [("1", "1 and 2 are right."), ("2", "5 is right."), ("4", "2 is right."), ("5", "1 is right.")], q=nlst(X.text(6)), concept=GRAM)
X.q(7, "B", ["VA::Para_Jumble"], "Medium", "Lorry drivers vs coders: one is sympathetic, one not.",
 steps(("Order", p("1: but for programmers the government is more sympathetic. 4: this is less inconsistent than it seems. 5: a driver trains in weeks, a coder in years. 3: and demand for the latter (coders) has soared. 2: as a result, founders complain about limited foreign talent."))) + fin("B"),
 [("1", "3’s ‘the latter’ needs 5."), ("3", "5 needs 4 before it."), ("4", "2 needs 3."), ("5", "4 must follow 1.")], q=nlst(X.text(7)), concept=PJ)
X.q(8, "A", ["VA::Para_Jumble"], "Medium", "Harm of closures → evidence → worse elsewhere → private tuition → crisis speeds it.",
 steps(("Order", p("2 introduces the harm; 1 gives American data; 4 says it is worse in India and Mexico; 5 notes parents already paid for extra lessons; 3: the crisis will accelerate that trend."))) + fin("A"),
 [("2", "5 can’t open."), ("3", "3’s ‘that trend’ needs 5."), ("4", "3 needs 5."), ("5", "5 can’t open.")], q=nlst(X.text(8)), concept=PJ)
X.q(9, "D", ["LR::Critical_Reasoning"], "Medium", "One misaligned slab stops the catastrophe.",
 steps(("Conclusion", p("Resistance at any stage of the chain averts disaster."))) + fin("D"),
 [("1", "Not claimed."), ("2", "Overreach."), ("3", "Opposite."), ("5", "Order isn’t the point.")], concept=CR)

X.group("10-12", "Stupidity as outdated tools", concept=RC)
X.q(10, "C", ["VA::Reading_Comprehension"], "Medium", "Haig used cavalry concepts for trench warfare.",
 steps(("Summary", p("Applying an old solution to a new kind of problem."))) + fin("C"),
 [("1", "Too broad."), ("2", "Close but misses the solution-forcing."), ("4", "Too vague."), ("5", "Novelty alone isn’t the cause.")])
X.q(11, "C", ["VA::Reading_Comprehension"], "Medium", "Smart people trust their existing tools.",
 steps(("Reason", p("Past success makes them confident their frameworks still apply."))) + fin("C"),
 [("1", "Not said."), ("2", "Fear isn’t mentioned."), ("4", "Not said."), ("5", "Overstates.")])
X.q(12, "B", ["VA::Reading_Comprehension"], "Medium", "Update tools for new contexts.",
 steps(("Choice", p("Knowing that current answers fit only the current context guards against conceptual obsolescence."))) + fin("B"),
 [("1", "Not the issue."), ("3", "Resources aren’t the point."), ("4", "Paralysis."), ("5", "Too sweeping.")])
X.q(13, "C", ["LR::Critical_Reasoning"], "Medium", "People absorb beliefs without reflecting.",
 steps(("C", p("Nothing says people come to believe what they oppose."))) + fin("C"),
 [("1", "Unreflective."), ("2", "Conditioning."), ("4", "Implied."), ("5", "Implied.")], concept=CR)

X.group("14-16", "Liars and bullshitters", concept=RC)
X.q(14, "B", ["VA::Reading_Comprehension"], "Medium", "Both misrepresent their enterprise.",
 steps(("Inference", p("Each deceives us, in a different way: the liar about reality, the bullshitter about what he is up to."))) + fin("B"),
 [("1", "The bullshitter needn’t misrepresent facts."), ("3", "The bullshitter isn’t."), ("4", "Not said."), ("5", "The liar must know the truth.")])
X.q(15, "D", ["VA::Reading_Comprehension"], "Medium", "Truth-values are ‘of no central interest’.",
 steps(("Reason", p("Truth is irrelevant to his purpose."))) + fin("D"),
 [("1", "Conviction isn’t the issue."), ("2", "May or may not."), ("3", "He does deceive about his aim."), ("5", "That is the liar.")])
X.q(16, "C", ["VA::Reading_Comprehension"], "Hard", "When truth stops mattering to him.",
 steps(("Choice", p("A liar focused only on outcomes, not on steering away from truth, no longer cares about truth: a bullshitter."))) + fin("C"),
 [("1", "Close but vague."), ("2", "Ambiguous."), ("4", "Both do this."), ("5", "Not the shift.")])

X.group("17-19", "A psychologically rich life", concept=RC)
X.q(17, "B", ["VA::Reading_Comprehension"], "Medium", "Pleasure for self vs purpose for the greater good.",
 steps(("Contrast", p("Hedonic: pleasure, comfort for oneself. Eudaimonic: what one believes benefits society."))) + fin("B"),
 [("1", "‘Emptiness’ isn’t said."), ("3", "Not said."), ("4", "No deprivation."), ("5", "Not about others’ pleasure.")])
X.q(18, "E", ["VA::Reading_Comprehension"], "Medium", "Novelty plus ‘profound changes in perspective’.",
 steps(("Definition", p("Novel experiences that fundamentally change our views."))) + fin("E"),
 [("1", "Too narrow."), ("2", "Misses the change."), ("3", "Expertise isn’t it."), ("4", "Too narrow.")])
X.q(19, "C", ["VA::Reading_Comprehension"], "Medium", "Hardship can still enrich.",
 steps(("Conclusion", p("Unpleasant experiences can be part of a good (psychologically rich) life."))) + fin("C"),
 [("1", "One of three kinds."), ("2", "Close but narrower."), ("4", "Not argued."), ("5", "Not quite.")])

X.group("20-22", "Arendt on acting in public", concept=RC)
X.q(20, "B", ["VA::Reading_Comprehension"], "Hard", "Acting for others who are not kin, taking a risk to stand out.",
 steps(("Choice", p("A wildlife photographer stepping outside his role to show migrants’ plight serves strangers."))) + fin("B"),
 [("1", "Doing a job."), ("3", "Self-interest."), ("4", "For one’s own child."), ("5", "Part of his role.")])
X.q(21, "B", ["VA::Reading_Comprehension"], "Medium", "Seek justice, even transgressing accepted laws.",
 steps(("Choice", p("Acting for a just cause regardless of social opinion."))) + fin("B"),
 [("1", "Conformist."), ("3", "Not the point."), ("4", "Conviction alone isn’t enough; it must be just."), ("5", "That is behaviour.")])
X.q(22, "A", ["VA::Reading_Comprehension"], "Medium", "Society manages behaviour around what is accepted.",
 steps(("Reason", p("Living together makes us attend to what others accept."))) + fin("A"),
 [("2", "Not said."), ("3", "Not quite."), ("4", "Not said."), ("5", "Not argued.")])

POEM23 = ("<p>It hurts to walk on new legs:<br>The curse of consonants.<br>The wobble of vowels.<br>And you for whom I gave up a kingdom<br>Can never love that thing I was.<br>"
          "When you look into my past<br>You see<br>Only weeds and scales.<br>Once I had a voice.<br>Now I have legs.<br>Sometimes I wonder<br>Was it a fair trade?</p>")
X.group("23-24", "New legs", context=POEM23, directions="Read the poem carefully, and answer the TWO questions that follow.",
 concept=p("Read the images literally first (legs, voice, scales), then ask what was traded and why."))
X.q(23, "B", ["VA::Reading_Comprehension"], "Medium", "She gave up much for love, and it hurts.",
 steps(("Theme", p("Seeking love comes with pain and loss."))) + fin("B"),
 [("1", "Not compared."), ("3", "‘Irreparable’ overstates."), ("4", "The past looks like weeds."), ("5", "Not materialism.")])
X.q(24, "A", ["VA::Reading_Comprehension"], "Medium", "She wonders whether the trade was fair.",
 steps(("Meaning", p("She reflects on who she was and has become."))) + fin("A"),
 [("2", "Too literal."), ("3", "Not stated."), ("4", "Not the point."), ("5", "No choice remains.")])
X.q(25, "C", ["VA::Grammar"], "Medium", "No ‘would’ or ‘will’ in the if/unless clause; tenses must match.",
 steps(("Wrong", p("2: ‘even if the professor had been there’. 3: ‘I would have travelled … if I hadn’t been afraid’. 4: ‘unless his father asks him’.")),
       ("Acceptable", p("1 (‘would have not’ is awkward but grammatical), 5 and 6."))) + fin("C"),
 [("1", "5 and 6 are right."), ("2", "1 is acceptable."), ("4", "5 is right."), ("5", "1 is acceptable.")], q=nlst(X.text(25)), concept=GRAM)
X.q(26, "A", ["LR::Critical_Reasoning"], "Easy", "Labour keeps us alive; work leaves something lasting.",
 steps(("Conclusion", p("Labour is for survival; work gives what we do lasting, shared meaning."))) + fin("A"),
 [("2", "Not the distinction."), ("3", "Not about acknowledgement."), ("4", "Too narrow."), ("5", "Example misplaced.")], concept=CR)
